"""Developer-only seed endpoints for the Bloque K verification suite (Fase 46).

These endpoints let the ``tests/integration/block_k`` suite force an
error of every category, clear the ``errors`` table, and trigger the
retention purge **without** waiting for a real failure. They are
critical for the Bloque K acceptance criterion ("sin hallazgos
críticos abiertos") because each category is exercised deterministically.

Triple guard (all three must hold, otherwise the module is a no-op):

1. ``DOCSCRAPER_BLOCK_K_SEED=1`` in the environment.
2. ``settings.debug`` is ``True``.
3. ``settings.api_host`` is a loopback address
   (``127.0.0.1`` / ``::1`` / ``localhost``).

The guard is evaluated at import time (inside :func:`install`). A
``WARNING`` is logged when the flag is active so operators don't
accidentally leave it on. The endpoints are tagged as infra in the
route inventory and are excluded from the ``SCREENS`` catalog so
they don't pollute the frontend contract.
"""

import logging
import os
from datetime import UTC, datetime, timedelta
from typing import Any

from pydantic import BaseModel, ConfigDict, Field
from robyn import Request, Response, SubRouter

from docscraper.api.deps import open_store
from docscraper.core.capture import capture_exception
from docscraper.core.config import Settings
from docscraper.core.errors import (
    ConfigError,
    ConflictError,
    ConvertError,
    DocscraperError,
    DomainValidationError,
    ExtractError,
    NetworkError,
    NotFoundError,
    QualityError,
    RateLimitedError,
    RenderError,
    RobotsBlocked,
    TimeoutError,
    UpstreamError,
)

logger = logging.getLogger("docscraper.api.dev_seed")


#: The canonical list of error categories the pipeline emits. Kept
#: in sync with the ``code`` values in :class:`DocscraperError`
#: subclasses and the categories documented in ``ROADMAP.md``
#: (Bloque K — Fase 40).
CATEGORIES: frozenset[str] = frozenset(
    {
        "network",
        "robots",
        "render",
        "discover",
        "extract",
        "convert",
        "quality",
        "link",
        "notion",
        "api",
        "client",
        "internal",
        "config",
        "validation",
        "not_found",
        "conflict",
        "rate_limited",
        "upstream",
        "timeout",
    }
)


#: Map of category -> DocscraperError subclass (for known codes). The
#: unknown ones (``discover``, ``link``, ``notion``, ``api``,
#: ``client``, ``internal``) fall back to a plain :class:`RuntimeError`
#: whose ``__name__`` becomes the exception_type in the fingerprint.
_CATEGORY_TO_CLS: dict[str, type[DocscraperError]] = {
    "network": NetworkError,
    "robots": RobotsBlocked,
    "render": RenderError,
    "extract": ExtractError,
    "convert": ConvertError,
    "quality": QualityError,
    "config": ConfigError,
    "validation": DomainValidationError,
    "not_found": NotFoundError,
    "conflict": ConflictError,
    "rate_limited": RateLimitedError,
    "upstream": UpstreamError,
    "timeout": TimeoutError,
    "internal": DocscraperError,
}


def _is_enabled(settings: Settings) -> bool:
    """Return ``True`` when the dev seed endpoints may register."""
    if os.environ.get("DOCSCRAPER_BLOCK_K_SEED") != "1":
        return False
    if not settings.debug:
        return False
    return settings.api_host in {"127.0.0.1", "::1", "localhost"}


def _json_response(status: int, payload: Any) -> Response:
    import json

    return Response(
        status_code=status,
        body=json.dumps(payload, default=str),
        headers={"content-type": "application/json"},
    )


class DevSeedErrorRequest(BaseModel):
    """Body of ``POST /v1/_dev/seed-error``."""

    model_config = ConfigDict(extra="forbid")

    category: str = Field(min_length=1, max_length=32)
    severity: str = Field(default="error", pattern=r"^(warning|error)$")
    message: str = Field(min_length=1, max_length=4000)
    stage: str = Field(default="block_k", min_length=1, max_length=64)
    tech: str | None = Field(default=None, max_length=64)
    version: str | None = Field(default=None, max_length=64)
    url: str | None = Field(default=None, max_length=2048)
    adapter: str | None = Field(default=None, max_length=64)
    sample: str | None = Field(default=None, max_length=2 * 1024 * 1024)
    exception_type: str = Field(default="Exception", max_length=128)


def _build_exception(body: DevSeedErrorRequest) -> BaseException:
    """Construct a synthetic :class:`DocscraperError` (or stdlib exception)
    whose ``code`` matches ``body.category`` so the capture pipeline
    derives the same category.
    """
    cls = _CATEGORY_TO_CLS.get(body.category)
    if cls is not None:
        return cls(body.message)
    # Unknown / custom category → plain RuntimeError. The fingerprint
    # will still be stable because we control the message.
    return RuntimeError(f"[{body.category}] {body.message}")


def install(app: Any, settings: Settings) -> None:
    """Register the dev seed endpoints on ``app`` if the triple guard holds."""
    if not _is_enabled(settings):
        return

    logger.warning(
        "Bloque K dev seed endpoints ENABLED on host=%s; never enable in production",
        settings.api_host,
    )

    router = SubRouter(prefix="/v1/_dev")

    @router.post(
        "/seed-error",
        openapi_tags=["infra"],
        openapi_name="dev_seed_error",
        status_code=200,
        include_in_schema=False,
    )  # type: ignore[untyped-decorator]
    def _seed_error(request: Request, body: DevSeedErrorRequest) -> Response:
        if body.category not in CATEGORIES:
            return _json_response(
                422,
                {
                    "error": "validation",
                    "detail": f"category must be one of {sorted(CATEGORIES)}",
                },
            )
        exc = _build_exception(body)
        capture_exception(
            exc,
            stage=body.stage,
            settings=settings,
            category=body.category,
            severity=body.severity,
            tech=body.tech,
            version=body.version,
            url=body.url,
            adapter=body.adapter,
            sample=body.sample,
        )
        return _json_response(200, {"ok": True, "category": body.category})

    @router.get(
        "/clear-errors",
        openapi_tags=["infra"],
        openapi_name="dev_clear_errors",
        status_code=200,
        include_in_schema=False,
    )  # type: ignore[untyped-decorator]
    def _clear_errors() -> Response:
        with open_store(settings) as store:
            removed = store.errors.clear_all()
        return _json_response(200, {"ok": True, "removed": removed})

    @router.get(
        "/purge-old-samples",
        openapi_tags=["infra"],
        openapi_name="dev_purge_old_samples",
        status_code=200,
        include_in_schema=False,
    )  # type: ignore[untyped-decorator]
    def _purge_old_samples(days: int = 0) -> Response:
        """Delete sample files older than ``days`` days.

        Mirrors the retention rule in :mod:`docscraper.core.capture`:
        when ``Settings.error_sample_retention_days`` is 0 the caller
        expects everything to be purged.
        """
        from pathlib import Path

        removed = 0
        cutoff = datetime.now(UTC) - timedelta(days=days)
        base = Path(settings.error_samples_dir)
        if not base.exists():
            return _json_response(200, {"ok": True, "removed": 0})
        for path in base.rglob("*.gz"):
            try:
                mtime = datetime.fromtimestamp(path.stat().st_mtime, tz=UTC)
            except OSError:
                continue
            if mtime < cutoff:
                try:
                    path.unlink()
                    removed += 1
                except OSError:
                    continue
        return _json_response(200, {"ok": True, "removed": removed})

    # The introspector already treats ``/favicon*``, ``/openapi.json``
    # and ``/docs`` as infra; ``/v1/_dev/*`` is excluded from the
    # ``SCREENS`` catalog by the contract completeness test (it
    # only checks routes the frontend needs to know about).
    app.include_router(router)


__all__ = ["install", "CATEGORIES", "DevSeedErrorRequest"]
