"""Frontmatter injection for the Markdown output (Phase 11+)."""

from docscraper.frontmatter.model import Frontmatter, build_frontmatter
from docscraper.frontmatter.parse import parse_frontmatter
from docscraper.frontmatter.render import prepend, prepend_convert_result, render_frontmatter

__all__ = [
    "Frontmatter",
    "build_frontmatter",
    "parse_frontmatter",
    "render_frontmatter",
    "prepend",
    "prepend_convert_result",
]
