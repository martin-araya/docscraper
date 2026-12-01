"""Audit endpoints (Phase 42 — Bloque K, generalised in Fase 48).

Routes:

* ``GET  /v1/audit/sitemap/:tech/:version``        list discovered URLs with status
* ``GET  /v1/audit/coverage/:tech/:version``       summary: discovered vs scraped
* ``GET  /v1/audit/selectors/:tech``               conversion-rate proxy
* ``GET  /v1/audit/links/:run_id``                 link_results for a run
* ``GET  /v1/audit/links-external/:run_id``        link_checks for a run
* ``POST /v1/audit/scan``                          enqueue a link-check job
* ``GET  /v1/audit/links-external/:run_id/stream`` SSE for new link_checks
  (scope ``audit:<run_id>``)

The "selectors" and "generic extractor" endpoints are proxies:
we don't yet track which adapter extracted each page (that's a
Fase 43 migration), so we estimate "fell back to the generic
extractor" as ``COUNT(pages WHERE status='scraped' AND
markdown_path IS NULL)`` — pages that were fetched but never
converted. Operators see this number and dig in.

This module does NOT use ``from __future__ import annotations``
because Robyn's path/query parameter resolver (and the Pydantic
body detection) needs real class objects, not string annotations.
"""

import json
import logging
from typing import Any

from pydantic import BaseModel, ConfigDict, Field
from robyn import Response, Robyn

from docscraper.api.auth_stream import STREAM_TOKEN_PREFIX, get_stream_signer
from docscraper.api.deps import open_store
from docscraper.api.router_helper import make_router
from docscraper.core.config import Settings
from docscraper.core.models import PageStatus

logger = logging.getLogger("docscraper.api.audit")

# Statuses we know about. Re-exported from core.models for the
# sitemap filter; not all 9 enums are interesting here (we drop
# ``pending`` because a "discovered" page that hasn't been fetched
# is normal).
_KNOWN_PAGE_STATUSES = {
    "scraped",
    "failed",
    "excluded",
    "duplicate",
    "skipped",
    "changed",
}


# ---------------------------------------------------------------------------
# Request schemas (Pydantic bodies for POST endpoints)
# ---------------------------------------------------------------------------


class AuditScanRequest(BaseModel):
    """Body of ``POST /v1/audit/scan``."""

    model_config = ConfigDict(extra="forbid")

    tech: str = Field(min_length=1, max_length=64, pattern=r"^[a-z0-9][a-z0-9_-]*$")
    version: str = Field(min_length=1, max_length=64)
    sample_size: int = Field(default=50, ge=1, le=1000)
    method: str = Field(default="HEAD")
    force: bool = False


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _json(status: int, payload: Any) -> Response:
    return Response(
        status_code=status,
        body=json.dumps(payload, default=str),
        headers={"content-type": "application/json"},
    )


def _bad_request(detail: str) -> Response:
    return _json(400, {"error": "bad_request", "detail": detail})


def _not_found(detail: str) -> Response:
    return _json(404, {"error": "not_found", "detail": detail})


def _section_key(url: str | None) -> str:
    """Bucket a page URL into a section label for the coverage report.

    The first non-empty path segment after the host. Falls back to
    ``"/"`` for the root.
    """
    if not url:
        return "/"
    from urllib.parse import urlsplit

    parts = urlsplit(url)
    path = parts.path or "/"
    segments = [s for s in path.split("/") if s]
    if not segments:
        return "/"
    return f"/{segments[0]}/"


# ---------------------------------------------------------------------------
# install
# ---------------------------------------------------------------------------


def install(app: Robyn, settings: Settings) -> None:
    """Register the audit routes on ``app``."""

    v1, include_v1 = make_router(app, prefix="/v1")

    # ------------------------------------------------------------ sitemap

    @v1.get(
        "/audit/sitemap/:tech/:version",
        openapi_tags=["audit"],
        openapi_name="audit_sitemap",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _sitemap(
        tech: str,
        version: str,
        status: str = "",
        limit: int = 50,
        after: str = "",
    ) -> Response:
        try:
            cap = max(1, min(int(settings.api_pages_max_limit), int(limit)))
        except (TypeError, ValueError):
            return _bad_request(f"invalid limit: {limit!r}")
        if status and status not in _KNOWN_PAGE_STATUSES:
            return _bad_request(
                f"invalid status {status!r}; expected one of {sorted(_KNOWN_PAGE_STATUSES)}"
            )
        page_status: PageStatus | None = PageStatus(status) if status else None
        with open_store(settings) as store:
            pages = store.pages.list_pages(
                tech=tech,
                version=version,
                status=page_status,
                limit=cap,
                after=after or None,
            )
        next_cursor = pages[-1].id if len(pages) == cap else None
        return _json(
            200,
            {
                "items": [p.model_dump(mode="json") for p in pages],
                "next_cursor": next_cursor,
            },
        )

    # ----------------------------------------------------------- coverage

    @v1.get(
        "/audit/coverage/:tech/:version",
        openapi_tags=["audit"],
        openapi_name="audit_coverage",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _coverage(tech: str, version: str) -> Response:
        with open_store(settings) as store:
            rows = store.fetchall(
                "SELECT status, COUNT(*) AS c FROM pages "
                "WHERE tech = ? AND version = ? GROUP BY status",
                (tech, version),
            )
            counts = {r["status"]: int(r["c"]) for r in rows}
            total = sum(counts.values())
            section_rows = store.fetchall(
                "SELECT source_url, status FROM pages WHERE tech = ? AND version = ?",
                (tech, version),
            )
        by_section: dict[str, dict[str, int]] = {}
        for r in section_rows:
            sec = _section_key(str(r["source_url"]))
            bucket = by_section.setdefault(sec, {"total": 0, "scraped": 0})
            bucket["total"] += 1
            if r["status"] == "scraped":
                bucket["scraped"] += 1
        return _json(
            200,
            {
                "tech": tech,
                "version": version,
                "discovered": total,
                "by_status": counts,
                "by_section": by_section,
            },
        )

    # ----------------------------------------------------------- selectors

    @v1.get(
        "/audit/selectors/:tech",
        openapi_tags=["audit"],
        openapi_name="audit_selectors",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _selectors(tech: str) -> Response:
        with open_store(settings) as store:
            row = store.fetchone(
                "SELECT "
                "  SUM(CASE WHEN status = 'scraped' THEN 1 ELSE 0 END) AS scraped_total, "
                "  SUM(CASE WHEN status = 'scraped' AND markdown_path IS NOT NULL "
                "      THEN 1 ELSE 0 END) AS converted_total, "
                "  SUM(CASE WHEN status = 'scraped' AND markdown_path IS NOT NULL "
                "      AND adapter = '_generic_' THEN 1 ELSE 0 END) AS generic_total, "
                "  SUM(CASE WHEN status = 'scraped' AND markdown_path IS NOT NULL "
                "      AND adapter IS NULL THEN 1 ELSE 0 END) AS unknown_adapter_total "
                "FROM pages WHERE tech = ?",
                (tech,),
            )
            scraped_total = int((row["scraped_total"] if row else 0) or 0)
            converted_total = int((row["converted_total"] if row else 0) or 0)
            generic_total = int((row["generic_total"] if row else 0) or 0)
            unknown_adapter_total = int((row["unknown_adapter_total"] if row else 0) or 0)
            per_adapter = store.fetchall(
                "SELECT COALESCE(adapter, '_unknown_') AS adapter, COUNT(*) AS c "
                "FROM pages WHERE tech = ? AND status = 'scraped' "
                "AND markdown_path IS NOT NULL GROUP BY adapter ORDER BY c DESC",
                (tech,),
            )
        rate = (converted_total / scraped_total) if scraped_total > 0 else 0.0
        return _json(
            200,
            {
                "tech": tech,
                "scraped_total": scraped_total,
                "converted_total": converted_total,
                "conversion_rate": rate,
                "generic_extractor_estimate": generic_total,
                "unknown_adapter_total": unknown_adapter_total,
                "by_adapter": [
                    {"adapter": r["adapter"], "converted": int(r["c"])} for r in per_adapter
                ],
            },
        )

    # ----------------------------------------------------------- links

    @v1.get(
        "/audit/links/:run_id",
        openapi_tags=["audit"],
        openapi_name="audit_run_links",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _links(run_id: str) -> Response:
        with open_store(settings) as store:
            rows = store.fetchall(
                "SELECT id, page_id, tech, version, total_links, internal_total, "
                "       external_total, broken_count, anchor_count, broken, anchors, created_at "
                "FROM link_results WHERE run_id = ? ORDER BY created_at",
                (run_id,),
            )
        items = []
        for r in rows:
            items.append(
                {
                    "id": r["id"],
                    "page_id": r["page_id"],
                    "tech": r["tech"],
                    "version": r["version"],
                    "total_links": int(r["total_links"] or 0),
                    "internal_total": int(r["internal_total"] or 0),
                    "external_total": int(r["external_total"] or 0),
                    "broken_count": int(r["broken_count"] or 0),
                    "anchor_count": int(r["anchor_count"] or 0),
                    "broken": json.loads(r["broken"] or "[]"),
                    "anchors": json.loads(r["anchors"] or "[]"),
                    "created_at": r["created_at"],
                }
            )
        return _json(200, {"run_id": run_id, "items": items})

    # ----------------------------------------------------------- scan

    @v1.post("/audit/scan", openapi_tags=["audit"], openapi_name="audit_scan", status_code=202)  # type: ignore[untyped-decorator]
    def _scan(body: AuditScanRequest) -> Response:
        from docscraper.core.models import Job, JobKind, new_id, utcnow

        # We do not require a Run row: external-link auditing is
        # orthogonal to a fetch/convert run. Instead we enqueue a
        # job keyed by ``audit_id`` (the run_id we return to the
        # client) so the operator can poll for results without a
        # pre-existing run.
        audit_id = new_id()
        job = Job(
            id=new_id(),
            kind=JobKind.AUDIT_LINKS,
            run_id=audit_id,
            payload={
                "tech": body.tech,
                "version": body.version,
                "sample_size": int(body.sample_size),
                "method": body.method,
                "force": bool(body.force),
            },
            created_at=utcnow(),
        )
        with open_store(settings) as store:
            store.jobs.enqueue(job)
        return _json(
            202,
            {
                "audit_id": audit_id,
                "job_id": job.id,
                "tech": body.tech,
                "version": body.version,
                "sample_size": body.sample_size,
                "method": body.method,
            },
        )

    # --------------------------------------------------- links-external

    @v1.get(
        "/audit/links-external/:run_id",
        openapi_tags=["audit"],
        openapi_name="audit_links_external",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _links_external(
        run_id: str,
        only_failed: int = 0,
        limit: int = 50,
        after: str = "",
    ) -> Response:
        try:
            cap = max(1, min(int(settings.api_pages_max_limit), int(limit)))
        except (TypeError, ValueError):
            return _bad_request(f"invalid limit: {limit!r}")
        with open_store(settings) as store:
            rows = store.link_checks.list_for_run(
                run_id,
                only_failed=bool(int(only_failed)),
                limit=cap,
                after=after or None,
            )
            total = store.link_checks.count_for_run(run_id)
            failed = store.link_checks.count_for_run(run_id, only_failed=True)
        return _json(
            200,
            {
                "run_id": run_id,
                "items": [r.model_dump(mode="json") for r in rows],
                "total": total,
                "failed": failed,
                "next_cursor": rows[-1].id if len(rows) == cap else None,
            },
        )

    # --------------------------------------------- links-external stream

    def _authorize_audit_stream_token(
        settings: Settings, request: Any, run_id: str
    ) -> tuple[bool, str | None]:
        """Validate ``?token=st_...`` for the audit links-external SSE.

        Fase 48 — the token must carry scope ``audit:<run_id>``.
        """
        try:
            qp = request.query_params
        except Exception:
            qp = None
        if qp is None:
            return True, None
        token_raw = qp.get("token", None)
        if not token_raw:
            return True, None
        if settings.api_token and token_raw == settings.api_token:
            return False, "stream token required in query parameter"
        if not token_raw.startswith(STREAM_TOKEN_PREFIX):
            return False, "stream token has the wrong format"
        signer = get_stream_signer(settings)
        claims = signer.verify(token_raw)
        if claims is None:
            return False, "stream token is invalid or expired"
        expected = f"audit:{run_id}"
        if claims.scope != expected:
            return False, f"stream token scope {claims.scope!r} not valid for this endpoint"
        return True, None

    @v1.get(
        "/audit/links-external/:run_id/stream",
        openapi_tags=["audit"],
        openapi_name="audit_links_external_sse",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    async def _links_external_stream(request: Any) -> Any:
        # We don't have a dedicated helper for link_checks SSE; we
        # inline a minimal version here to keep Fase 42's surface
        # area small. The generator polls every 2s for new rows
        # and emits them with ``event: link_check`` + ``id`` =
        # the row's id (clients can use it as Last-Event-ID).
        import asyncio

        from robyn.responses import SSEMessage, SSEResponse

        run_id: str = request.path_params.get("run_id", "")
        ok, reason = _authorize_audit_stream_token(settings, request, run_id)
        if not ok:
            return Response(
                status_code=401,
                body=json.dumps(
                    {"error": "unauthorized", "detail": reason or "stream token rejected"}
                ),
                headers={"content-type": "application/json", "www-authenticate": "Bearer"},
            )
        last_event_id: str = request.headers.get("last-event-id") or ""
        after = last_event_id or None

        async def _gen() -> Any:
            last_seen_id: str | None = after
            while True:
                rows: list[Any] = []
                with open_store(settings) as store:
                    rows = store.link_checks.list_for_run(run_id, limit=100, after=last_seen_id)
                if not rows:
                    yield SSEMessage(event="keepalive", data="")
                else:
                    for r in rows:
                        payload = json.dumps(r.model_dump(mode="json"), default=str)
                        yield SSEMessage(event="link_check", data=payload, id=r.id)
                    last_seen_id = rows[-1].id
                await asyncio.sleep(2.0)

        return SSEResponse(_gen())

    include_v1()


__all__ = ["install"]
