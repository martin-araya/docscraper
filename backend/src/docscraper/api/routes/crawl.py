"""Crawl planning and full crawl execution routes.

Routes
------
* ``POST /v1/crawl/plan`` — Preview deterministic crawl plan (sections, hierarchy, URL count) without running.
* ``POST /v1/runs/crawl`` — Enqueue a full concurrent crawl run from a documentation seed URL.

Note: this module does NOT use ``from __future__ import annotations``
because Robyn's pydantic detection (``inspect.isclass(ann)``) requires
annotations to be real class objects, not strings.
"""

import json
import logging
from typing import Any

from robyn import Request, Response, Robyn

from docscraper.api.deps import open_store
from docscraper.api.errors import problem_response
from docscraper.api.router_helper import make_router
from docscraper.api.schemas.crawl import (
    CrawlPlanRequest,
    CrawlPlanResponse,
    CreateCrawlRunRequest,
    CreateCrawlRunResponse,
    PlannedPageItem,
)
from docscraper.core.config import Settings
from docscraper.crawl.plan import build_crawl_plan, persist_crawl_plan
from docscraper.discover.associated import discover_all_associated
from docscraper.pipeline import enqueue_adhoc_run

logger = logging.getLogger("docscraper.api.crawl")


def _json_response(status: int, payload: Any) -> Response:
    body = json.dumps(payload, default=str)
    return Response(
        status_code=status,
        body=body,
        headers={"content-type": "application/json"},
    )


def install(app: Robyn, settings: Settings) -> None:
    """Register crawl routes on ``app``."""
    v1, include_v1 = make_router(app, prefix="/v1")

    # ---- POST /v1/crawl/plan --------------------------------------------

    @v1.post(
        "/crawl/plan",
        openapi_tags=["crawl"],
        openapi_name="preview_crawl_plan",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    async def _preview_plan(request: Request, body: CrawlPlanRequest) -> Response:
        seed_url = body.seed_url.strip()
        if not (seed_url.startswith("http://") or seed_url.startswith("https://")):
            seed_url = "https://" + seed_url

        try:
            results = await discover_all_associated([seed_url])
            raw_urls = results.get("all_urls")
            all_discovered: list[str] = list(raw_urls) if isinstance(raw_urls, list) else [seed_url]
            if not all_discovered:
                all_discovered = [seed_url]

            plan = build_crawl_plan(
                seed_url=seed_url,
                discovered_urls=all_discovered,
                concurrency=body.concurrency,
            )

            pages_to_return = plan.pages[: body.limit] if body.limit else plan.pages

            resp = CrawlPlanResponse(
                seed_url=plan.seed_url,
                root_folder=plan.root_folder_name,
                discovery_strategy=plan.discovery_strategy,
                concurrency=plan.concurrency,
                total_urls=len(pages_to_return),
                sections=plan.sections_count,
                tree_text=plan.tree_text,
                pages=[
                    PlannedPageItem(
                        url=p.url,
                        target_file=p.target_file,
                        section=p.section,
                        has_descendants=p.has_descendants,
                    )
                    for p in pages_to_return
                ],
            )
            return _json_response(200, resp.model_dump(mode="json"))

        except Exception as exc:
            logger.exception("Failed to compute crawl plan: %s", exc)
            return problem_response(
                500,
                "crawl_plan_error",
                f"Failed to compute crawl plan for {seed_url}: {exc}",
                instance="/v1/crawl/plan",
                settings=settings,
            )

    # ---- POST /v1/runs/crawl -------------------------------------------

    @v1.post(
        "/runs/crawl",
        openapi_tags=["runs"],
        openapi_name="create_crawl_run",
        status_code=202,
    )  # type: ignore[untyped-decorator]
    async def _create_crawl_run(request: Request, body: CreateCrawlRunRequest) -> Response:
        seed_url = body.seed_url.strip()
        if not (seed_url.startswith("http://") or seed_url.startswith("https://")):
            seed_url = "https://" + seed_url

        try:
            results = await discover_all_associated([seed_url])
            raw_urls = results.get("all_urls")
            all_discovered: list[str] = list(raw_urls) if isinstance(raw_urls, list) else [seed_url]
            if not all_discovered:
                all_discovered = [seed_url]

            plan = build_crawl_plan(
                seed_url=seed_url,
                discovered_urls=all_discovered,
                concurrency=body.concurrency,
            )

            base_out = settings.output_dir
            persist_crawl_plan(plan, base_out)

            pages_to_crawl = plan.pages[: body.limit] if body.limit else plan.pages
            urls_to_enqueue = [p.url for p in pages_to_crawl]
            tech_slug = body.tech or plan.root_folder_name

            with open_store(settings) as store:
                run, pages, jobs = enqueue_adhoc_run(
                    store,
                    urls_to_enqueue,
                    tech=tech_slug,
                    name=seed_url,
                    render_js=body.render_js,
                    limit=body.limit,
                    source_type="crawl_plan",
                )

            log_file = settings.output_dir / "runs" / run.id / "log.txt"

            resp = CreateCrawlRunResponse(
                run_id=run.id,
                tech=run.tech,
                root_folder=plan.root_folder_name,
                total_links=len(pages),
                enqueued_jobs=len(jobs),
                status="accepted",
                log_file=str(log_file),
            )
            return _json_response(202, resp.model_dump(mode="json"))

        except Exception as exc:
            logger.exception("Failed to enqueue crawl run: %s", exc)
            return problem_response(
                500,
                "crawl_run_error",
                f"Failed to enqueue crawl run for {seed_url}: {exc}",
                instance="/v1/runs/crawl",
                settings=settings,
            )

    include_v1()


__all__ = ["install"]
