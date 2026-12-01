"""Link and anchor resolution for the Markdown corpus (Phase 12)."""

from docscraper.links.checker import (
    BrokenAnchor,
    BrokenLink,
    LinkReport,
    check_links,
)
from docscraper.links.link_map import (
    LinkMap,
    ResolvedLink,
    build_link_map,
    extract_anchors,
    extract_anchors_from_file,
)
from docscraper.links.rewrite import (
    DownloadedImage,
    RewriteResult,
    rewrite_markdown,
)

__all__ = [
    "LinkMap",
    "ResolvedLink",
    "BrokenLink",
    "BrokenAnchor",
    "DownloadedImage",
    "RewriteResult",
    "LinkReport",
    "build_link_map",
    "extract_anchors",
    "extract_anchors_from_file",
    "rewrite_markdown",
    "check_links",
]
