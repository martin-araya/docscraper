"""API schemas (Phase 21+)."""

from docscraper.api.schemas.adhoc import (
    AdhocRunResponse,
    CreateAdhocLinksRequest,
)
from docscraper.api.schemas.common import ErrorEnvelope, Page
from docscraper.api.schemas.crawl import (
    CrawlPlanRequest,
    CrawlPlanResponse,
    CreateCrawlRunRequest,
    CreateCrawlRunResponse,
    PlannedPageItem,
)
from docscraper.api.schemas.events import EventMessage
from docscraper.api.schemas.runs import (
    CreateRunRequest,
    RunDiagnosticsResponse,
    RunListResponse,
    RunProgressResponse,
    RunResponse,
    RunSummaryResponse,
    StructuredLogResponse,
)
from docscraper.api.schemas.sites import (
    SiteConfigResponse,
    SitesListResponse,
    SiteSummary,
)

__all__ = [
    "AdhocRunResponse",
    "CrawlPlanRequest",
    "CrawlPlanResponse",
    "CreateAdhocLinksRequest",
    "CreateCrawlRunRequest",
    "CreateCrawlRunResponse",
    "CreateRunRequest",
    "ErrorEnvelope",
    "EventMessage",
    "Page",
    "PlannedPageItem",
    "RunDiagnosticsResponse",
    "RunListResponse",
    "RunProgressResponse",
    "RunResponse",
    "RunSummaryResponse",
    "SiteConfigResponse",
    "SiteSummary",
    "SitesListResponse",
    "StructuredLogResponse",
]
