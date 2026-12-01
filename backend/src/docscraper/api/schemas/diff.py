"""Schemas for the diff endpoint (Phase 24)."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field

from docscraper.core.models import Page


class PageSummary(BaseModel):
    """Slim projection of a page used inside diff responses."""

    model_config = ConfigDict(extra="forbid")

    id: str
    tech: str
    version: str
    source_url: str
    title: str | None = None
    status: str
    content_hash: str | None = None


class ModifiedEntry(BaseModel):
    """A pair of (page_a, page_b) describing a modification."""

    model_config = ConfigDict(extra="forbid")

    before: PageSummary
    after: PageSummary


class DiffResponse(BaseModel):
    """Response of ``GET /v1/diff?a=...&b=...``.

    The lists are truncated to ``limit`` items; ``truncated`` is true
    if the underlying :class:`docscraper.store.diff.RunDiff` had more
    than ``limit`` items in any list.
    """

    model_config = ConfigDict(extra="forbid")

    run_a: str
    run_b: str
    added: list[PageSummary] = Field(default_factory=list)
    removed: list[PageSummary] = Field(default_factory=list)
    modified: list[ModifiedEntry] = Field(default_factory=list)
    unchanged_count: int = 0
    truncated: bool = False
    total_added: int = 0
    total_removed: int = 0
    total_modified: int = 0


def page_to_summary(page: Page) -> PageSummary:
    return PageSummary(
        id=page.id,
        tech=page.tech,
        version=page.version,
        source_url=str(page.source_url),
        title=page.title,
        status=page.status.value,
        content_hash=page.content_hash,
    )


__all__ = ["DiffResponse", "ModifiedEntry", "PageSummary", "page_to_summary"]
