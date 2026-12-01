"""Output type for the extraction subsystem (Phase 9)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class ExtractedPage:
    """The output of :meth:`docscraper.extract.base.Adapter.extract`.

    ``content`` is the HTML stripped of nav/footer/cookie-banners/etc.
    and ready to be converted to Markdown by Fase 10. ``breadcrumbs``
    is the trail extracted from the page (may be empty).
    """

    title: str | None
    content: str
    breadcrumbs: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)
    final_url: str | None = None

    @property
    def content_length(self) -> int:
        return len(self.content)


__all__ = ["ExtractedPage"]
