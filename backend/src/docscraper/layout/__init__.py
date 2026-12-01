"""Deterministic filesystem layout for scraped pages (Phase 11)."""

from docscraper.layout.paths import (
    PageLayout,
    adhoc_page_outpath,
    adhoc_slug_for_url,
    normalize_url_path,
    page_outpath,
    page_relpath,
)
from docscraper.layout.strategy import (
    LayoutMode,
    compute_page_target,
    slug_from_relative_path,
)

__all__ = [
    "PageLayout",
    "adhoc_page_outpath",
    "adhoc_slug_for_url",
    "normalize_url_path",
    "page_outpath",
    "page_relpath",
    "LayoutMode",
    "compute_page_target",
    "slug_from_relative_path",
]
