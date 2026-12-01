"""URL discovery subsystem (Phase 7).

Cascaded discoverers that share a common interface and a pipeline
that orchestrates them. The four implementations are:

* :class:`~docscraper.discover.seeds.SeedsDiscoverer` — manual entry.
* :class:`~docscraper.discover.llms_txt.LlmsTxtDiscoverer` — llms.txt files.
* :class:`~docscraper.discover.sitemap.SitemapDiscoverer` — XML sitemaps.
* :class:`~docscraper.discover.nav_crawl.NavCrawlDiscoverer` — BFS over
  the navigation tree.
"""

from docscraper.discover.base import Discoverer, DiscovererError
from docscraper.discover.file_links import (
    VALID_SCHEMES,
    FileLinkDiscoverer,
    FileLinkParseError,
    FileLinkParseResult,
    ParsedLink,
    parse_direct_urls,
    parse_links_source,
    parse_md_links,
    parse_txt_links,
)
from docscraper.discover.filters import apply_filters
from docscraper.discover.llms_txt import LlmsTxtDiscoverer
from docscraper.discover.nav_crawl import NavCrawlDiscoverer
from docscraper.discover.normalize import is_in_scope, normalize_url
from docscraper.discover.pipeline import (
    DiscovererPipeline,
    get_discoverer,
)
from docscraper.discover.seeds import SeedsDiscoverer
from docscraper.discover.sitemap import SitemapDiscoverer
from docscraper.discover.types import DiscoveredUrl, DiscovererResult

__all__ = [
    "Discoverer",
    "DiscovererError",
    "DiscovererPipeline",
    "DiscoveredUrl",
    "DiscovererResult",
    "FileLinkDiscoverer",
    "FileLinkParseError",
    "FileLinkParseResult",
    "LlmsTxtDiscoverer",
    "NavCrawlDiscoverer",
    "ParsedLink",
    "SeedsDiscoverer",
    "SitemapDiscoverer",
    "VALID_SCHEMES",
    "apply_filters",
    "get_discoverer",
    "is_in_scope",
    "normalize_url",
    "parse_direct_urls",
    "parse_links_source",
    "parse_md_links",
    "parse_txt_links",
]
