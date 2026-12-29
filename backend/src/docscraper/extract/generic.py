"""Generic and fallback content extractor (Fase 63).

Provides :class:`GenericAdapter`, which handles arbitrary URLs:
1. Domain matching: if the domain matches a pre-configured technology in
   ``configs/sites/<tech>.yaml``, delegates to that specific adapter.
2. Heuristic extraction: removes cruft (``DEFAULT_REMOVE_SELECTORS``) and looks
   for standard content containers (``<main>``, ``<article>``, ``[role="main"]``,
   or nodes with highest text density).
3. Fallback: uses ``trafilatura`` if heuristic extraction finds insufficient text.
"""

from __future__ import annotations

import logging
from collections.abc import Sequence
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

import yaml

from docscraper.core.models import SiteConfig
from docscraper.core.sites import load_site_configs
from docscraper.discover.pipeline import DiscovererPipeline
from docscraper.extract.common import DEFAULT_REMOVE_SELECTORS
from docscraper.extract.trafilatura_adapter import TrafilaturaAdapter
from docscraper.extract.types import ExtractedPage
from docscraper.http.client import HttpClient

try:
    from selectolax.lexbor import LexborHTMLParser
except ImportError:  # pragma: no cover
    LexborHTMLParser = None  # type: ignore[assignment,misc]

logger = logging.getLogger(__name__)
logging.getLogger("trafilatura").setLevel(logging.CRITICAL)

# Heuristic selectors for common documentation and article bodies, in order of preference
HEURISTIC_CONTENT_SELECTORS: tuple[str, ...] = (
    "main",
    "article",
    "[role='main']",
    "[role='article']",
    "#content",
    ".content",
    "#main-content",
    ".main-content",
    ".documentation",
    ".docs-content",
    ".markdown-body",
    ".post-content",
    ".article-content",
    ".entry-content",
)


def _load_domain_configs(
    configs_dir: Path | None = None,
) -> list[SiteConfig]:
    """Scan configs/sites/*.yaml and return list of SiteConfigs."""
    if configs_dir is None:
        return load_site_configs()
    root = configs_dir
    configs: list[SiteConfig] = []
    if not root.is_dir():
        return configs

    for yaml_file in sorted(root.glob("*.yaml")):
        try:
            raw = yaml.safe_load(yaml_file.read_text(encoding="utf-8")) or {}
            cfg = SiteConfig(**raw)
            configs.append(cfg)
        except Exception as exc:
            logger.debug("could not load site config %s: %s", yaml_file, exc)
    return configs


class GenericAdapter:
    """Universal adapter for arbitrary URLs with domain matching and heuristic extraction."""

    name: str = "generic"

    def __init__(
        self,
        *,
        needs_js: bool = False,
        configs_dir: Path | None = None,
        custom_remove_selectors: Sequence[str] = (),
    ) -> None:
        self.needs_js = needs_js
        self._configs_dir = configs_dir
        self._remove_selectors = tuple(custom_remove_selectors) or DEFAULT_REMOVE_SELECTORS
        self._domain_configs: list[SiteConfig] | None = None

    def _get_domain_configs(self) -> list[SiteConfig]:
        if self._domain_configs is None:
            self._domain_configs = _load_domain_configs(self._configs_dir)
        return self._domain_configs

    def find_matching_site_config(self, url: str) -> SiteConfig | None:
        """Find a SiteConfig whose base_url or canonical_url matches the given URL."""
        parts = urlsplit(url)
        netloc = parts.netloc.lower()
        if not netloc:
            return None
        bare = netloc.removeprefix("www.")
        path = parts.path
        configs = self._get_domain_configs()

        # Domain alias map (e.g. ruff.rs -> ruff)
        domain_aliases: dict[str, str] = {
            "ruff.rs": "ruff",
            "typescriptlang.org": "typescript",
            "prettier.io": "prettier",
            "biomejs.dev": "biome",
            "developers.notion.com": "notion",
            "notion.com": "notion",
            "docs.micronaut.io": "micronaut",
            "guides.micronaut.io": "micronaut",
            "micronaut.io": "micronaut",
            "openrouter.ai": "openrouter",
        }
        if bare in domain_aliases:
            target_tech = domain_aliases[bare]
            for cfg in configs:
                if cfg.tech == target_tech:
                    return cfg

        best_match: SiteConfig | None = None
        best_path_len: int = -1

        for cfg in configs:
            for candidate in (cfg.base_url, cfg.canonical_url):
                if candidate is None:
                    continue
                c_parts = urlsplit(str(candidate))
                c_netloc = c_parts.netloc.lower()
                c_bare = c_netloc.removeprefix("www.")
                if c_bare == bare or c_netloc == netloc:
                    c_path = c_parts.path.rstrip("/")
                    if (not c_path or path == c_path or path.startswith(c_path + "/")) and len(
                        c_path
                    ) > best_path_len:
                        best_path_len = len(c_path)
                        best_match = cfg

        return best_match

    async def discover(self, site: SiteConfig, http: HttpClient) -> list[str]:
        """Delegate discovery to DiscovererPipeline."""
        pipeline = DiscovererPipeline()
        final, _ = await pipeline.run(site, http)
        return list(final.urls.keys())

    async def breadcrumbs(self, html: str) -> list[str]:
        """Extract breadcrumb trail from HTML if available."""
        if LexborHTMLParser is None:
            return []
        tree = LexborHTMLParser(html)
        crumbs: list[str] = []
        for selector in ("nav[aria-label='breadcrumb']", ".breadcrumbs", ".breadcrumb"):
            node = tree.css_first(selector)
            if node:
                for a in node.css("a"):
                    text = (a.text() or "").strip()
                    if text and text not in crumbs:
                        crumbs.append(text)
                if crumbs:
                    return crumbs
        return crumbs

    async def extract(self, html: str, url: str) -> ExtractedPage:
        """Extract clean main content from HTML.

        1. If a matching SiteConfig exists for the URL's domain, delegates to its adapter.
        2. Otherwise, applies heuristic DOM extraction (stripping cruft and finding main content).
        3. If heuristic extraction yields insufficient text (< 100 chars), falls back to Trafilatura.
        """
        # 0. Handle client-side and meta redirects
        import re

        redirect_match = re.search(r'window\.location(?:\.href)?\s*=\s*["\']([^"\']+)["\']', html)
        if not redirect_match:
            redirect_match = re.search(
                r'<meta[^>]+http-equiv=["\']refresh["\'][^>]+content=["\'][^;]*;\s*url=([^"\']+)["\']',
                html,
                re.IGNORECASE,
            )
        if redirect_match:
            dest_url = redirect_match.group(1)
            content = f'<h1>Moved</h1>\n<p>This page has moved to <a href="{dest_url}">{dest_url}</a>.</p>'
            return ExtractedPage(
                title="Moved",
                content=content,
                metadata={"adapter": "generic", "strategy": "redirect", "redirect_url": dest_url},
                final_url=url,
            )

        # 1. Domain matching
        matching_site = self.find_matching_site_config(url)
        if matching_site is not None:
            try:
                from docscraper.extract.registry import get_adapter_for

                matched_adapter = get_adapter_for(matching_site)
                if not isinstance(matched_adapter, GenericAdapter):
                    extracted = await matched_adapter.extract(html, url)
                    extracted.metadata["matched_domain_adapter"] = matching_site.tech
                    extracted.metadata["adapter"] = (
                        getattr(matching_site, "adapter", None) or matching_site.tech
                    )
                    return extracted
            except Exception as exc:
                logger.debug(
                    "delegated extraction for %s failed, falling back to heuristics: %s", url, exc
                )

        # 2. Heuristic extraction with selectolax
        if LexborHTMLParser is not None:
            tree = LexborHTMLParser(html)

            # Extract title
            title: str | None = None
            title_node = tree.css_first("title")
            if title_node and title_node.text():
                title = title_node.text().strip()
            if not title:
                h1_node = tree.css_first("h1")
                if h1_node and h1_node.text():
                    title = h1_node.text().strip()

            # Remove cruft selectors
            for sel in self._remove_selectors:
                for cruft in tree.css(sel):
                    if cruft.tag in ("main", "article", "body", "html"):
                        continue
                    if (
                        cruft.css_first("main") is not None
                        or cruft.css_first("article") is not None
                    ):
                        continue
                    cruft.decompose()

            # Find candidate container
            best_node: Any = None
            best_text_len = 0
            best_sel = ""
            for sel in HEURISTIC_CONTENT_SELECTORS:
                node = tree.css_first(sel)
                if node:
                    text_len = len((node.text() or "").strip())
                    if text_len > best_text_len:
                        best_node = node
                        best_text_len = text_len
                        best_sel = sel
                        if (
                            sel in ("main", "article", "[role='main']", "[role='article']")
                            and text_len >= 20
                        ):
                            break

            if best_node is not None and best_text_len >= 20:
                crumbs = await self.breadcrumbs(html)
                return ExtractedPage(
                    title=title,
                    content=best_node.html or "",
                    breadcrumbs=crumbs,
                    metadata={"adapter": "generic", "strategy": "heuristic", "selector": best_sel},
                )

        # 3. Fallback to Trafilatura
        try:
            traf = TrafilaturaAdapter(tech="generic")
            extracted = await traf.extract(html, url)
            if extracted.content and len(extracted.content.strip()) > 30:
                extracted.metadata["adapter"] = "generic"
                extracted.metadata["strategy"] = "trafilatura"
                return extracted
        except Exception as exc:
            logger.debug("trafilatura fallback failed: %s", exc)

        # Final fallback: return body or raw html stripped of scripts
        body_content = html
        if LexborHTMLParser is not None:
            tree = LexborHTMLParser(html)
            for sel in self._remove_selectors:
                for cruft in tree.css(sel):
                    if cruft.tag in ("main", "article", "body", "html"):
                        continue
                    if (
                        cruft.css_first("main") is not None
                        or cruft.css_first("article") is not None
                    ):
                        continue
                    cruft.decompose()
            body_node = tree.css_first("body")
            if body_node and body_node.html:
                body_content = body_node.html

        return ExtractedPage(
            title=title if "title" in locals() and title else None,
            content=body_content,
            metadata={"adapter": "generic_raw"},
        )


__all__ = [
    "GenericAdapter",
    "HEURISTIC_CONTENT_SELECTORS",
]
