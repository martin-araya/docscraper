"""Discoverer pipeline: orchestrate the cascade, dedupe, filter, cap."""

from __future__ import annotations

from typing import Any

from docscraper.core.models import SiteConfig
from docscraper.discover.base import Discoverer
from docscraper.discover.file_links import FileLinkDiscoverer
from docscraper.discover.filters import apply_filters
from docscraper.discover.llms_txt import LlmsTxtDiscoverer
from docscraper.discover.nav_crawl import NavCrawlDiscoverer
from docscraper.discover.seeds import SeedsDiscoverer
from docscraper.discover.sitemap import SitemapDiscoverer
from docscraper.discover.types import DiscovererResult
from docscraper.http.client import HttpClient

_REGISTRY: dict[str, type[Discoverer]] = {
    "seeds": SeedsDiscoverer,
    "llms_txt": LlmsTxtDiscoverer,
    "sitemap": SitemapDiscoverer,
    "nav_crawl": NavCrawlDiscoverer,
    "file_links": FileLinkDiscoverer,
}

# Per-discoverer kwargs accepted by the pipeline. Discoverers that
# don't take a particular kwarg ignore it (we filter here).
_PIPELINE_KEYS: dict[str, tuple[str, ...]] = {
    "seeds": (),
    "llms_txt": (),
    "sitemap": (),
    "nav_crawl": ("render_client_factory",),
    "file_links": ("sources", "urls", "base_url"),
}


def get_discoverer(name: str, **kwargs: Any) -> Discoverer:
    """Instantiate a discoverer by name; pass relevant kwargs to the constructor."""
    if name not in _REGISTRY:
        raise ValueError(f"unknown discoverer {name!r}; known: {list(_REGISTRY)}")
    allowed = _PIPELINE_KEYS.get(name, ())
    filtered = {k: v for k, v in kwargs.items() if k in allowed}
    return _REGISTRY[name](**filtered)


class DiscovererPipeline:
    """Run the configured cascade of discoverers and aggregate the result."""

    def __init__(self, render_client_factory: Any | None = None) -> None:
        self._render_factory = render_client_factory

    async def run(
        self, site: SiteConfig, http: HttpClient
    ) -> tuple[DiscovererResult, dict[str, DiscovererResult]]:
        """Run all discoverers in ``site.discoverers`` order.

        Returns the merged :class:`DiscovererResult` and a mapping of
        per-stage results (handy for reporting in the CLI).
        """
        per_stage: dict[str, DiscovererResult] = {}
        final = DiscovererResult()
        for name in site.discoverers:
            try:
                d = get_discoverer(name, render_client_factory=self._render_factory)
            except ValueError as exc:
                per_stage[name] = DiscovererResult(errors=[f"{name}: {exc}"])
                final.errors.append(f"{name}: {exc}")
                continue
            try:
                result = await d.discover(site, http)
            except Exception as exc:
                result = DiscovererResult(errors=[f"{name}: {type(exc).__name__}: {exc}"])
            per_stage[name] = result
            final.merge(result)
        # Apply filters
        before = len(final.urls)
        filtered = apply_filters(
            final.urls,
            include=list(site.include_patterns),
            exclude=list(site.exclude_patterns),
        )
        if len(filtered) != before:
            final.warnings.append(f"filters dropped {before - len(filtered)} URLs")
        final.urls = filtered
        # Cap at max_pages
        if len(final.urls) > site.max_pages:
            kept = dict(list(final.urls.items())[: site.max_pages])
            final.urls = kept
            final.warnings.append(f"max_pages={site.max_pages} truncated result")
        return final, per_stage


__all__ = [
    "DiscovererPipeline",
    "Discoverer",
    "get_discoverer",
    "DiscovererResult",
]
