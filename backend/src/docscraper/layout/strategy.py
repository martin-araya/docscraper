"""Layout strategies and URL-to-file path mapping rules.

Supports multiple filesystem organization strategies for scraped documentation:
- HIERARCHICAL: Traditional tree mirroring website path structure (branch/index.md, leaf.md).
- FLAT: All files placed directly in a single folder without subdirectories (docs-intro.md, api-fetch.md).
- BY_SECTION: Grouped by top-level section folder (api/fetch.md, guide/routing.md), flat inside each section.
- NUMBERED: Flat directory with sequential 3-digit order prefixes (001-index.md, 002-intro.md).
- NESTED: Notion-compatible layout where every single page has its own directory (section/page/index.md).
"""

from __future__ import annotations

from enum import StrEnum
from typing import Final

_FORBIDDEN_CHARS: Final[frozenset[str]] = frozenset('<>"|?*:\\')


class LayoutMode(StrEnum):
    """File organization modes for scraped documentation."""

    HIERARCHICAL = "hierarchical"
    FLAT = "flat"
    BY_SECTION = "by-section"
    NUMBERED = "numbered"
    NESTED = "nested"


def clean_slug_segment(segment: str) -> str:
    """Sanitize a path segment into a clean, filesystem-safe slug."""
    clean = "".join("_" if ch in _FORBIDDEN_CHARS or ord(ch) < 32 else ch for ch in segment)
    clean = clean.replace(" ", "-")
    while "--" in clean:
        clean = clean.replace("--", "-")
    return clean.strip(".-_") or "index"


def slug_from_relative_path(rel_path: str) -> str:
    """Produce a flat, readable file slug from a relative URL path.

    Example: ``docs/web/api/request`` -> ``docs-web-api-request``
    """
    if not rel_path:
        return "index"
    segments = [clean_slug_segment(s) for s in rel_path.split("/") if s.strip()]
    if not segments:
        return "index"
    return "-".join(segments)


def compute_page_target(
    rel_path: str,
    layout_mode: LayoutMode | str = LayoutMode.HIERARCHICAL,
    *,
    index: int = 1,
    has_descendants: bool = False,
) -> str:
    """Compute the relative target file path for a planned page under the root directory.

    Args:
        rel_path: Relative URL path from seed scope (e.g. ``""``, ``"app/getting-started"``).
        layout_mode: The organization strategy to use.
        index: 1-indexed sequential discovery order (used for NUMBERED mode).
        has_descendants: True if another in-scope URL starts with ``f"{rel_path}/"``.

    Returns:
        Relative file path ending in ``.md`` (e.g. ``"index.md"``, ``"getting-started.md"``).
    """
    if isinstance(layout_mode, str):
        try:
            mode = LayoutMode(layout_mode.lower().strip())
        except ValueError:
            mode = LayoutMode.HIERARCHICAL
    else:
        mode = layout_mode

    rel = rel_path.strip("/")

    if mode == LayoutMode.FLAT:
        if not rel:
            return "index.md"
        slug = slug_from_relative_path(rel)
        return f"{slug}.md"

    if mode == LayoutMode.NUMBERED:
        if not rel:
            return f"{index:03d}-index.md"
        slug = slug_from_relative_path(rel)
        return f"{index:03d}-{slug}.md"

    if mode == LayoutMode.BY_SECTION:
        if not rel:
            return "index.md"
        if "/" not in rel:
            return f"{clean_slug_segment(rel)}.md"
        section, rest = rel.split("/", 1)
        sec_clean = clean_slug_segment(section)
        rest_slug = slug_from_relative_path(rest)
        return f"{sec_clean}/{rest_slug}.md"

    if mode == LayoutMode.NESTED:
        if not rel:
            return "index.md"
        # Notion-style: every page has its own folder containing index.md
        safe_segments = "/".join(clean_slug_segment(s) for s in rel.split("/") if s.strip())
        return f"{safe_segments}/index.md"

    # Default: HIERARCHICAL
    if not rel:
        return "index.md"
    safe_segments = "/".join(clean_slug_segment(s) for s in rel.split("/") if s.strip())
    if has_descendants:
        return f"{safe_segments}/index.md"
    return f"{safe_segments}.md"


__all__ = [
    "LayoutMode",
    "clean_slug_segment",
    "slug_from_relative_path",
    "compute_page_target",
]
