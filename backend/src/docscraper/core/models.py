"""Pydantic v2 domain models for docscraper.

This module is part of the ``core`` package and must not import Robyn,
httpx, selectolax, playwright or any other heavy runtime dependency.

These models describe the in-memory shape of the entities. The SQLite
schema in Fase 3 will mirror these fields 1-to-1.
"""

from __future__ import annotations

import uuid
from datetime import UTC, datetime
from enum import Enum
from typing import Any

from pydantic import AnyHttpUrl, BaseModel, ConfigDict, Field, field_validator

from docscraper.core.dates import parse_http_date


def new_id() -> str:
    """Return a fresh 32-char hex identifier (UUID4 without dashes)."""
    return uuid.uuid4().hex


def utcnow() -> datetime:
    """Return a tz-aware datetime in UTC."""
    return datetime.now(UTC)


_DEFAULT_MODEL_CONFIG = ConfigDict(extra="forbid", str_strip_whitespace=True)


class SiteStatus(str, Enum):
    ACTIVE = "active"
    DISABLED = "disabled"


class VersionSource(str, Enum):
    URL = "url"
    REDIRECT = "redirect"
    META = "meta"
    RELEASES_API = "releases_api"


class SiteConfig(BaseModel):
    """Declarative site configuration loaded from ``configs/sites/<tech>.yaml``."""

    model_config = _DEFAULT_MODEL_CONFIG

    tech: str = Field(min_length=1, pattern=r"^[a-z0-9][a-z0-9_-]*$")
    name: str = Field(min_length=1)
    base_url: AnyHttpUrl
    canonical_url: AnyHttpUrl | None = None
    license: str | None = None
    license_url: AnyHttpUrl | None = None
    start_urls: list[AnyHttpUrl] = Field(default_factory=list)
    include_patterns: list[str] = Field(default_factory=list)
    exclude_patterns: list[str] = Field(default_factory=list)
    max_pages: int = Field(default=10_000, ge=1)
    version: str | None = None
    version_source: VersionSource = VersionSource.URL
    # Phase 8: extra knobs for the version resolvers.
    version_alias_path: str | None = None
    version_list_url: AnyHttpUrl | None = None
    version_selector: str | None = None
    version_regex: str | None = None
    releases_api_url: AnyHttpUrl | None = None
    discoverers: list[str] = Field(
        default_factory=lambda: ["llms_txt", "sitemap", "nav_crawl", "seeds"],
    )
    discoverer_url_template: str | None = None
    discoverer_item_selector: str | None = None
    needs_js: bool = False
    adapter: str | None = None
    adapter_config: dict[str, Any] = Field(default_factory=dict)
    rate_limit_seconds: float = Field(default=1.0, ge=0)
    headers: dict[str, str] = Field(default_factory=dict)
    status: SiteStatus = SiteStatus.ACTIVE


class PageStatus(str, Enum):
    PENDING = "pending"
    SCRAPED = "scraped"
    FAILED = "failed"
    EXCLUDED = "excluded"
    DUPLICATE = "duplicate"
    SKIPPED = "skipped"
    CHANGED = "changed"
    CANCELLED = "cancelled"


class Page(BaseModel):
    model_config = _DEFAULT_MODEL_CONFIG

    id: str
    tech: str
    version: str
    source_url: AnyHttpUrl
    final_url: AnyHttpUrl | None = None
    title: str | None = None
    breadcrumbs: list[str] = Field(default_factory=list)
    parent_id: str | None = None
    order: int = 0
    content_hash: str | None = None
    status: PageStatus = PageStatus.PENDING
    http_status: int | None = None
    etag: str | None = None
    last_modified: datetime | None = None
    scraped_at: datetime | None = None
    file_path: str | None = None
    markdown_path: str | None = None
    run_id: str | None = None
    error: str | None = None
    adapter: str | None = None
    created_at: datetime
    updated_at: datetime

    @field_validator("last_modified", mode="before")
    @classmethod
    def _normalize_last_modified(cls, value: Any) -> Any:
        """Accept RFC 1123 HTTP-dates as well as ISO-8601 strings.

        ``FetchResult.last_modified`` is the raw ``Last-Modified`` header,
        and older rows stored it verbatim. Normalizing here keeps a
        legacy row from breaking every read (``find_by_id``, ``list``,
        ``validate``) with a rehydration error.
        """
        if isinstance(value, str):
            parsed = parse_http_date(value)
            if parsed is not None:
                return parsed
        return value


class Asset(BaseModel):
    """A downloaded asset (image, etc.) tracked by the corpus (Phase 12)."""

    model_config = _DEFAULT_MODEL_CONFIG

    id: str
    tech: str = Field(min_length=1, pattern=r"^[a-z0-9][a-z0-9_-]*$")
    version: str = Field(min_length=1)
    source_url: AnyHttpUrl
    local_path: str = Field(min_length=1)
    sha256: str = Field(min_length=64, max_length=64)
    bytes: int = Field(ge=0)
    content_type: str | None = None
    downloaded_at: datetime


class RunStage(str, Enum):
    DISCOVER = "discover"
    FETCH = "fetch"
    CONVERT = "convert"
    VALIDATE = "validate"
    LINK_CHECK = "link_check"
    EXPORT = "export"


class RunStatus(str, Enum):
    QUEUED = "queued"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"


class Run(BaseModel):
    model_config = _DEFAULT_MODEL_CONFIG

    id: str
    tech: str
    version: str
    stages: list[RunStage] = Field(default_factory=lambda: list(RunStage))
    force: bool = False
    limit: int | None = None
    status: RunStatus = RunStatus.QUEUED
    started_at: datetime | None = None
    finished_at: datetime | None = None
    counters: dict[str, int] = Field(default_factory=dict)
    idempotency_key: str | None = None
    config_ref: str | None = None
    requested_by: str | None = None
    created_at: datetime
    updated_at: datetime


class JobKind(str, Enum):
    DISCOVER = "discover"
    FETCH_PAGE = "fetch_page"
    CONVERT_PAGE = "convert_page"
    VALIDATE_PAGE = "validate_page"
    LINK_CHECK = "link_check"
    EXPORT_NOTION = "export_notion"
    AUDIT_LINKS = "audit_links"


class JobStatus(str, Enum):
    QUEUED = "queued"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    DEAD_LETTER = "dead_letter"
    CANCELLED = "cancelled"


class Job(BaseModel):
    model_config = _DEFAULT_MODEL_CONFIG

    id: str
    run_id: str
    kind: JobKind
    payload: dict[str, Any] = Field(default_factory=dict)
    status: JobStatus = JobStatus.QUEUED
    attempts: int = 0
    max_attempts: int = 3
    claimed_by: str | None = None
    lease_expires_at: datetime | None = None
    created_at: datetime
    started_at: datetime | None = None
    finished_at: datetime | None = None
    error_id: str | None = None
    last_error: str | None = None


class EventLevel(str, Enum):
    DEBUG = "debug"
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"


class EventType(str, Enum):
    RUN_CREATED = "run_created"
    RUN_STARTED = "run_started"
    RUN_FINISHED = "run_finished"
    RUN_CANCELLED = "run_cancelled"
    JOB_ENQUEUED = "job_enqueued"
    JOB_CLAIMED = "job_claimed"
    JOB_SUCCEEDED = "job_succeeded"
    JOB_FAILED = "job_failed"
    JOB_RETRY = "job_retry"
    JOB_DEAD_LETTER = "job_dead_letter"
    PAGE_DISCOVERED = "page_discovered"
    PAGE_SCRAPED = "page_scraped"
    PAGE_CONVERTED = "page_converted"
    PAGE_VALIDATED = "page_validated"
    PAGE_FAILED = "page_failed"
    LINK_BROKEN = "link_broken"
    ADAPTER_FALLBACK = "adapter_fallback"


class Event(BaseModel):
    model_config = _DEFAULT_MODEL_CONFIG

    id: str
    run_id: str | None = None
    job_id: str | None = None
    ts: datetime
    level: EventLevel
    type: EventType
    message: str
    context: dict[str, Any] = Field(default_factory=dict)


class ExportStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    SKIPPED = "skipped"


class ExportTarget(str, Enum):
    NOTION = "notion"
    ZIP = "zip"


class Export(BaseModel):
    model_config = _DEFAULT_MODEL_CONFIG

    id: str
    run_id: str
    page_id: str | None = None
    target: ExportTarget
    external_id: str | None = None
    status: ExportStatus = ExportStatus.PENDING
    attempts: int = 0
    started_at: datetime | None = None
    finished_at: datetime | None = None
    error: str | None = None
    context: dict[str, Any] = Field(default_factory=dict)
    created_at: datetime
    updated_at: datetime


__all__ = [
    "new_id",
    "utcnow",
    "SiteStatus",
    "VersionSource",
    "SiteConfig",
    "PageStatus",
    "Page",
    "RunStage",
    "RunStatus",
    "Run",
    "JobKind",
    "JobStatus",
    "Job",
    "EventLevel",
    "EventType",
    "Event",
    "ExportStatus",
    "ExportTarget",
    "Export",
]
