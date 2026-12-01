"""Endpoints for the ``runs`` resource (Phase 22).

Routes
------
* ``POST /v1/runs`` — enqueue a new run; 202 with the new ``Run`` body.
  Optional ``Idempotency-Key`` header: if the key is already known,
  return the existing run (200) instead of creating a duplicate.
* ``GET /v1/runs`` — list runs, cursor-based pagination via
  ``?after=<run_id>`` and ``?limit=N``.
* ``GET /v1/runs/{run_id}`` — fetch one run, 404 if missing.
* ``POST /v1/runs/{run_id}/cancel`` — mark ``CANCELLED``; 409 if
  the run is already in a terminal state.
* ``GET /v1/sites`` — list techs from ``configs/sites/*.yaml``.
* ``GET /v1/sites/{tech}`` — load the ``SiteConfig`` for ``tech``.

Phase 22 enqueues one job per stage (the worker's stub handlers
complete them). Phase 35 wires the orchestrator so that, e.g.,
``discover`` triggers the URL cascade and ``fetch`` enqueues a job
per page; for now we just enqueue placeholder jobs so the API
contract is exercised end-to-end.

Note: this module does NOT use ``from __future__ import annotations``
because Robyn's pydantic detection (``inspect.isclass(ann)``) requires
annotations to be real class objects, not strings.
"""

import json
import logging
from pathlib import Path
from typing import Any

import yaml
from robyn import Headers, Request, Response, Robyn
from robyn.responses import StreamingResponse

from docscraper.api.deps import open_store
from docscraper.api.router_helper import make_router
from docscraper.api.schemas.runs import (
    CreateRunRequest,
    RunDiagnosticsResponse,
    RunListResponse,
    RunResponse,
)
from docscraper.api.schemas.sites import (
    SiteConfigResponse,
    SitesListResponse,
    SiteSummary,
)
from docscraper.core.config import Settings
from docscraper.core.models import (
    Run,
    RunStage,
    RunStatus,
    new_id,
    utcnow,
)
from docscraper.core.progress import calculate_run_progress
from docscraper.core.run_logger import (
    build_run_diagnostics,
    find_run_logger,
    read_structured_log,
    stream_run_log,
)
from docscraper.pipeline import enqueue_run

logger = logging.getLogger("docscraper.api.runs")


def _json_response(status: int, payload: Any) -> Response:
    body = json.dumps(payload, default=str)
    return Response(
        status_code=status,
        body=body,
        headers={"content-type": "application/json"},
    )


def install(app: Robyn, settings: Settings) -> None:
    """Register the runs / sites routes on ``app``."""

    v1, include_v1 = make_router(app, prefix="/v1")

    # ---- POST /v1/runs --------------------------------------------------

    @v1.post("/runs", openapi_tags=["runs"], openapi_name="create_run", status_code=202)  # type: ignore[untyped-decorator]
    def _create_run(request: Request, body: CreateRunRequest) -> Response:
        idem = request.headers.get("idempotency-key") or None
        with open_store(settings) as store:
            if idem:
                existing = store.runs.find_by_idempotency_key(idem)
                if existing is not None:
                    return _json_response(
                        200,
                        RunResponse(run=existing).model_dump(mode="json"),
                    )
            now = utcnow()
            run = Run(
                id=new_id(),
                tech=body.tech,
                version=body.version or "latest",
                stages=list(body.stages) if body.stages else list(RunStage),
                force=body.force,
                limit=body.limit,
                idempotency_key=idem,
                status=RunStatus.QUEUED,
                created_at=now,
                updated_at=now,
            )
            store.runs.create(run)
            try:
                enqueue_run(store, run)
            except Exception as exc:
                logger.warning("failed to enqueue jobs for run %s: %s", run.id, exc)
            return _json_response(202, RunResponse(run=run).model_dump(mode="json"))

    # ---- GET /v1/runs ---------------------------------------------------

    @v1.get("/runs", openapi_tags=["runs"], openapi_name="list_runs", status_code=200)  # type: ignore[untyped-decorator]
    def _list_runs(limit: int = 50, after: str = "") -> Response:
        limit = max(1, min(500, limit))
        with open_store(settings) as store:
            runs = store.runs.list(limit=limit, after=after or None)
        next_cursor = runs[-1].id if len(runs) == limit else None
        return _json_response(
            200,
            RunListResponse(items=runs, next_cursor=next_cursor).model_dump(mode="json"),
        )

    # ---- GET /v1/runs/{run_id}/log/stream ------------------------------

    @v1.get(
        "/runs/:run_id/log/stream",
        openapi_tags=["runs"],
        openapi_name="stream_run_log",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    async def _stream_log(run_id: str) -> Any:
        with open_store(settings) as store:
            run = store.runs.find_by_id(run_id)
        if run is None:
            return _json_response(404, {"error": "not_found", "detail": f"run {run_id} not found"})

        rlog = find_run_logger(run_id)
        if rlog is not None:
            log_path = rlog.log_path
        else:
            cand = settings.output_dir / "runs" / run_id / "log.txt"
            log_path = cand if cand.exists() else Path("out/runs") / run_id / "log.txt"

        store_ctx = open_store(settings)
        store_inst = store_ctx.__enter__()

        async def _gen() -> Any:
            try:
                async for chunk in stream_run_log(run_id, log_path=log_path, store=store_inst):
                    yield chunk
            finally:
                store_ctx.__exit__(None, None, None)

        return StreamingResponse(
            _gen(),
            headers=Headers(
                {
                    "content-type": "text/plain; charset=utf-8",
                    "cache-control": "no-store",
                }
            ),
            media_type="text/plain; charset=utf-8",
        )

    # ---- GET /v1/runs/{run_id}/log --------------------------------------

    @v1.get(
        "/runs/:run_id/log",
        openapi_tags=["runs"],
        openapi_name="get_run_log",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _get_log(run_id: str) -> Response:
        with open_store(settings) as store:
            run = store.runs.find_by_id(run_id)
        if run is None:
            return _json_response(404, {"error": "not_found", "detail": f"run {run_id} not found"})

        rlog = find_run_logger(run_id)
        if rlog is not None:
            log_path = rlog.log_path
        else:
            cand = settings.output_dir / "runs" / run_id / "log.txt"
            log_path = cand if cand.exists() else Path("out/runs") / run_id / "log.txt"
        if not log_path.exists():
            return _json_response(
                404,
                {"error": "not_found", "detail": f"log for run {run_id} not found on disk"},
            )
        content = log_path.read_text(encoding="utf-8")
        return Response(
            status_code=200,
            description=content,
            headers=Headers({"content-type": "text/plain; charset=utf-8"}),
        )

    # ---- GET /v1/runs/{run_id}/diagnostics ------------------------------

    @v1.get(
        "/runs/:run_id/diagnostics",
        openapi_tags=["runs"],
        openapi_name="get_run_diagnostics",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _get_diagnostics(run_id: str) -> Response:
        with open_store(settings) as store:
            run = store.runs.find_by_id(run_id)
            if run is None:
                return _json_response(
                    404, {"error": "not_found", "detail": f"run {run_id} not found"}
                )
            diag = build_run_diagnostics(store, run_id)
        return _json_response(
            200, RunDiagnosticsResponse.model_validate(diag.to_dict()).model_dump(mode="json")
        )

    # ---- GET /v1/runs/{run_id}/progress ---------------------------------

    @v1.get(
        "/runs/:run_id/progress",
        openapi_tags=["runs"],
        openapi_name="get_run_progress",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _get_progress(run_id: str) -> Response:
        with open_store(settings) as store:
            run = store.runs.find_by_id(run_id)
            if run is None:
                return _json_response(
                    404, {"error": "not_found", "detail": f"run {run_id} not found"}
                )
            prog = calculate_run_progress(store, run_id)
        return _json_response(200, prog.model_dump(mode="json"))

    # ---- GET /v1/runs/{run_id}/log/structured ---------------------------

    @v1.get(
        "/runs/:run_id/log/structured",
        openapi_tags=["runs"],
        openapi_name="get_structured_run_log",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _get_structured_log(
        run_id: str,
        stage: str = "",
        level: str = "",
        q: str = "",
        limit: int = 50,
        after: str = "",
    ) -> Response:
        with open_store(settings) as store:
            run = store.runs.find_by_id(run_id)
        if run is None:
            return _json_response(404, {"error": "not_found", "detail": f"run {run_id} not found"})

        rlog = find_run_logger(run_id)
        if rlog is not None:
            log_path = rlog.log_ndjson_path
        else:
            cand = settings.output_dir / "runs" / run_id / "log.ndjson"
            if cand.exists():
                log_path = cand
            else:
                cand_tech = settings.output_dir / run.tech / "crawl.ndjson"
                log_path = (
                    cand_tech if cand_tech.exists() else Path("out/runs") / run_id / "log.ndjson"
                )

        after_int = int(after) if after.isdigit() else None
        limit_int = max(1, min(500, int(limit))) if str(limit).isdigit() else 50
        entries, next_cursor = read_structured_log(
            log_path,
            stage=stage or None,
            level=level or None,
            query=q or None,
            limit=limit_int,
            after=after_int,
        )
        resp = {
            "run_id": run_id,
            "items": entries,
            "next_cursor": next_cursor,
            "total_returned": len(entries),
        }
        return _json_response(200, resp)

    # ---- GET /v1/runs/{run_id}/summary ----------------------------------

    @v1.get(
        "/runs/:run_id/summary",
        openapi_tags=["runs"],
        openapi_name="get_run_summary",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _get_summary(run_id: str) -> Response:
        with open_store(settings) as store:
            run = store.runs.find_by_id(run_id)
            if run is None:
                return _json_response(
                    404, {"error": "not_found", "detail": f"run {run_id} not found"}
                )
            diag = build_run_diagnostics(store, run_id)
            pages = list(store.pages.list_for_run(run_id))

        total_pages = len(pages)
        successful = diag.succeeded
        failed = diag.failed
        skipped = diag.skipped
        duration = diag.duration_seconds
        speed = round(successful / duration, 2) if duration > 0.1 else 0.0

        sections_count: dict[str, int] = {}
        for p in pages:
            raw_url = str(p.source_url) if p.source_url else ""
            u_path = raw_url.split("://", 1)[-1].split("/", 1)[-1].split("?")[0].strip("/")
            sec = u_path.split("/")[0] if u_path else "(root)"
            sections_count[sec] = sections_count.get(sec, 0) + 1

        cand_log = settings.output_dir / "runs" / run_id / "log.txt"
        cand_plan = settings.output_dir / run.tech / "plan.md"

        resp = {
            "run_id": run_id,
            "tech": run.tech,
            "status": run.status.value,
            "total_planned": total_pages or diag.total_links,
            "successful_count": successful,
            "failed_count": failed,
            "skipped_count": skipped,
            "duration_seconds": duration,
            "speed_pages_per_sec": speed,
            "sections": sections_count,
            "failures": [f.to_dict() for f in diag.failures],
            "log_file": str(cand_log) if cand_log.exists() else None,
            "plan_file": str(cand_plan) if cand_plan.exists() else None,
        }
        return _json_response(200, resp)

    # ---- GET /v1/runs/{run_id}/plan -------------------------------------

    @v1.get(
        "/runs/:run_id/plan",
        openapi_tags=["runs"],
        openapi_name="get_run_plan",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _get_plan(run_id: str) -> Response:
        with open_store(settings) as store:
            run = store.runs.find_by_id(run_id)
            if run is None:
                return _json_response(
                    404, {"error": "not_found", "detail": f"run {run_id} not found"}
                )
            pages = list(store.pages.list_for_run(run_id))

        if not pages:
            return _json_response(
                404, {"error": "not_found", "detail": f"no pages found for run {run_id}"}
            )

        urls = [str(p.source_url) for p in pages]
        seed_url = urls[0]
        from docscraper.crawl.plan import build_crawl_plan

        plan = build_crawl_plan(seed_url, urls)

        resp = {
            "seed_url": plan.seed_url,
            "root_folder": plan.root_folder_name,
            "discovery_strategy": plan.discovery_strategy,
            "concurrency": plan.concurrency,
            "total_urls": plan.total_urls,
            "sections": plan.sections_count,
            "tree_text": plan.tree_text,
            "pages": [
                {
                    "url": p.url,
                    "target_file": p.target_file,
                    "section": p.section,
                    "has_descendants": p.has_descendants,
                }
                for p in plan.pages
            ],
        }
        return _json_response(200, resp)

    # ---- GET /v1/runs/{run_id} ------------------------------------------

    @v1.get("/runs/:run_id", openapi_tags=["runs"], openapi_name="get_run", status_code=200)  # type: ignore[untyped-decorator]
    def _get_run(run_id: str) -> Response:
        with open_store(settings) as store:
            run = store.runs.find_by_id(run_id)
        if run is None:
            return _json_response(404, {"error": "not_found", "detail": f"run {run_id} not found"})
        return _json_response(200, RunResponse(run=run).model_dump(mode="json"))

    # ---- POST /v1/runs/{run_id}/cancel --------------------------------

    @v1.post(
        "/runs/:run_id/cancel", openapi_tags=["runs"], openapi_name="cancel_run", status_code=200
    )  # type: ignore[untyped-decorator]
    def _cancel_run(run_id: str) -> Response:
        with open_store(settings) as store:
            run = store.runs.find_by_id(run_id)
            if run is None:
                return _json_response(
                    404, {"error": "not_found", "detail": f"run {run_id} not found"}
                )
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
        return _json_response(200, RunResponse(run=updated).model_dump(mode="json"))

    # ---- GET /v1/sites --------------------------------------------------

    @v1.get("/sites", openapi_tags=["sites"], openapi_name="list_sites", status_code=200)  # type: ignore[untyped-decorator]
    def _list_sites() -> Response:
        config_dir = settings.config_dir
        if not config_dir.exists():
            return _json_response(
                200,
                SitesListResponse(items=[]).model_dump(mode="json"),
            )
        sites_dir = config_dir / "sites" if (config_dir / "sites").is_dir() else config_dir
        techs = sorted(p.stem for p in sites_dir.glob("*.yaml"))
        return _json_response(
            200,
            SitesListResponse(items=[SiteSummary(tech=t) for t in techs]).model_dump(mode="json"),
        )

    # ---- GET /v1/sites/{tech} ------------------------------------------

    @v1.get("/sites/:tech", openapi_tags=["sites"], openapi_name="get_site", status_code=200)  # type: ignore[untyped-decorator]
    def _get_site(tech: str) -> Response:
        path = settings.config_dir / "sites" / f"{tech}.yaml"
        if not path.exists():
            path = settings.config_dir / f"{tech}.yaml"
        if not path.exists():
            return _json_response(404, {"error": "not_found", "detail": f"site {tech} not found"})
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
            from docscraper.core.models import SiteConfig

            site = SiteConfig(**data)
            site.tech = tech
        except Exception as exc:
            return _json_response(
                500,
                {
                    "error": "config_error",
                    "detail": f"failed to load site {tech}: {exc}",
                },
            )
        return _json_response(200, SiteConfigResponse(site=site).model_dump(mode="json"))

    include_v1()


__all__ = ["install"]
