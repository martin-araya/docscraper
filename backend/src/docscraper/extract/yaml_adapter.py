"""Declarative adapter built from a :class:`SiteConfig`.

Covers 80% of the technical-documentation sites without needing
a custom Python class. The relevant configuration keys live in
``SiteConfig.adapter_config``:

* ``content_selector`` (str) — comma-separated CSS selectors to find
  the main content block. Tries each in order; first match wins.
* ``remove_selectors`` (tuple[str, ...]) — CSS selectors for cruft to
  remove before extraction. Defaults to
  :data:`docscraper.extract.common.DEFAULT_REMOVE_SELECTORS`.
* ``breadcrumb_selectors`` (tuple[str, ...]) — CSS selectors for the
  breadcrumb trail. Defaults to
  :data:`docscraper.extract.common.BREADCRUMB_SELECTORS`.
* ``pre_process`` / ``post_process`` — optional callables (None for
  Phase 9; reserved for custom adapters in Phase 13+).
* ``extract_metadata`` (bool) — whether to attach page-level metadata.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from docscraper.core.models import SiteConfig
from docscraper.discover import DiscovererPipeline
from docscraper.extract.common import (
    BREADCRUMB_SELECTORS,
    DEFAULT_CONTENT_SELECTOR,
    DEFAULT_REMOVE_SELECTORS,
)
from docscraper.extract.types import ExtractedPage
from docscraper.http.client import HttpClient

try:
    from selectolax.lexbor import LexborHTMLParser
except ImportError:  # pragma: no cover - guarded by pyproject
    LexborHTMLParser = None  # type: ignore[assignment,misc]


def _identity(value: Any) -> Any:
    return value


class YAMLAdapter:
    """Declarative adapter built from a :class:`SiteConfig`."""

    def __init__(self, site: SiteConfig) -> None:
        self._site = site
        cfg = site.adapter_config or {}
        self._content_selectors: tuple[str, ...] = tuple(
            s.strip()
            for s in cfg.get("content_selector", DEFAULT_CONTENT_SELECTOR).split(",")
            if s.strip()
        )
        self._remove_selectors: tuple[str, ...] = tuple(
            cfg.get("remove_selectors", DEFAULT_REMOVE_SELECTORS)
        )
        self._breadcrumb_selectors: tuple[str, ...] = tuple(
            cfg.get("breadcrumb_selectors", BREADCRUMB_SELECTORS)
        )
        self._pre_process: Callable[[str], str] = cfg.get("pre_process") or _identity
        self._post_process: Callable[[str], str] = cfg.get("post_process") or _identity
        self._extract_metadata: bool = bool(cfg.get("extract_metadata", False))

    @property
    def name(self) -> str:
        return self._site.tech

    @property
    def needs_js(self) -> bool:
        return self._site.needs_js

    async def discover(self, site: SiteConfig, http: HttpClient) -> list[str]:
        """Delegate to the Fase 7 discoverer pipeline."""
        pipeline = DiscovererPipeline()
        final, _ = await pipeline.run(self._site, http)
        return list(final.urls.keys())

    async def extract(self, html: str, url: str) -> ExtractedPage:
        if LexborHTMLParser is None:
            raise RuntimeError("selectolax.lexbor is required for the extract adapter")
        html = self._pre_process(html)
        tree = LexborHTMLParser(html)
        title = self._title(tree)
        breadcrumbs = self._breadcrumbs(tree)
        for sel in self._remove_selectors:
            for node in tree.css(sel):
                if node.tag in ("main", "article", "body", "html"):
                    continue
                if (
                    node.css_first("main") is not None
                    or node.css_first("article") is not None
                    or node.css_first("#content") is not None
                ):
                    continue
                node.decompose()
        content_html = ""
        for sel in self._content_selectors:
            nodes = tree.css(sel)
            if nodes:
                content_html = nodes[0].html or ""
                break
        if not content_html:
            body = tree.body
            if body is not None and body.html is not None:
                content_html = body.html
            if not content_html and tree.html is not None:
                content_html = tree.html
        content_html = self._post_process(content_html)
        metadata: dict[str, Any] = {"url": url} if self._extract_metadata else {}
        return ExtractedPage(
            title=title,
            content=content_html or "",
            breadcrumbs=breadcrumbs,
            metadata=metadata,
            final_url=url,
        )

    async def breadcrumbs(self, html: str) -> list[str]:
        if LexborHTMLParser is None:
            return []
        tree = LexborHTMLParser(html)
        return self._breadcrumbs(tree)

    def _title(self, tree: Any) -> str | None:
        title_node = tree.css_first("title")
        if title_node is None:
            return None
        return title_node.text(strip=True) or None

    def _breadcrumbs(self, tree: Any) -> list[str]:
        for sel in self._breadcrumb_selectors:
            nodes = tree.css(sel)
            if nodes:
                return [n.text(strip=True) for n in nodes if n.text(strip=True)]
        return []


__all__ = ["YAMLAdapter"]
