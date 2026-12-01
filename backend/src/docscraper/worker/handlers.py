"""Real handlers for ``FETCH_PAGE``, ``CONVERT_PAGE`` and ``EXPORT_NOTION`` (Phase 17 + Bloque I).

These functions are the per-job payload executors. They are invoked
by :mod:`docscraper.store._dispatch` after the worker has claimed
a job. Each handler:

1. Reads its page from the store by ``page_id`` (the only payload
   key the dispatcher fills in).
2. Does its work (HTTP fetch, Markdown conversion, Notion export).
3. Updates the page row in the store.
4. Emits a structured event for observability.

The handlers are sync (the worker can call them from a thread or
subprocess). They return a status:
* ``"ok"`` — the job did real work.
* ``"skipped"`` — the job was a no-op (e.g. 304 on fetch, already-converted
  on convert, content-hash-unchanged Notion export). The worker
  still marks the job complete.
* ``"failed"`` — the job failed. The worker calls ``Queue.fail`` so
  the retry/dead-letter policy applies.
"""

from __future__ import annotations

import contextlib
import os
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from docscraper.convert import ConvertContext, get_backend
from docscraper.convert import convert as md_convert
from docscraper.convert.io import read_html
from docscraper.core import get_logger
from docscraper.core.capture import capture
from docscraper.core.config import Settings, load_settings
from docscraper.core.dates import parse_http_date
from docscraper.core.models import (
    Event,
    EventLevel,
    EventType,
    ExportStatus,
    Page,
    PageStatus,
    RunStatus,
    SiteConfig,
    new_id,
    utcnow,
)
from docscraper.core.run_logger import classify_failure, find_run_logger
from docscraper.frontmatter import build_frontmatter, prepend
from docscraper.http import HttpClient
from docscraper.http.client import conditional_headers_for_page, content_hash
from docscraper.layout import page_outpath
from docscraper.notion.exporter import ExportOutcome
from docscraper.store.connection import Store

logger = get_logger("worker.handlers")


def _iso_last_modified(result: object) -> str | None:
    """Return the response ``Last-Modified`` as an ISO-8601 string.

    ``FetchResult.last_modified`` is the raw RFC 1123 header. The
    ``pages`` table stores ``Page.last_modified`` as ISO-8601, so
    writing the header verbatim corrupts the row and makes later
    rehydration fail. Unknown formats degrade to ``None``.
    """
    parsed = parse_http_date(getattr(result, "last_modified", None))
    return parsed.isoformat() if parsed is not None else None


# ---------------------------------------------------------------------------
# FETCH_PAGE
# ---------------------------------------------------------------------------


@capture("fetch")
def run_fetch(store: Store, job: object, *, settings: Settings | None = None) -> str:
    """Fetch the URL of a page row and update its file/etag/hash.

    Returns ``"ok"`` if the page was fetched, ``"skipped"`` on 304,
    ``"failed"`` on any error.
    """
    page_id = _payload_page_id(job)
    if page_id is None:
        logger.warning("fetch: missing page_id in payload")
        return "failed"
    page = store.pages.find_by_id(page_id)
    if page is None:
        logger.warning("fetch: page_id=%s not found", page_id)
        return "failed"
    if settings is None:
        settings = load_settings()
    render_js = False
    if hasattr(job, "payload") and isinstance(job.payload, dict):
        render_js = bool(job.payload.get("render_js", False))

    rlog = find_run_logger(page.run_id) if page.run_id else None
    result = None
    render_res = None

    run_obj = store.runs.find_by_id(page.run_id) if page.run_id else None
    force = run_obj.force if run_obj else False

    prev_row = None
    if not force:
        prev_row = store.fetchone(
            """
            SELECT id, file_path, markdown_path, content_hash, etag, last_modified
            FROM pages
            WHERE tech = ? AND source_url = ? AND id != ? AND (file_path IS NOT NULL OR content_hash IS NOT NULL)
            ORDER BY updated_at DESC LIMIT 1
            """,
            (page.tech, str(page.source_url), page.id),
        )

    if render_js:
        from docscraper.render.client import RenderClient
        from docscraper.render.config import RenderConfig

        try:
            render_client = RenderClient(RenderConfig())
            render_res = render_client.render_sync(str(page.source_url))
            if not render_res.ok or not render_res.html:
                if rlog:
                    rlog.log_failure(
                        str(page.source_url),
                        "FETCH",
                        classify_failure(
                            str(page.source_url),
                            "FETCH",
                            f"render_js status={render_res.status}",
                            http_status=render_res.status,
                        ),
                    )
                _append_event(
                    store,
                    run_id=page.run_id,
                    type="page_fetch_failed",
                    message=f"render_js status={render_res.status}: {page.source_url}",
                    url=str(page.source_url),
                )
                return "failed"
            body = render_res.html.encode("utf-8")
        except Exception as exc:
            logger.warning("render_js failed: %s: %s", page.source_url, exc)
            if rlog:
                rlog.log_failure(
                    str(page.source_url),
                    "FETCH",
                    classify_failure(str(page.source_url), "FETCH", exc, clean_trace=str(exc)),
                )
            from docscraper.core.capture import capture_exception

            capture_exception(
                exc,
                stage="fetch",
                settings=settings,
                run_id=page.run_id,
                url=str(page.source_url),
            )
            _append_event(
                store,
                run_id=page.run_id,
                type="page_fetch_failed",
                message=f"render_js failed: {type(exc).__name__}: {exc}",
                url=str(page.source_url),
            )
            return "failed"
    else:
        client = HttpClient.from_settings(settings)
        headers = conditional_headers_for_page(page)
        if not headers and prev_row and not force:
            fake_page = type(
                "_Shim",
                (),
                {
                    "etag": prev_row["etag"],
                    "last_modified": prev_row["last_modified"],
                },
            )()
            headers = conditional_headers_for_page(fake_page)
        try:
            result = client.fetch_sync(str(page.source_url), headers=headers)
        except Exception as exc:
            logger.warning("fetch failed: %s: %s", page.source_url, exc)
            if rlog:
                rlog.log_failure(
                    str(page.source_url),
                    "FETCH",
                    classify_failure(str(page.source_url), "FETCH", exc, clean_trace=str(exc)),
                )
            from docscraper.core.capture import capture_exception

            capture_exception(
                exc,
                stage="fetch",
                settings=settings,
                run_id=page.run_id,
                url=str(page.source_url),
            )
            _append_event(
                store,
                run_id=page.run_id,
                type="page_fetch_failed",
                message=f"fetch failed: {type(exc).__name__}: {exc}",
                url=str(page.source_url),
            )
            return "failed"
        if result.not_modified:
            if rlog:
                rlog.log_skip(str(page.source_url), "HTTP 304 Not Modified")
            _append_event(
                store,
                run_id=page.run_id,
                type="page_skipped_not_modified",
                message=f"304 not modified: {page.source_url}",
                url=str(page.source_url),
            )
            file_path = prev_row["file_path"] if prev_row else None
            content_h = prev_row["content_hash"] if prev_row else None
            md_path = (
                prev_row["markdown_path"]
                if prev_row
                and prev_row["markdown_path"]
                and Path(prev_row["markdown_path"]).exists()
                else None
            )
            now = utcnow()
            store.conn.execute(
                """
                UPDATE pages SET
                    file_path = ?,
                    content_hash = ?,
                    markdown_path = ?,
                    http_status = 304,
                    status = ?,
                    scraped_at = ?,
                    updated_at = ?
                WHERE id = ?
                """,
                (
                    file_path,
                    content_h,
                    md_path,
                    PageStatus.SCRAPED.value,
                    now.isoformat(),
                    now.isoformat(),
                    page.id,
                ),
            )
            store.conn.commit()
            _enqueue_next_after_fetch(store, page)
            return "skipped"
        body = result.body or b""
        if not result.ok or not body:
            if rlog:
                rlog.log_failure(
                    str(page.source_url),
                    "FETCH",
                    classify_failure(
                        str(page.source_url),
                        "FETCH",
                        f"fetch status={result.status}",
                        http_status=result.status,
                    ),
                )
            _append_event(
                store,
                run_id=page.run_id,
                type="page_fetch_failed",
                message=f"fetch status={result.status}: {page.source_url}",
                url=str(page.source_url),
            )
            return "failed"
    if page.tech == "adhoc":
        from docscraper.layout import adhoc_page_outpath

        out_path = adhoc_page_outpath(
            str(page.source_url),
            run_id=page.run_id or "adhoc",
            out_root=Path(settings.output_dir),
            suffix=".html",
        )
    else:
        out_path = page_outpath(
            str(page.source_url),
            tech=page.tech,
            version=page.version,
            out_root=Path(settings.output_dir),
        ).with_suffix(".html")
    new_hash = content_hash(body) or None
    if not force and prev_row and prev_row["content_hash"] and new_hash == prev_row["content_hash"]:
        if rlog:
            rlog.log_skip(str(page.source_url), "hash idéntico (sin cambios)")
        _append_event(
            store,
            run_id=page.run_id,
            type="page_skipped_hash_match",
            message=f"content hash unchanged: {page.source_url}",
            url=str(page.source_url),
        )
        file_path = prev_row["file_path"] or str(out_path)
        if not Path(file_path).exists():
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_bytes(body)
            file_path = str(out_path)
        md_path = (
            prev_row["markdown_path"]
            if prev_row["markdown_path"] and Path(prev_row["markdown_path"]).exists()
            else None
        )
        now = utcnow()
        res_etag = getattr(result, "etag", None) if not render_js else None
        res_last_mod = _iso_last_modified(result) if not render_js else None
        store.conn.execute(
            """
            UPDATE pages SET
                file_path = ?,
                content_hash = ?,
                markdown_path = ?,
                etag = ?,
                last_modified = ?,
                http_status = 200,
                status = ?,
                scraped_at = ?,
                updated_at = ?
            WHERE id = ?
            """,
            (
                file_path,
                new_hash,
                md_path,
                res_etag,
                res_last_mod,
                PageStatus.SCRAPED.value,
                now.isoformat(),
                now.isoformat(),
                page.id,
            ),
        )
        store.conn.commit()
        _enqueue_next_after_fetch(store, page)
        return "skipped"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(body)
    now = utcnow()
    res_etag = getattr(result, "etag", None) if not render_js else None
    res_last_mod = _iso_last_modified(result) if not render_js else None
    res_status = 200
    if not render_js:
        res_status = getattr(result, "status", 200)
    elif render_res is not None and render_res.status:
        res_status = render_res.status

    store.conn.execute(
        """
        UPDATE pages SET
            file_path = ?,
            etag = ?,
            last_modified = ?,
            content_hash = ?,
            http_status = ?,
            status = ?,
            scraped_at = ?,
            updated_at = ?
        WHERE id = ?
        """,
        (
            str(out_path),
            res_etag,
            res_last_mod,
            new_hash,
            res_status,
            PageStatus.SCRAPED.value,
            now.isoformat(),
            now.isoformat(),
            page_id,
        ),
    )
    store.conn.commit()
    if rlog:
        if render_js and render_res is not None:
            rlog.log_render(
                str(page.source_url),
                elapsed_ms=getattr(render_res, "duration_ms", 100.0),
                js_needed=True,
            )
        rlog.log_fetch(
            str(page.source_url),
            status_code=res_status,
            elapsed_ms=getattr(result, "elapsed_ms", 50.0) if not render_js else 100.0,
            bytes_count=len(body),
        )
    _append_event(
        store,
        run_id=page.run_id,
        type="page_scraped",
        message=f"fetched {page.source_url} status={res_status} bytes={len(body)}",
        url=str(page.source_url),
    )
    # Chain: enqueue CONVERT_PAGE if the run includes the convert stage.
    _enqueue_next_after_fetch(store, page)
    return "ok"


def _enqueue_next_after_fetch(store: Store, page: Page) -> None:
    """After a successful fetch, enqueue CONVERT_PAGE if applicable."""
    if not page.run_id:
        return
    from docscraper.core.models import PageStatus, RunStage
    from docscraper.pipeline import enqueue_next_stage_for_page

    run = store.runs.find_by_id(page.run_id)
    if run is None or run.status in (RunStatus.CANCELLED, RunStatus.FAILED):
        return
    # The page in memory still has its pre-fetch status (PENDING); the
    # row in the DB was just updated to SCRAPED. Re-read so the
    # next-stage guard (``status == SCRAPED`` for CONVERT) passes.
    fresh = store.pages.find_by_id(page.id) or page
    if fresh.status is not PageStatus.SCRAPED:
        fresh = fresh.model_copy(update={"status": PageStatus.SCRAPED})
    enqueue_next_stage_for_page(store, page=fresh, run=run, current_stage=RunStage.FETCH)


# ---------------------------------------------------------------------------
# CONVERT_PAGE
# ---------------------------------------------------------------------------


@capture("convert")
def run_convert(store: Store, job: object, *, settings: Settings | None = None) -> str:
    """Convert the HTML of a page to Markdown + frontmatter + layout.

    Returns ``"ok"`` on success, ``"skipped"`` when the page is
    already converted, ``"failed"`` on any error.
    """
    page_id = _payload_page_id(job)
    if page_id is None:
        return "failed"
    page = store.pages.find_by_id(page_id)
    if page is None:
        return "failed"
    rlog = find_run_logger(page.run_id) if page.run_id else None
    if page.markdown_path:
        run_obj = store.runs.find_by_id(page.run_id) if page.run_id else None
        if not (run_obj and run_obj.force):
            if rlog:
                rlog.log_skip(str(page.source_url), "ya convertido a Markdown", stage="CONVERT")
            _enqueue_next_after_convert(store, page)
            return "skipped"
    if not page.file_path:
        return "failed"
    if settings is None:
        settings = load_settings()
    try:
        html = read_html(Path(page.file_path))
    except Exception as exc:
        logger.warning("convert: cannot read %s: %s", page.file_path, exc)
        if rlog:
            rlog.log_failure(
                str(page.source_url),
                "CONVERT",
                classify_failure(str(page.source_url), "CONVERT", exc, clean_trace=str(exc)),
            )
        from docscraper.core.capture import capture_exception

        capture_exception(
            exc,
            stage="convert",
            settings=settings,
            run_id=page.run_id,
            url=str(page.source_url),
        )
        return "failed"
    site: SiteConfig | None = _load_site(page.tech)  # type: ignore[assignment]
    adapter_name: str | None = None
    try:
        import asyncio
        import concurrent.futures

        source_url_str = str(page.source_url)
        if site is not None and page.tech != "adhoc":
            from docscraper.extract.registry import get_adapter_for

            adapter = get_adapter_for(site)
        else:
            from docscraper.extract.generic import GenericAdapter

            adapter = GenericAdapter()

        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            loop = None

        if loop is not None and loop.is_running():
            with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
                extracted = pool.submit(
                    lambda: asyncio.run(adapter.extract(html, source_url_str))
                ).result()
        else:
            extracted = asyncio.run(adapter.extract(html, source_url_str))

        if extracted.content and len(extracted.content.strip()) > 50:
            html = extracted.content
        if extracted.title and not page.title:
            page = page.model_copy(update={"title": extracted.title})
        if hasattr(extracted, "metadata") and isinstance(extracted.metadata, dict):
            adapter_name = extracted.metadata.get("adapter")
    except Exception as exc:
        logger.debug("extraction on convert failed: %s", exc)

    try:
        mermaid_tables = os.environ.get("DOCSCRAPER_MERMAID_TABLES", "0") == "1"
        result = md_convert(
            html,
            ctx=ConvertContext(
                source_url=str(page.source_url),
                tables_as_mermaid=mermaid_tables,
            ),
        )
    except Exception as exc:
        logger.warning("convert: convert() failed: %s", exc)
        if rlog:
            rlog.log_failure(
                str(page.source_url),
                "CONVERT",
                classify_failure(str(page.source_url), "CONVERT", exc, clean_trace=str(exc)),
            )
        from docscraper.core.capture import capture_exception

        capture_exception(
            exc,
            stage="convert",
            settings=settings,
            run_id=page.run_id,
            url=str(page.source_url),
        )
        return "failed"
    body = result.markdown
    if os.environ.get("DOCSCRAPER_MERMAID_TABLES", "0") == "1":
        from docscraper.convert.mermaid_table import parse_and_convert_markdown_tables

        body = parse_and_convert_markdown_tables(body)
    # ``scraped_at`` is what marks a page as fetched. Rows converted
    # without a prior fetch (or written by older versions) may not have
    # it, so fall back to the row timestamps instead of losing the
    # frontmatter entirely.
    effective_page = (
        page
        if page.scraped_at
        else page.model_copy(update={"scraped_at": page.updated_at or utcnow()})
    )
    if site is not None:
        try:
            fm = build_frontmatter(effective_page, site=site)
            body = prepend(body, fm)
        except Exception as exc:
            logger.warning("convert: frontmatter failed for %s: %s", page.source_url, exc)
        if not adapter_name:
            adapter_name = (
                getattr(site, "name", None) or getattr(site, "adapter", None) or site.tech
            )
    else:
        try:
            source_type = "direct"
            if page.run_id:
                run_obj = store.runs.find_by_id(page.run_id)
                if run_obj and run_obj.config_ref and "source_type=" in run_obj.config_ref:
                    source_type = run_obj.config_ref.split("source_type=", 1)[1].split(";")[0]
            extra = {
                "source_type": source_type,
                "extracted_at": (effective_page.scraped_at or utcnow()).isoformat(),
            }
            fm = build_frontmatter(effective_page, site=None, extra=extra)
            body = prepend(body, fm)
        except Exception as exc:
            logger.warning("convert: frontmatter failed for %s: %s", page.source_url, exc)
        if adapter_name is None:
            adapter_name = "generic"
    if page.tech == "adhoc":
        from docscraper.layout import adhoc_page_outpath

        out_path = adhoc_page_outpath(
            str(page.source_url),
            run_id=page.run_id or "adhoc",
            out_root=Path(settings.output_dir),
            suffix=".md",
        )
    else:
        out_path = page_outpath(
            str(page.source_url),
            tech=page.tech,
            version=page.version,
            out_root=Path(settings.output_dir),
        )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(body, encoding="utf-8")
    now = utcnow()
    store.conn.execute(
        "UPDATE pages SET markdown_path = ?, adapter = ?, "
        "title = COALESCE(title, ?), updated_at = ? WHERE id = ?",
        (str(out_path), adapter_name, page.title, now.isoformat(), page_id),
    )
    store.conn.commit()
    if rlog:
        headings_cnt = body.count("\n# ") + body.count("\n## ") + body.count("\n### ")
        code_cnt = body.count("```") // 2
        rlog.log_extract(
            str(page.source_url),
            adapter_name=adapter_name or "generic",
            title=page.title,
            headings_count=headings_cnt,
            code_blocks_count=code_cnt,
        )
        actual_backend = getattr(result, "backend", None) or get_backend()
        rlog.log_convert(
            str(page.source_url),
            backend=actual_backend,
            bytes_count=len(body.encode("utf-8")),
            out_path=str(out_path),
        )
        rlog.log_export(str(page.source_url), dest=str(out_path))
    _append_event(
        store,
        run_id=page.run_id,
        type="page_converted",
        message=f"converted {page.source_url} → {out_path}",
        url=str(page.source_url),
    )
    # Chain: enqueue VALIDATE_PAGE if the run includes the validate stage.
    _enqueue_next_after_convert(store, page)
    return "ok"


def _enqueue_next_after_convert(store: Store, page: Page) -> None:
    if not page.run_id:
        return
    from docscraper.core.models import RunStage
    from docscraper.pipeline import enqueue_next_stage_for_page

    run = store.runs.find_by_id(page.run_id)
    if run is None or run.status in (RunStatus.CANCELLED, RunStatus.FAILED):
        return
    # Re-read the page from the DB so the next-stage guard sees the
    # new ``markdown_path``.
    fresh = store.pages.find_by_id(page.id) or page
    enqueue_next_stage_for_page(store, page=fresh, run=run, current_stage=RunStage.CONVERT)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _payload_page_id(job: object) -> str | None:
    payload = getattr(job, "payload", None) or {}
    if not isinstance(payload, dict):
        return None
    value = payload.get("page_id")
    return str(value) if value is not None else None


def _load_site(tech: str) -> object:
    """Best-effort load of the :class:`SiteConfig` for ``tech``."""
    import yaml

    from docscraper.core.models import SiteConfig

    candidates = [
        Path("configs") / "sites" / f"{tech}.yaml",
        Path(".") / "configs" / "sites" / f"{tech}.yaml",
    ]
    for path in candidates:
        if path.exists():
            try:
                raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
                return SiteConfig(**raw)
            except Exception:
                return None
    return None


def _append_event(
    store: Store,
    *,
    run_id: str | None,
    type: str,
    message: str,
    url: str,
) -> None:
    """Append a structured event without raising on persistence errors."""
    try:
        event = Event(
            id=new_id(),
            run_id=run_id,
            job_id=None,
            ts=datetime.now(UTC),
            level=EventLevel.INFO,
            type=EventType(type),
            message=message,
            context={"url": url},
        )
        store.events.append(event)
    except Exception:  # pragma: no cover - defensive
        pass


def _append_event_for_job(
    store: Store,
    job: object,
    *,
    type: str,
    message: str,
    level: EventLevel = EventLevel.INFO,
    context: dict[str, object] | None = None,
) -> None:
    """Append a structured event tied to a job's run_id."""
    run_id = getattr(job, "run_id", None)
    job_id = getattr(job, "id", None)
    try:
        event = Event(
            id=new_id(),
            run_id=run_id,
            job_id=job_id,
            ts=datetime.now(UTC),
            level=level,
            type=EventType(type),
            message=message,
            context=context or {},
        )
        store.events.append(event)
    except Exception:  # pragma: no cover - defensive
        pass


# ---------------------------------------------------------------------------
# DISCOVER (Fase 35)
# ---------------------------------------------------------------------------


@capture("discover")
def run_discover(store: Store, job: object, *, settings: Settings | None = None) -> str:
    """Run the URL discoverer pipeline for the run's tech+version.

    Resolves ``latest`` if needed, runs the discoverers, upserts
    :class:`Page` rows, and enqueues the next per-page stage
    (``FETCH_PAGE`` if ``RunStage.FETCH`` is in the run's stages, else
    ``CONVERT_PAGE`` if the page already has a ``file_path`` and the
    run is skipping fetch).
    """
    from docscraper.core.models import RunStage
    from docscraper.pipeline import discover_sync, enqueue_next_stage_for_page

    payload = _payload_dict(job)
    run_id = payload.get("run_id")
    if not run_id:
        logger.warning("discover: missing run_id in payload")
        return "failed"
    run = store.runs.find_by_id(str(run_id))
    if run is None:
        logger.warning("discover: run_id=%s not found", run_id)
        return "failed"

    raw_stages = payload.get("stages") or [s.value for s in run.stages]
    if isinstance(raw_stages, (list, tuple)):
        stages = [RunStage(s) for s in raw_stages]
    else:
        stages = list(run.stages)
    if run.stages != stages:
        run = run.model_copy(update={"stages": stages})

    try:
        pages = discover_sync(store, run=run, settings=settings)
    except FileNotFoundError as exc:
        logger.warning("discover: %s", exc)
        from docscraper.core.capture import capture_exception

        capture_exception(
            exc,
            stage="discover",
            settings=settings,
            run_id=run.id,
            tech=run.tech,
            version=run.version,
        )
        _append_event_for_job(
            store,
            job,
            type="discover_failed",
            message=str(exc),
            level=EventLevel.WARNING,
        )
        return "failed"
    except Exception as exc:
        logger.warning("discover: %s: %s", type(exc).__name__, exc)
        from docscraper.core.capture import capture_exception

        capture_exception(
            exc,
            stage="discover",
            settings=settings,
            run_id=run.id,
            tech=run.tech,
            version=run.version,
        )
        _append_event_for_job(
            store,
            job,
            type="discover_failed",
            message=f"discover failed: {type(exc).__name__}: {exc}",
            level=EventLevel.WARNING,
        )
        return "failed"

    _append_event_for_job(
        store,
        job,
        type="discover_done",
        message=f"discovered {len(pages)} pages for tech={run.tech} version={run.version}",
        context={"discovered": len(pages)},
    )

    # Enqueue per-page next stage (FETCH_PAGE if requested, else
    # CONVERT_PAGE for pages that already have a file_path).
    enqueued = 0
    for page in pages:
        enqueued += enqueue_next_stage_for_page(
            store, page=page, run=run, current_stage=RunStage.DISCOVER
        )

    # Run-scoped stages (LINK_CHECK/EXPORT) are enqueued by the
    # post-completion hook once the per-page chain has no active jobs.

    return "ok"


# ---------------------------------------------------------------------------
# VALIDATE_PAGE (Fase 35)
# ---------------------------------------------------------------------------


@capture("validate")
def run_validate(store: Store, job: object, *, settings: Settings | None = None) -> str:
    """Run the quality validators on one page and record the result.

    The job payload must contain ``page_id``. The per-page chain ends
    here; the worker's post-completion hook enqueues the run-scoped
    ``LINK_CHECK``/``EXPORT`` stages once every page is terminal.
    """
    from docscraper.quality import DEFAULT_VALIDATORS, validate_page

    payload = _payload_dict(job)
    page_id = payload.get("page_id")
    if not page_id:
        logger.warning("validate: missing page_id in payload")
        return "failed"
    page = store.pages.find_by_id(str(page_id))
    if page is None:
        logger.warning("validate: page_id=%s not found", page_id)
        return "failed"
    if page.status is PageStatus.DUPLICATE:
        logger.info("validate: page_id=%s is a duplicate alias; skipping", page_id)
        return "skipped"
    if not page.markdown_path:
        logger.warning("validate: page_id=%s has no markdown_path", page_id)
        return "failed"
    md_path = Path(page.markdown_path)
    if not md_path.exists():
        logger.warning("validate: markdown missing on disk: %s", md_path)
        return "failed"
    content = md_path.read_text(encoding="utf-8")
    result = validate_page(page, content, validators=DEFAULT_VALIDATORS)
    _persist_quality_result(store, page=page, result=result)
    _publish_quality_error(page=page, result=result, settings=settings)
    if page.run_id:
        rlog = find_run_logger(page.run_id)
        if rlog:
            rlog.log_quality(
                str(page.source_url),
                verdict=result.status.value,
                reason=result.reason or None,
            )
            if result.status.value == "failed":
                rlog.log_failure(
                    str(page.source_url),
                    "QUALITY",
                    classify_failure(
                        str(page.source_url),
                        "QUALITY",
                        result.reason or "Calidad no superada",
                    ),
                )
    _append_event_for_job(
        store,
        job,
        type="page_validated",
        message=(
            f"validated {page.source_url} status={result.status.value} reason={result.reason}"
        ),
        context={
            "page_id": page.id,
            "status": result.status.value,
            "reason": result.reason,
        },
    )
    # The per-page chain ends at VALIDATE; run-scoped stages are
    # advanced by the worker's post-completion hook.
    return "ok"


def _persist_quality_result(store: Store, *, page: Page, result: Any) -> None:
    """Insert a row in ``quality_results`` for ``result``."""
    from docscraper.core.models import utcnow
    from docscraper.store.quality import QualityResult

    row = QualityResult(
        id=new_id(),
        page_id=page.id,
        run_id=page.run_id,
        status=result.status.value,
        reason=result.reason,
        sample_path=result.sample,
        created_at=utcnow(),
    )
    cols = ("id", "page_id", "run_id", "status", "reason", "sample_path", "created_at")
    placeholders = ", ".join(["?"] * len(cols))
    values = (
        row.id,
        row.page_id,
        row.run_id,
        row.status,
        row.reason,
        row.sample_path,
        row.created_at.isoformat(),
    )
    with contextlib.suppress(Exception):
        store.execute(
            f"INSERT INTO quality_results ({', '.join(cols)}) VALUES ({placeholders})",
            values,
        )


def _publish_quality_error(*, page: Page, result: Any, settings: Settings | None = None) -> None:
    """Phase 40: publish ``result`` to the ``errors`` table when it
    isn't ``ok``.

    Severity mapping:

    * ``suspicious`` → ``warning`` (operator should look at it)
    * ``failed`` → ``error`` (the page is broken)
    * ``ok`` → nothing (we don't log clean pages)

    The error row carries the validator's reason and the page's
    ``page_id`` and ``run_id`` so the audit dashboard (Fase 41)
    can navigate from an error to its source.
    """
    status = result.status.value
    if status == "ok":
        return
    from docscraper.core.capture import capture_exception
    from docscraper.core.errors import DomainValidationError

    severity = "warning" if status == "suspicious" else "error"
    exc = DomainValidationError(
        result.reason or f"quality {status}",
        context={"page_id": page.id, "validator_status": status},
    )

    sample_content: bytes | str | None = None
    if page.file_path and Path(page.file_path).is_file():
        with contextlib.suppress(Exception):
            sample_content = Path(page.file_path).read_bytes()
    if sample_content is None and page.markdown_path and Path(page.markdown_path).is_file():
        with contextlib.suppress(Exception):
            sample_content = Path(page.markdown_path).read_bytes()
    if sample_content is None and hasattr(result, "sample") and result.sample:
        sample_content = str(result.sample)

    capture_exception(
        exc,
        stage="validate",
        category="quality",
        severity=severity,
        run_id=page.run_id,
        url=str(page.source_url),
        tech=page.tech,
        version=page.version,
        sample=sample_content,
        settings=settings,
    )


# ---------------------------------------------------------------------------
# LINK_CHECK (Fase 35)
# ---------------------------------------------------------------------------


@capture("link_check")
def run_link_check(store: Store, job: object, *, settings: Settings | None = None) -> str:
    """Run the link checker for the run's corpus and persist results.

    Two modes:

    * ``payload.page_id`` set: per-page mode (one row in
      ``link_results``).
    * ``payload.scope == "run"`` (default for orchestrator): runs the
      global :func:`check_links` over the corpus and writes a single
      row keyed by ``run_id``.
    """
    from docscraper.links import check_links as _check_links

    payload = _payload_dict(job)
    run_id = payload.get("run_id")
    tech = payload.get("tech")
    version = payload.get("version")
    if not run_id or not tech or not version:
        logger.warning("link_check: missing run_id/tech/version in payload")
        return "failed"
    settings = settings or load_settings()
    out_root = Path(settings.output_dir)

    page_id = payload.get("page_id")
    if page_id:
        # Per-page mode: re-run the checker but aggregate only this
        # page's links.
        return _link_check_per_page(
            store, str(page_id), out_root, str(run_id), str(tech), str(version)
        )
    report = _check_links(out_root, tech=str(tech), version=str(version))
    _persist_link_result(
        store,
        run_id=str(run_id),
        page_id=None,
        tech=str(tech),
        version=str(version),
        report=report,
    )
    _append_event_for_job(
        store,
        job,
        type="link_check_done",
        message=(
            f"link check tech={tech} version={version}: "
            f"broken={len(report.internal_broken)} anchors={len(report.anchor_broken)}"
        ),
        context={
            "broken": len(report.internal_broken),
            "anchors": len(report.anchor_broken),
            "files_scanned": report.files_scanned,
        },
    )
    return "ok"


def _link_check_per_page(
    store: Store, page_id: str, out_root: Path, run_id: str, tech: str, version: str
) -> str:
    page = store.pages.find_by_id(page_id)
    if page is None or not page.markdown_path:
        return "failed"
    md_path = Path(page.markdown_path)
    if not md_path.exists():
        return "failed"
    report = _link_check_for_one(md_path, out_root, tech=tech, version=version)
    _persist_link_result(
        store,
        run_id=run_id,
        page_id=page.id,
        tech=tech,
        version=version,
        report=report,
    )
    return "ok"


def _link_check_for_one(md_path: Path, out_root: Path, *, tech: str, version: str) -> Any:
    """Build a :class:`LinkReport` for a single MD file."""
    from docscraper.links.checker import (
        _LINK_RE,
        BrokenAnchor,
        BrokenLink,
        LinkReport,
        _extract_source_url,
        _infer_source_url,
        _is_anchor_or_non_http,
        _is_internal_shape,
        _resolve_relative_url,
        _strip_frontmatter,
    )
    from docscraper.links.link_map import build_link_map, extract_anchors

    text = md_path.read_text(encoding="utf-8")
    body = _strip_frontmatter(text)
    source_url = _extract_source_url(text) or _infer_source_url(
        md_path, out_root, tech, version, base_url=None
    )
    if not source_url:
        return LinkReport()
    # Build a small link map from the corpus rooted at md_path.
    corpus_root = out_root / tech / version
    md_files = sorted(corpus_root.rglob("index.md"))
    pages: list[Any] = []
    anchor_maps: dict[str, dict[str, str]] = {}
    for other in md_files:
        other_text = other.read_text(encoding="utf-8")
        other_body = _strip_frontmatter(other_text)
        other_url = _extract_source_url(other_text) or _infer_source_url(
            other, out_root, tech, version, base_url=None
        )
        if not other_url:
            continue
        pages.append(_FakeLinkPage(source_url=other_url, markdown_path=str(other)))
        anchor_maps[str(other)] = extract_anchors(other_body)
    link_map = build_link_map(pages, base_url=None, anchor_maps=anchor_maps)

    internal_broken: list[BrokenLink] = []
    anchor_broken: list[BrokenAnchor] = []
    total = 0
    internal_total = 0
    external_total = 0
    for line_no, line in enumerate(body.splitlines(), start=1):
        for match in _LINK_RE.finditer(line):
            total += 1
            url = match.group(3)
            if _is_anchor_or_non_http(url):
                continue
            resolved_url = url
            if not url.startswith(("http://", "https://", "#")):
                resolved_url = _resolve_relative_url(url, from_source_url=source_url)
            resolved = link_map.resolve(resolved_url, from_md=md_path)
            if resolved is None:
                if _is_internal_shape(url, base_url=None):
                    internal_broken.append(
                        BrokenLink(
                            md_path=md_path,
                            raw_url=url,
                            reason="not_in_link_map",
                            line=line_no,
                        )
                    )
                    internal_total += 1
                else:
                    external_total += 1
                continue
            internal_total += 1
            if resolved.anchor and resolved.target_md is not None:
                target_anchors = anchor_maps.get(str(resolved.target_md), {})
                if resolved.anchor not in target_anchors.values():
                    anchor_broken.append(
                        BrokenAnchor(
                            md_path=md_path,
                            raw_fragment=resolved.anchor,
                            target_md=resolved.target_md,
                            available_anchors=sorted(target_anchors.values()),
                        )
                    )
    return LinkReport(
        total_links=total,
        internal_total=internal_total,
        external_total=external_total,
        internal_broken=internal_broken,
        anchor_broken=anchor_broken,
        files_scanned=1,
        pages_indexed=1,
    )


def _persist_link_result(
    store: Store,
    *,
    run_id: str,
    page_id: str | None,
    tech: str,
    version: str,
    report: Any,
) -> None:
    from docscraper.core.models import utcnow
    from docscraper.store.row_mapping import dumps_json

    broken_payload = [
        {"md_path": str(b.md_path), "raw_url": b.raw_url, "reason": b.reason, "line": b.line}
        for b in report.internal_broken
    ]
    anchor_payload = [
        {
            "md_path": str(a.md_path),
            "raw_fragment": a.raw_fragment,
            "target_md": str(a.target_md),
            "available_anchors": a.available_anchors,
        }
        for a in report.anchor_broken
    ]
    cols = (
        "id",
        "page_id",
        "run_id",
        "tech",
        "version",
        "total_links",
        "internal_total",
        "external_total",
        "broken_count",
        "anchor_count",
        "broken",
        "anchors",
        "created_at",
    )
    placeholders = ", ".join(["?"] * len(cols))
    values: tuple[Any, ...] = (
        new_id(),
        page_id,
        run_id,
        tech,
        version,
        report.total_links,
        report.internal_total,
        report.external_total,
        len(report.internal_broken),
        len(report.anchor_broken),
        dumps_json(broken_payload),
        dumps_json(anchor_payload),
        utcnow().isoformat(),
    )
    with contextlib.suppress(Exception):
        store.execute(
            f"INSERT INTO link_results ({', '.join(cols)}) VALUES ({placeholders})",
            values,
        )


class _FakeLinkPage:
    """Duck-typed page for :func:`build_link_map` (per-page link check)."""

    def __init__(self, *, source_url: str, markdown_path: str) -> None:
        self.source_url = source_url
        self.markdown_path = markdown_path


# ---------------------------------------------------------------------------
# EXPORT_NOTION (Fase 33 / Bloque I)
# ---------------------------------------------------------------------------


@capture("export_notion", category="notion")
def run_export_notion(
    store: Store,
    job: object,
    *,
    settings: Settings | None = None,
) -> str:
    """Export a single page to Notion, idempotent on the content hash.

    The job payload must contain ``page_id`` (single page mode). For
    a run-scoped enqueue the payload may also contain ``scope: "run"``
    in which case the handler iterates every page in ``(tech,
    version)`` that has a ``markdown_path``. The per-page result is
    persisted in the ``exports`` table.
    """
    payload = _payload_dict(job)
    page_id = payload.get("page_id") if payload else None
    settings = settings or load_settings()
    if not settings.notion_token:
        logger.warning("export_notion: DOCSCRAPER_NOTION_TOKEN is not set; marking failed")
        return "failed"

    from docscraper.notion.client import NotionAPIError, NotionClientWrapper
    from docscraper.notion.exporter import (
        NotionExportError,
        PageExporter,
        record_outcome,
    )

    if page_id:
        pages_to_export = [store.pages.find_by_id(str(page_id))]
    else:
        tech = (payload or {}).get("tech")
        version = (payload or {}).get("version")
        if not tech or not version:
            logger.warning("export_notion: missing page_id and no tech/version in payload")
            return "failed"
        pages_to_export = [
            p for p in store.pages.list_for_tech_version(str(tech), str(version)) if p.markdown_path
        ]

    pages_to_export = [p for p in pages_to_export if p is not None]
    if not pages_to_export:
        return "skipped"

    client = NotionClientWrapper(settings)
    try:
        exporter = PageExporter(store, client, settings=settings)
        any_failed = False
        for page in pages_to_export:
            # ``pages_to_export`` is filtered to non-None rows above.
            assert page is not None
            try:
                outcome = exporter.export(page)
            except NotionExportError as exc:
                logger.warning("export_notion: %s: %s", page.id, exc)
                from docscraper.core.capture import capture_exception

                capture_exception(
                    exc,
                    stage="export_notion",
                    category="notion",
                    settings=settings,
                    run_id=page.run_id,
                    tech=page.tech,
                    version=page.version,
                    url=str(page.source_url),
                )
                record_outcome(
                    store,
                    run_id=page.run_id or "",
                    page_id=page.id,
                    outcome=_failed_outcome(str(exc)),
                )
                any_failed = True
                continue
            except NotionAPIError as exc:
                logger.warning("export_notion: notion API error for %s: %s", page.id, exc)
                from docscraper.core.capture import capture_exception

                capture_exception(
                    exc,
                    stage="export_notion",
                    category="notion",
                    settings=settings,
                    run_id=page.run_id,
                    tech=page.tech,
                    version=page.version,
                    url=str(page.source_url),
                )
                record_outcome(
                    store,
                    run_id=page.run_id or "",
                    page_id=page.id,
                    outcome=_failed_outcome(str(exc)),
                )
                any_failed = True
                continue
            record_outcome(store, run_id=page.run_id or "", page_id=page.id, outcome=outcome)
            _append_event(
                store,
                run_id=page.run_id,
                type="page_exported",
                message=(
                    f"notion export {outcome.status.value} for {page.source_url} "
                    f"-> {outcome.notion_page_id}"
                ),
                url=str(page.source_url),
            )
    finally:
        client.close()
    return "failed" if any_failed else "ok"


def _payload_dict(job: object) -> dict[str, object]:
    payload = getattr(job, "payload", None) or {}
    if not isinstance(payload, dict):
        return {}
    return dict(payload)


def _failed_outcome(error: str) -> ExportOutcome:
    return ExportOutcome(
        status=ExportStatus.FAILED,
        notion_page_id=None,
        error=error,
        content_hash="",
    )


__all__ = [
    "run_fetch",
    "run_convert",
    "run_discover",
    "run_validate",
    "run_link_check",
    "run_export_notion",
    "run_audit_links",
]


# ---------------------------------------------------------------------------
# run_audit_links (Phase 42)
# ---------------------------------------------------------------------------


def run_audit_links(
    store: Store,
    job: object,
    *,
    settings: Settings | None = None,
) -> str:
    """Walk the corpus and HEAD/GET every unique external link.

    Triggered by ``POST /v1/audit/scan``. The job's ``payload`` is::

        {
            "tech":        str,
            "version":     str,
            "sample_size": int,         # max unique targets (default 50)
            "method":      "HEAD"|"GET",
            "force":       bool,         # re-check even if recent row exists
        }

    For each target, we record one row in ``link_checks`` with the
    HTTP status, error (if any), method, and duration. Internal
    links (same host) are skipped. The function uses ``httpx``
    directly (no headless browser); rate limiting and robots.txt
    enforcement are delegated to ``Settings.http_concurrent_per_host``
    (Fase 29) which the worker runner enforces globally.
    """
    from datetime import UTC, datetime

    import httpx

    payload = _payload_dict(job)
    tech = str(payload.get("tech") or "")
    version = str(payload.get("version") or "")
    raw_sample = payload.get("sample_size")
    sample_size = int(str(raw_sample)) if raw_sample is not None else 50
    method = str(payload.get("method") or "HEAD").upper()
    if method not in ("HEAD", "GET"):
        logger.warning("audit_links: invalid method %s, defaulting to HEAD", method)
        method = "HEAD"
    run_id = str(getattr(job, "run_id", "") or "")
    if not tech or not version or not run_id:
        logger.warning("audit_links: missing tech/version/run_id in payload")
        return "failed"

    if settings is None:
        settings = load_settings()
    out_root = Path(settings.output_dir)
    md_root = out_root / tech / version
    if not md_root.is_dir():
        logger.warning("audit_links: corpus not found at %s", md_root)
        return "failed"

    # Collect external links from the corpus, deduped, capped.
    targets = _collect_external_links(md_root, sample_size=sample_size, base_url=None)
    if not targets:
        logger.info("audit_links: no external links found in %s", md_root)
        return "ok"

    rows: list[dict[str, Any]] = []
    checked_at = datetime.now(UTC)
    timeout = float(getattr(settings, "http_timeout_seconds", 15) or 15)
    with httpx.Client(timeout=timeout, follow_redirects=True) as client:
        for source_url, target_url in targets:
            ok, status_code, error, duration_ms = _check_link(client, target_url, method=method)
            rows.append(
                {
                    "run_id": run_id,
                    "source_url": source_url,
                    "target_url": target_url,
                    "status_code": status_code,
                    "ok": int(ok),
                    "method": method,
                    "error": error,
                    "duration_ms": duration_ms,
                    "checked_at": checked_at,
                }
            )
    inserted = store.link_checks.bulk_insert(rows)
    logger.info(
        "audit_links: run_id=%s tech=%s version=%s checked=%d inserted=%d",
        run_id,
        tech,
        version,
        len(rows),
        inserted,
    )
    return "ok"


def _collect_external_links(
    md_root: Path,
    *,
    sample_size: int,
    base_url: str | None,
) -> list[tuple[str, str]]:
    """Walk ``md_root`` and return up to ``sample_size`` external links.

    Each returned tuple is ``(source_page_url, target_url)`` where
    the source is reconstructed from the file path (best-effort;
    we don't store source URLs in the MD body, so we use the
    ``source_url`` frontmatter field when present).
    """
    import re
    from urllib.parse import urlsplit

    seen: set[str] = set()
    out: list[tuple[str, str]] = []
    link_re = re.compile(r"\[[^\]]*\]\((https?://[^\s)]+)")
    frontmatter_url_re = re.compile(r"^source_url:\s*['\"]?([^'\"\n]+?)['\"]?\s*$", re.MULTILINE)
    for md_path in sorted(md_root.rglob("index.md")):
        text = md_path.read_text(encoding="utf-8", errors="replace")
        # Skip the frontmatter for link extraction but use it for
        # the source URL of this page.
        m = frontmatter_url_re.search(text)
        source_url = m.group(1) if m else base_url or ""
        for m2 in link_re.finditer(text):
            target = m2.group(1)
            host = urlsplit(target).netloc.lower()
            if not host or host.startswith("localhost") or host.startswith("127."):
                continue
            if target in seen:
                continue
            seen.add(target)
            out.append((source_url, target))
            if len(out) >= sample_size:
                return out
    return out


def _check_link(
    client: Any,
    target_url: str,
    *,
    method: str,
) -> tuple[bool, int | None, str | None, int]:
    """Test a single URL; return ``(ok, status_code, error, duration_ms)``."""
    import time

    started = time.monotonic()
    try:
        response = client.request(method, target_url)
    except Exception as exc:
        duration = int((time.monotonic() - started) * 1000)
        return False, None, f"{type(exc).__name__}: {exc}"[:512], duration
    duration = int((time.monotonic() - started) * 1000)
    status = int(response.status_code)
    ok = 200 <= status < 400
    error = None if ok else f"HTTP {status}"
    return ok, status, error, duration
