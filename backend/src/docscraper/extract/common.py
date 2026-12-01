"""Default CSS selectors used by the adapters.

The defaults cover the most common cruft in technical documentation
sites: nav bars, footers, cookie banners, "edit this page" links,
search bars, and ``<script>``/``<style>`` nodes. The breadcrumb
selectors cover the de-facto patterns (HTML5 microdata, ARIA, common
class names).
"""

from __future__ import annotations

# A tuple of CSS selectors for cruft that gets removed before extraction.
DEFAULT_REMOVE_SELECTORS: tuple[str, ...] = (
    "nav",
    "footer",
    "aside",
    "[class*=cookie]",
    "[class*=consent]",
    "[role=banner]",
    "header[class*=banner]",
    ".banner",
    "[class~=ad]",
    "[class~=ads]",
    "[class*=advert]",
    "[class*=sponsor]",
    "[role=navigation]",
    "[role=banner]",
    "[role=contentinfo]",
    'a[href*="edit"]',  # GitHub "Edit this page"
    'a[href*="/edit/"]',
    'a[href*="/_edit/"]',
    "form[role=search]",
    "noscript",
)


# CSS selectors for the breadcrumb trail. Tried in order; the first that
# matches wins.
BREADCRUMB_SELECTORS: tuple[str, ...] = (
    'nav[aria-label*="readcrumb"] a',
    ".breadcrumb a",
    '[itemtype*="BreadcrumbList"] a',
    "ol.breadcrumb li a",
    "ul.breadcrumb li a",
)


# Comma-separated CSS selector for the main content block. We try each
# in order and pick the first match.
DEFAULT_CONTENT_SELECTOR: str = "main, article, [role=main]"


__all__ = [
    "DEFAULT_REMOVE_SELECTORS",
    "BREADCRUMB_SELECTORS",
    "DEFAULT_CONTENT_SELECTOR",
]
