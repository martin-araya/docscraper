"""Schemas for the sites endpoints (Phase 21)."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field

from docscraper.core.models import SiteConfig


class SiteSummary(BaseModel):
    """Summary of a single site (no nested config)."""

    model_config = ConfigDict(extra="forbid")

    tech: str


class SitesListResponse(BaseModel):
    """Response of ``GET /v1/sites``."""

    model_config = ConfigDict(extra="forbid")

    items: list[SiteSummary] = Field(default_factory=list)


class SiteConfigResponse(BaseModel):
    """Response of ``GET /v1/sites/{tech}``."""

    model_config = ConfigDict(extra="forbid")

    site: SiteConfig


__all__ = ["SiteSummary", "SitesListResponse", "SiteConfigResponse"]
