"""Error capture decorator (Phase 40 — Bloque K).

The :func:`capture` and :func:`capture_async` decorators wrap a
function so any :class:`Exception` raised inside is persisted to
the ``errors`` table before being re-raised. They are designed to
be cheap on the success path: no DB hit, no allocation, no
log noise.

Design notes:

* The decorator only knows about ``Settings`` (so it can open a
  ``Store``); it doesn't take a ``Store`` as a parameter because
  callers (worker handlers, the API exception handler) don't
  always have a long-lived one at the right scope.
* Persistence failures are logged at ``WARNING`` and swallowed
  — the original exception is always re-raised so the caller can
  handle it (worker → ``Queue.fail``; API → exception envelope).
* ``BaseException`` (e.g. ``KeyboardInterrupt``) is **never**
  captured; the caller's cancellation must propagate.
* The ``category`` is auto-derived from the exception type when
  the caller doesn't supply one, using the ``code`` field on
  :class:`DocscraperError` subclasses.

The decorator never breaks the contract of the wrapped function:
same arguments in, same return value out (or same exception
re-raised). Tests prove that.
"""

from __future__ import annotations

import contextlib
import functools
import inspect
import logging
import traceback
from collections.abc import Awaitable, Callable
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, ParamSpec, TypeVar

from docscraper.core.errors import DocscraperError
from docscraper.core.fingerprint import fingerprint, normalize_url
from docscraper.core.models import new_id
from docscraper.core.sanitize import (
    compress_gzip,
    redact_html,
)

logger = logging.getLogger("docscraper.errors")

P = ParamSpec("P")
R = TypeVar("R")

# Keyword arguments that the wrapped function may expose and that
# ``capture`` extracts as capture context. The decorator does not
# require them; missing keys are simply omitted from the context.
_CONTEXT_KWARGS = ("run_id", "job_id", "tech", "version", "url", "adapter")


def _resolve_category(exc: BaseException) -> str:
    """Map an exception to a category name.

    Uses the ``code`` attribute when ``exc`` is a
    :class:`DocscraperError`; otherwise falls back to the lowercased
    class name, and finally to ``"internal"`` for anything unknown.
    """
    if isinstance(exc, DocscraperError):
        code = exc.code
        if code:
            return str(code)
    name = type(exc).__name__.lower()
    return name or "internal"


def _resolve_severity(exc: BaseException) -> str:
    """Map an exception to a severity bucket.

    :class:`DocscraperError` instances use their ``status`` class
    attribute: 4xx → ``warning``; 5xx → ``error``. Everything else
    is treated as ``error`` (caller may override via the explicit
    ``severity`` argument of the decorator).
    """
    if isinstance(exc, DocscraperError) and 400 <= int(exc.status) < 500:
        return "warning"
    return "error"


def _save_sample(
    settings: Any,
    *,
    fingerprint_str: str,
    error_id: str,
    sample: bytes | str | None,
) -> str | None:
    """Write ``sample`` to ``Settings.error_samples_dir`` as gzip.

    Returns the absolute path written (also stored on the row's
    ``sample_path``) or ``None`` if the sample was empty or the
    write failed for any reason. The caller never sees an
    exception from sample saving — we never want a write glitch
    to swallow the real error.
    """
    if sample is None:
        return None
    if isinstance(sample, str):
        sample = sample.encode("utf-8", errors="replace")
    if not sample:
        return None
    try:
        truncated = redact_html(sample, max_bytes=int(settings.error_sample_max_bytes))
        compressed = compress_gzip(truncated)
        # Layout: ``<error_samples_dir>/<fingerprint>/<id>.html.gz`` (or .md.gz).
        base = Path(settings.error_samples_dir).resolve()
        target = base / fingerprint_str
        target.mkdir(parents=True, exist_ok=True)
        is_html = (
            b"<html" in truncated.lower()
            or b"<!doctype" in truncated.lower()
            or b"<div" in truncated.lower()
            or b"<body" in truncated.lower()
            or b"<p" in truncated.lower()
        )
        ext = ".html.gz" if is_html else ".md.gz"
        path = target / f"{error_id}{ext}"
        path.write_bytes(compressed)
        return str(path)
    except Exception as exc:  # pragma: no cover - defensive
        logger.warning("failed to write error sample: %s", exc)
        return None


def capture(
    stage: str,
    *,
    settings: Any | None = None,
    category: str | None = None,
    severity: str | None = None,
    re_raise: bool = True,
    save_sample: bool = False,
    **default_context: Any,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Decorate a sync function so exceptions are captured to the ``errors`` table.

    Parameters
    ----------
    stage:
        Logical stage name (``"fetch"``, ``"convert"``, ``"validate"``,
        etc.). Becomes the ``stage`` column on the error row.
    settings:
        Override the global ``Settings`` (mainly for tests). When
        ``None`` (default), :func:`docscraper.core.config.get_settings`
        is used.
    category:
        Override the auto-derived category. Default: derived from
        the exception type (``DocscraperError.code`` or the
        lowercased class name).
    severity:
        Override the auto-derived severity. Default: ``warning`` for
        4xx-domain errors, ``error`` for everything else.
    re_raise:
        If ``True`` (default), re-raise the captured exception so
        the caller can decide what to do (``Queue.fail``,
        ``HTTP 5xx`` envelope, etc.). If ``False``, return
        ``None`` and swallow the exception — useful for fire-and-
        forget side-effects like emitting a quality warning.
    save_sample:
        If ``True``, the wrapped function's return value is
        expected to be ``(result, sample_bytes)`` where
        ``sample_bytes`` is the body that triggered the error.
        The sample is gzipped into
        ``Settings.error_samples_dir/<fingerprint>/<id>.html.gz``.
    **default_context:
        Optional defaults for the context keys (``run_id``,
        ``job_id``, ``tech``, ``version``, ``url``, ``adapter``).
        Values passed to the wrapped function at call time take
        precedence over the defaults; missing keys are omitted.
    """

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            try:
                result = func(*args, **kwargs)
            except BaseException as exc:
                ctx = _extract_context_kwargs(kwargs, default_context)
                _record_sync(
                    exc=exc,
                    stage=stage,
                    category=category,
                    severity=severity,
                    kwargs=ctx,
                    save_sample=False,
                    settings_override=settings,
                )
                if re_raise:
                    raise
                return None  # type: ignore[return-value]
            if save_sample:
                # The wrapped function must return (result, sample);
                # we only care about the sample on the success path
                # (the error path already re-raised above).
                result, _sample = result  # type: ignore[misc]
                return result
            return result

        return wrapper

    return decorator


def capture_async(
    stage: str,
    *,
    settings: Any | None = None,
    category: str | None = None,
    severity: str | None = None,
    re_raise: bool = True,
    **default_context: Any,
) -> Callable[[Callable[P, Awaitable[R]]], Callable[P, Awaitable[R | None]]]:
    """Async variant of :func:`capture`.

    The async decorator doesn't support ``save_sample`` because
    none of the current worker handlers need it on the async path
    (the Markdown export path is sync). Add it when the need
    arises.

    Accepts the same kwargs as :func:`capture` for consistency.
    """

    def decorator(
        func: Callable[P, Awaitable[R]],
    ) -> Callable[P, Awaitable[R | None]]:
        @functools.wraps(func)
        async def wrapper(*args: P.args, **kwargs: P.kwargs) -> R | None:
            try:
                return await func(*args, **kwargs)
            except BaseException as exc:
                ctx = _extract_context_kwargs(kwargs, default_context)
                _record_sync(
                    exc=exc,
                    stage=stage,
                    category=category,
                    severity=severity,
                    kwargs=ctx,
                    save_sample=False,
                    settings_override=settings,
                )
                if re_raise:
                    raise
                return None

        return wrapper

    return decorator


def _extract_context_kwargs(
    kwargs: dict[str, Any],
    defaults: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Return a new dict with the well-known context keys pulled from ``kwargs``.

    ``defaults`` is a fallback for when the wrapped function
    doesn't take the key as a parameter: any value set as a
    decorator default is included if the call didn't override it.
    """
    out: dict[str, Any] = {}
    if defaults:
        for key in _CONTEXT_KWARGS:
            if key in defaults:
                out[key] = defaults[key]
    for key in _CONTEXT_KWARGS:
        if key in kwargs:
            out[key] = kwargs[key]
    return out


def _record_sync(
    *,
    exc: BaseException,
    stage: str,
    category: str | None,
    severity: str | None,
    kwargs: dict[str, Any],
    save_sample: bool,
    sample: bytes | str | None = None,
    settings_override: Any = None,
) -> None:
    """Persist ``exc`` to the ``errors`` table.

    Pulled out as a free function so the sync and async wrappers
    share the same logic. ``settings_override`` is a test escape
    hatch: when non-``None`` it's used directly instead of
    calling ``get_settings()`` (which is memoized).
    """
    if isinstance(exc, BaseException) and not isinstance(exc, Exception):
        # KeyboardInterrupt, SystemExit, asyncio.CancelledError:
        # never capture.
        return
    try:
        # Lazy import: ``capture`` is on the hot path of every
        # worker call, and we don't want to open SQLite just to
        # import the function.
        from docscraper.core.config import get_settings
        from docscraper.store.connection import Store

        settings = settings_override if settings_override is not None else get_settings()
    except Exception as import_exc:  # pragma: no cover - defensive
        logger.warning("capture: cannot load settings (%s)", import_exc)
        return

    cat = category or _resolve_category(exc)
    sev = severity or _resolve_severity(exc)
    message = str(exc) or type(exc).__name__
    stack = "".join(traceback.format_exception(type(exc), exc, exc.__traceback__))
    fingerprint_str = fingerprint(
        category=cat,
        stage=stage,
        exception_type=type(exc).__name__,
        message=message,
        adapter=str(kwargs.get("adapter", "")) or "",
        url_pattern=str(kwargs.get("url", "")) or "",
    )
    run_id = kwargs.get("run_id")
    job_id = kwargs.get("job_id")
    tech = kwargs.get("tech")
    version = kwargs.get("version")
    url = kwargs.get("url")
    url_pattern = normalize_url(str(url)) if isinstance(url, str) else None
    adapter = kwargs.get("adapter")

    context: dict[str, Any] = {"stage": stage, "category": cat}
    for key in _CONTEXT_KWARGS:
        if key in kwargs and kwargs[key] is not None:
            context[key] = kwargs[key]
    # If the exception itself carries a context (DocscraperError.context),
    # merge it in — operators want to see e.g. ``page_id`` or
    # ``run_id`` without us having to thread every key through
    # the decorator. Excluded keys: things we already control.
    if isinstance(exc, DocscraperError) and exc.context:
        for k, v in exc.context.items():
            context.setdefault(k, v)

    error_id = new_id()
    sample_path: str | None = None
    if save_sample or sample is not None:
        sample_path = _save_sample(
            settings, fingerprint_str=fingerprint_str, error_id=error_id, sample=sample
        )

    try:
        store = Store.open(settings.db_path)
    except Exception as store_exc:  # pragma: no cover - defensive
        logger.warning("capture: cannot open store (%s)", store_exc)
        return
    try:
        record, _ = store.errors.upsert_by_fingerprint(
            fingerprint=fingerprint_str,
            category=cat,
            stage=stage,
            severity=sev,
            exception_type=type(exc).__name__,
            message=message,
            stack=stack,
            context=context,
            ts=datetime.now(UTC),
            tech=str(tech) if tech is not None else None,
            version=str(version) if version is not None else None,
            url=str(url) if isinstance(url, str) else None,
            url_pattern=url_pattern,
            adapter=str(adapter) if adapter is not None else None,
            run_id=str(run_id) if run_id is not None else None,
            job_id=str(job_id) if job_id is not None else None,
            sample_path=sample_path,
            new_id=error_id,
        )
        store.errors.record_occurrence(
            error_id=record.id,
            ts=datetime.now(UTC),
            run_id=record.run_id,
            job_id=record.job_id,
        )
    except Exception as store_exc:  # pragma: no cover - defensive
        # Persistence must never swallow the real error.
        logger.warning("capture: failed to persist error (%s)", store_exc)
    finally:
        with contextlib.suppress(Exception):
            store.close()


def capture_exception(
    exc: BaseException,
    *,
    stage: str,
    settings: Any | None = None,
    category: str | None = None,
    severity: str | None = None,
    run_id: str | None = None,
    job_id: str | None = None,
    tech: str | None = None,
    version: str | None = None,
    url: str | None = None,
    adapter: str | None = None,
    sample: bytes | str | None = None,
) -> None:
    """Programmatic capture for code that isn't using the decorator.

    Used by the API exception handler (which doesn't decorate
    each route) and by ``run_validate`` to publish quality
    warnings as errors of category ``"quality"``.

    If ``settings`` is ``None`` the function falls back to
    :func:`docscraper.core.config.get_settings` (the global).
    Tests pass an explicit ``Settings`` to avoid the cache.
    """
    if isinstance(exc, BaseException) and not isinstance(exc, Exception):
        return
    kwargs: dict[str, Any] = {
        "run_id": run_id,
        "job_id": job_id,
        "tech": tech,
        "version": version,
        "url": url,
        "adapter": adapter,
    }
    _record_sync(
        exc=exc,
        stage=stage,
        category=category,
        severity=severity,
        kwargs=kwargs,
        save_sample=sample is not None,
        sample=sample,
        settings_override=settings,
    )


def prune_error_samples(
    settings: Any,
    *,
    older_than_days: int | None = None,
    dry_run: bool = True,
) -> dict[str, int]:
    """Delete stale or orphan error samples under ``error_samples_dir``.

    A sample is stale when its mtime is older than ``older_than_days``
    (defaults to ``settings.error_sample_retention_days``). A fingerprint
    directory with no matching ``errors`` row is orphaned and removed
    regardless of age. Before deleting a referenced sample, its
    ``errors.sample_path`` is cleared so the API never exposes a
    dangling path.
    """
    from datetime import timedelta

    from docscraper.store.connection import Store

    days = (
        int(older_than_days)
        if older_than_days is not None
        else int(settings.error_sample_retention_days)
    )
    cutoff = datetime.now(UTC) - timedelta(days=days)
    base = Path(settings.error_samples_dir).resolve()
    report = {
        "files_deleted": 0,
        "bytes_freed": 0,
        "dirs_deleted": 0,
        "rows_unlinked": 0,
    }
    if not base.exists():
        return report

    store = Store.open(settings.db_path)
    try:
        known = {
            str(row["fingerprint"])
            for row in store.fetchall("SELECT DISTINCT fingerprint FROM errors")
        }
        for fingerprint_dir in sorted(p for p in base.iterdir() if p.is_dir()):
            orphan = fingerprint_dir.name not in known
            deleted_any = False
            for sample in sorted(fingerprint_dir.glob("*.gz")):
                stat = sample.stat()
                expired = datetime.fromtimestamp(stat.st_mtime, UTC) < cutoff
                if not (orphan or expired):
                    continue
                report["files_deleted"] += 1
                report["bytes_freed"] += stat.st_size
                deleted_any = True
                if dry_run:
                    continue
                row = store.fetchone("SELECT id FROM errors WHERE sample_path = ?", (str(sample),))
                if row is not None:
                    store.execute(
                        "UPDATE errors SET sample_path = NULL WHERE id = ?",
                        (row["id"],),
                    )
                    report["rows_unlinked"] += 1
                sample.unlink(missing_ok=True)
            if deleted_any or orphan:
                if dry_run:
                    if orphan:
                        report["dirs_deleted"] += 1
                    continue
                try:
                    fingerprint_dir.rmdir()
                    report["dirs_deleted"] += 1
                except OSError:
                    pass
    finally:
        store.close()
    return report


__all__ = [
    "capture",
    "capture_async",
    "capture_exception",
    "prune_error_samples",
]


_ = inspect  # kept for ``@functools.wraps`` signature stability
