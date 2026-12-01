"""Schemas for the pages endpoints (Phase 24)."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from docscraper.core.models import Page, PageStatus


class PageListResponse(BaseModel):
    """Response of ``GET /v1/pages``."""

    model_config = ConfigDict(extra="forbid")

    items: list[Page] = Field(default_factory=list)
    next_cursor: str | None = None


class PageDetailResponse(BaseModel):
    """Response of ``GET /v1/pages/{id}``.

    The ``markdown`` field is the body of the converted Markdown file
    (without the frontmatter). The ``frontmatter`` field is the YAML
    block parsed as a JSON object so the frontend can render it
    without re-parsing the text.
    """

    model_config = ConfigDict(extra="forbid")

    page: Page
    markdown: str = ""
    frontmatter: dict[str, Any] = Field(default_factory=dict)


class PageListQuery(BaseModel):
    """Query parameters for ``GET /v1/pages`` (documented in OpenAPI)."""

    model_config = ConfigDict(extra="forbid")

    tech: str | None = None
    version: str | None = None
    status: PageStatus | None = None
    q: str | None = None
    limit: int = Field(default=50, ge=1, le=500)
    after: str | None = None


__all__ = ["PageListResponse", "PageDetailResponse", "PageListQuery"]
