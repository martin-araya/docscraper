"""Fallback adapter that uses ``trafilatura`` for main-content extraction.

Used when no specific :class:`SiteConfig.adapter_config` is available.
"""

from __future__ import annotations

from typing import Any

from docscraper.core.models import SiteConfig
from docscraper.discover import DiscovererPipeline
from docscraper.extract.common import BREADCRUMB_SELECTORS
from docscraper.extract.types import ExtractedPage
from docscraper.http.client import HttpClient

# trafilatura stubs may make mypy see a name clash.  We avoid
# re-binding by referencing the module directly through a closure.
try:
    import trafilatura
except ImportError:  # pragma: no cover - guarded by pyproject
    del trafilatura
    trafilatura = None  # type: ignore[assignment]

try:
    from selectolax.lexbor import LexborHTMLParser
except ImportError:  # pragma: no cover
    LexborHTMLParser = None  # type: ignore[assignment,misc]


class TrafilaturaAdapter:
    """Fallback adapter for sites without a specific configuration."""

    def __init__(
        self,
        tech: str = "trafilatura",
        needs_js: bool = False,
        site: SiteConfig | None = None,
    ) -> None:
        self._tech = tech
        self._needs_js = needs_js
        self._site: SiteConfig | None = site

    @property
    def name(self) -> str:
        return self._tech

    @property
    def needs_js(self) -> bool:
        return self._needs_js

    async def discover(self, site: SiteConfig, http: HttpClient) -> list[str]:
        """Delegate to the Fase 7 discoverer pipeline."""
        pipeline = DiscovererPipeline()
        site_for_pipeline = self._site if self._site is not None else site
        final, _ = await pipeline.run(site_for_pipeline, http)
        return list(final.urls.keys())

    async def extract(self, html: str, url: str) -> ExtractedPage:
        if trafilatura is None:
            raise RuntimeError("trafilatura is required for TrafilaturaAdapter")
        extracted = (
            trafilatura.extract(
                html,
                include_links=False,
                favor_precision=True,
                with_metadata=True,
            )
            or ""
        )
        metadata: dict[str, Any] = {}
        meta_obj = trafilatura.extract_metadata(html)
        if meta_obj is not None:
            meta_dict = meta_obj.as_dict()
            # ``as_dict`` returns a dict with str values.
            for key in ("title", "author", "description", "sitename", "url"):
                if meta_dict.get(key):
                    metadata[key] = meta_dict[key]
        title: str | None = metadata.get("title")
        if not title and LexborHTMLParser is not None:
            tree = LexborHTMLParser(html)
            title_node = tree.css_first("title")
            if title_node is not None:
                title = title_node.text(strip=True) or None
        breadcrumbs: list[str] = []
        if LexborHTMLParser is not None:
            tree = LexborHTMLParser(html)
            for sel in BREADCRUMB_SELECTORS:
                nodes = tree.css(sel)
                if nodes:
                    breadcrumbs = [n.text(strip=True) for n in nodes if n.text(strip=True)]
                    break
        return ExtractedPage(
            title=title,
            content=extracted,
            breadcrumbs=breadcrumbs,
            metadata=metadata or {"url": url},
            final_url=url,
        )

    async def breadcrumbs(self, html: str) -> list[str]:
        if LexborHTMLParser is None:
            return []
        tree = LexborHTMLParser(html)
        for sel in BREADCRUMB_SELECTORS:
            nodes = tree.css(sel)
            if nodes:
                return [n.text(strip=True) for n in nodes if n.text(strip=True)]
        return []


__all__ = ["TrafilaturaAdapter"]
