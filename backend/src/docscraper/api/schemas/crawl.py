"""Schemas for crawl planning and full crawl execution endpoints."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class CrawlPlanRequest(BaseModel):
    """Request body for POST /v1/crawl/plan."""

    model_config = ConfigDict(extra="forbid")

    seed_url: str = Field(
        min_length=5, description="Documentation seed URL (e.g. 'https://nextjs.org/docs')"
    )
    concurrency: int = Field(default=2, ge=1, le=16, description="Worker concurrency")
    tech: str | None = Field(default=None, description="Optional technology slug")
    limit: int | None = Field(default=None, ge=1, description="Optional page count limit")


class PlannedPageItem(BaseModel):
    """A single mapped page in the crawl plan."""

    model_config = ConfigDict(extra="ignore")

    url: str
    target_file: str
    section: str
    has_descendants: bool = False


class CrawlPlanResponse(BaseModel):
    """Response body for POST /v1/crawl/plan and GET /v1/runs/:id/plan."""

    model_config = ConfigDict(extra="ignore")

    seed_url: str
    root_folder: str
    discovery_strategy: str
    concurrency: int
    total_urls: int
    sections: dict[str, int] = Field(default_factory=dict)
    tree_text: str = ""
    pages: list[PlannedPageItem] = Field(default_factory=list)


class CreateCrawlRunRequest(BaseModel):
    """Request body for POST /v1/runs/crawl."""

    model_config = ConfigDict(extra="forbid")

    seed_url: str = Field(min_length=5, description="Documentation seed URL to crawl")
    tech: str | None = Field(default=None, description="Optional tech override")
    concurrency: int = Field(default=2, ge=1, le=16, description="Concurrency for worker execution")
    limit: int | None = Field(default=None, ge=1, description="Max links to scrape")
    mermaid_tables: bool = Field(
        default=True, description="Convert HTML tables to Mermaid diagrams"
    )
    render_js: bool = Field(default=False, description="Force Playwright JavaScript rendering")


class CreateCrawlRunResponse(BaseModel):
    """Response body for POST /v1/runs/crawl."""

    model_config = ConfigDict(extra="ignore")

    run_id: str
    tech: str
    root_folder: str
    total_links: int
    enqueued_jobs: int
    status: str = "accepted"
    log_file: str | None = None


__all__ = [
    "CrawlPlanRequest",
    "PlannedPageItem",
    "CrawlPlanResponse",
    "CreateCrawlRunRequest",
    "CreateCrawlRunResponse",
]
