"""Endpoints for the Notion export resource (Fase 34).

Routes
------
* ``POST /v1/export/notion`` — enqueue a Notion export; 202 with the
  new ``run_id`` and ``job_id``. Idempotent via the
  ``idempotency_key`` body field.
* ``GET /v1/export/notion/{run_id}/status`` — JSON summary derived
  from the ``exports`` table.
* ``GET /v1/export/notion/{run_id}/events`` — SSE stream of per-page
  export events (delegates to ``routes/events.py``).
* ``POST /v1/export/notion/{run_id}/cancel`` — mark the run as
  ``CANCELLED``; workers stop on the next claim cycle.

Phase 34 enqueues a single ``EXPORT_NOTION`` job per run (Fase 35
will fan out to one job per page). The handler in
:mod:`docscraper.worker.handlers` iterates the pages internally.

This module does NOT use ``from __future__ import annotations``
because Robyn's path-parameter resolver needs real class objects in
handler signatures (see Fase 21).
"""

import json
import logging
from typing import Any

from robyn import Request, Response, Robyn
from robyn.responses import SSEResponse

from docscraper.api.deps import open_store
from docscraper.api.errors import problem_response
from docscraper.api.router_helper import make_router
from docscraper.api.routes.events import stream_events
from docscraper.api.schemas.export import (
    ExportNotionRequest,
    ExportNotionResponse,
    ExportStatusResponse,
)
from docscraper.core.config import Settings
from docscraper.core.errors import ConflictError
from docscraper.core.models import (
    ExportStatus,
    Job,
    JobKind,
    JobStatus,
    Run,
    RunStage,
    RunStatus,
    new_id,
    utcnow,
)
from docscraper.store.connection import Store

logger = logging.getLogger("docscraper.api.export")


def _json_response(status: int, payload: Any) -> Response:
    return Response(
        status_code=status,
        body=json.dumps(payload, default=str),
        headers={"content-type": "application/json"},
    )


def _enqueue_export_jobs(store: Store, run: Run) -> Job:
    """Enqueue a single ``EXPORT_NOTION`` job that fans out per page."""
    now = utcnow()
    job = Job(
        id=new_id(),
        run_id=run.id,
        kind=JobKind.EXPORT_NOTION,
        payload={
            "run_id": run.id,
            "tech": run.tech,
            "version": run.version,
            "scope": "run",
        },
        status=JobStatus.QUEUED,
        max_attempts=3,
        created_at=now,
    )
    store.jobs.enqueue(job)
    return job


def _summary_for_run(store: Store, run: Run) -> dict[str, int]:
    exports = store.exports.list_for_run(run.id)
    counts: dict[str, int] = {"created": 0, "updated": 0, "skipped": 0, "failed": 0}
    for export in exports:
        if export.status == ExportStatus.SUCCEEDED:
            counts["created"] += 1
        elif export.status == ExportStatus.SKIPPED:
            counts["skipped"] += 1
        elif export.status == ExportStatus.FAILED:
            counts["failed"] += 1
    return counts


def install(app: Robyn, settings: Settings) -> None:
    """Register the Notion export routes on ``app``."""

    v1, include_v1 = make_router(app, prefix="/v1")

    @v1.post(
        "/export/notion",
        openapi_tags=["export"],
        openapi_name="create_notion_export",
        status_code=202,
    )  # type: ignore[untyped-decorator]
    def _create_export(request: Request, body: ExportNotionRequest) -> Response:
        if not settings.notion_token or not settings.notion_token.strip():
            return problem_response(
                422,
                "missing_configuration",
                "Notion export requires DOCSCRAPER_NOTION_TOKEN to be configured",
                instance="/v1/export/notion",
                settings=settings,
            )
        idem = body.idempotency_key
        version = body.version or "latest"
        with open_store(settings) as store:
            if idem:
                existing = store.runs.find_by_idempotency_key(idem)
                if existing is not None:
                    return _json_response(
                        200,
                        ExportNotionResponse(
                            run_id=existing.id,
                            job_id="",
                            status=existing.status.value,
                        ).model_dump(mode="json"),
                    )
            now = utcnow()
            run = Run(
                id=new_id(),
                tech=body.tech,
                version=version,
                stages=[RunStage.EXPORT],
                force=body.force,
                limit=body.limit,
                idempotency_key=idem,
                status=RunStatus.QUEUED,
                created_at=now,
                updated_at=now,
            )
            try:
                store.runs.create(run)
            except ConflictError as exc:
                return _json_response(409, {"error": "conflict", "detail": str(exc)})
            job = _enqueue_export_jobs(store, run)
            store.append_event(
                run_id=run.id,
                job_id=job.id,
                level="info",
                type="run_created",
                message=(
                    f"notion export run {run.id} created for tech={body.tech} version={version}"
                ),
                tech=body.tech,
                version=version,
            )
            return _json_response(
                202,
                ExportNotionResponse(
                    run_id=run.id,
                    job_id=job.id,
                    status=run.status.value,
                ).model_dump(mode="json"),
            )

    @v1.get(
        "/export/notion/:run_id/status",
        openapi_tags=["export"],
        openapi_name="notion_export_status",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _export_status(run_id: str) -> Response:
        with open_store(settings) as store:
            run = store.runs.find_by_id(run_id)
            if run is None:
                return _json_response(404, {"error": "not_found", "detail": f"run {run_id}"})
            counts = _summary_for_run(store, run)
        return _json_response(
            200,
            ExportStatusResponse(run_id=run.id, status=run.status.value, **counts).model_dump(
                mode="json"
            ),
        )

    @v1.post(
        "/export/notion/:run_id/cancel",
        openapi_tags=["export"],
        openapi_name="cancel_notion_export",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _cancel_export(run_id: str) -> Response:
        with open_store(settings) as store:
            run = store.runs.find_by_id(run_id)
            if run is None:
                return _json_response(404, {"error": "not_found", "detail": f"run {run_id}"})
            if run.status in (
                RunStatus.SUCCEEDED,
                RunStatus.FAILED,
                RunStatus.CANCELLED,
            ):
                return _json_response(
                    409,
                    {
                        "error": "already_finished",
                        "detail": f"run is {run.status.value}",
                        "status": run.status.value,
                    },
                )
            updated = store.runs.cancel(run_id)
        return _json_response(
            200,
            {"run_id": updated.id, "status": updated.status.value},
        )

    @v1.get(
        "/export/notion/:run_id/events",
        openapi_tags=["export"],
        openapi_name="notion_export_events_sse",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    async def _export_events(request: Request, run_id: str) -> Any:
        # Fase 48 — accept ``?token=st_…`` only with scope
        # ``export:<run_id>``. Bearer is enforced upstream.
        from docscraper.api.auth_stream import (
            STREAM_TOKEN_PREFIX,
            get_stream_signer,
        )

        try:
            qp = request.query_params
        except Exception:
            qp = None
        if qp is not None:
            token_raw = qp.get("token", None)
            if token_raw:
                if settings.api_token and token_raw == settings.api_token:
                    return _json_response(
                        401,
                        {
                            "error": "unauthorized",
                            "detail": "stream token required in query parameter",
                        },
                    )
                if not token_raw.startswith(STREAM_TOKEN_PREFIX):
                    return _json_response(
                        401,
                        {"error": "unauthorized", "detail": "stream token has the wrong format"},
                    )
                signer = get_stream_signer(settings)
                claims = signer.verify(token_raw)
                if claims is None:
                    return _json_response(
                        401,
                        {
                            "error": "unauthorized",
                            "detail": "stream token is invalid or expired",
                        },
                    )
                expected = f"export:{run_id}"
                if claims.scope != expected:
                    return _json_response(
                        401,
                        {
                            "error": "unauthorized",
                            "detail": (
                                f"stream token scope {claims.scope!r} not valid for this endpoint"
                            ),
                        },
                    )
        last_id = request.headers.get("last-event-id") or None
        if last_id is not None:
            last_id = last_id.strip() or None
        return SSEResponse(stream_events(settings, run_id, last_id))

    include_v1()


__all__ = ["install"]
