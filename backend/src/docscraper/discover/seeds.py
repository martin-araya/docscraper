"""Seeds discoverer: returns ``SiteConfig.start_urls`` unchanged.

This is the manual-entry point of the cascade. It runs first so the
succeeding discoverers (sitemap, llms.txt) have a fallback if their
sources are absent.
"""

from __future__ import annotations

from docscraper.core.models import SiteConfig
from docscraper.discover.normalize import normalize_url
from docscraper.discover.types import DiscoveredUrl, DiscovererResult
from docscraper.http.client import HttpClient


class SeedsDiscoverer:
    """Return ``site.start_urls`` as the initial set of discovered URLs."""

    name = "seeds"

    async def discover(self, site: SiteConfig, http: HttpClient) -> DiscovererResult:
        result = DiscovererResult()
        for u in site.start_urls:
            norm = normalize_url(str(u))
            result.add(DiscoveredUrl(url=norm, sources=(self.name,)))
        return result


__all__ = ["SeedsDiscoverer"]
