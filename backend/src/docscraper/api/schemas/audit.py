"""Schemas for the audit endpoints (Fase 42, extended in Fase 43)."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class SitemapEntry(BaseModel):
    """One row of the sitemap response."""

    model_config = ConfigDict(extra="forbid")

    id: str
    source_url: str
    status: str
    title: str | None = None


class SitemapResponse(BaseModel):
    """Body of ``GET /v1/audit/sitemap/:tech/:version``."""

    model_config = ConfigDict(extra="forbid")

    tech: str
    version: str
    items: list[SitemapEntry]
    next_cursor: str | None = None


class CoverageBucket(BaseModel):
    """Per-section coverage bucket."""

    model_config = ConfigDict(extra="forbid")

    section: str
    total: int
    scraped: int


class CoverageResponse(BaseModel):
    """Body of ``GET /v1/audit/coverage/:tech/:version``."""

    model_config = ConfigDict(extra="forbid")

    tech: str
    version: str
    discovered: int
    by_status: dict[str, int]
    by_section: list[CoverageBucket]


class AdapterBreakdown(BaseModel):
    """One row of the per-adapter breakdown in :class:`SelectorsResponse`."""

    model_config = ConfigDict(extra="forbid")

    adapter: str
    converted: int


class SelectorsResponse(BaseModel):
    """Body of ``GET /v1/audit/selectors/:tech``."""

    model_config = ConfigDict(extra="forbid")

    tech: str
    scraped_total: int
    converted_total: int
    conversion_rate: float
    generic_extractor_estimate: int
    unknown_adapter_total: int
    by_adapter: list[AdapterBreakdown]


class LinkAuditItem(BaseModel):
    """One row of the link audit (Fase 35 link_results)."""

    model_config = ConfigDict(extra="forbid")

    id: int
    page_id: str | None
    tech: str | None
    version: str | None
    total_links: int
    internal_total: int
    external_total: int
    broken_count: int
    anchor_count: int
    broken: list[Any] = Field(default_factory=list)
    anchors: list[Any] = Field(default_factory=list)
    created_at: str


class LinksAuditResponse(BaseModel):
    """Body of ``GET /v1/audit/links/:run_id``."""

    model_config = ConfigDict(extra="forbid")

    run_id: str
    items: list[LinkAuditItem]


class LinksExternalResponse(BaseModel):
    """Body of ``GET /v1/audit/links-external/:run_id``."""

    model_config = ConfigDict(extra="forbid")

    run_id: str
    items: list[dict[str, Any]]
    total: int
    failed: int
    next_cursor: str | None = None


class AuditScanResponse(BaseModel):
    """Body of ``POST /v1/audit/scan`` (202)."""

    model_config = ConfigDict(extra="forbid")

    audit_id: str
    job_id: str
    tech: str
    version: str
    sample_size: int
    method: str


__all__ = [
    "SitemapEntry",
    "SitemapResponse",
    "CoverageBucket",
    "CoverageResponse",
    "AdapterBreakdown",
    "SelectorsResponse",
    "LinkAuditItem",
    "LinksAuditResponse",
    "LinksExternalResponse",
    "AuditScanResponse",
]
