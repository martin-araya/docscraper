"""Nav-crawl discoverer: BFS over the navigation tree, scope-limited.

For each URL in the BFS queue, the discoverer fetches the page and
parses the ``<a href="...">`` links out of it. The links are added to
the queue (and to the result) if they pass the scope filter.

If ``site.needs_js`` is true, the discoverer takes the optional
``render_client_factory`` to obtain a :class:`RenderClient` (or stub)
and uses it instead of the plain ``HttpClient`` for HTML fetching.
The factory is awaited once to acquire the client, then entered as an
async context manager for the lifetime of the BFS.
"""

from __future__ import annotations

from collections import deque
from typing import Any

from docscraper.core.models import SiteConfig
from docscraper.discover.normalize import is_in_scope, normalize_url
from docscraper.discover.types import DiscoveredUrl, DiscovererResult
from docscraper.http.client import HttpClient


class NavCrawlDiscoverer:
    """BFS from ``site.start_urls`` over the in-scope navigation."""

    name = "nav_crawl"

    def __init__(
        self,
        max_pages: int = 500,
        render_client_factory: Any | None = None,
    ) -> None:
        self._max_pages = max_pages
        self._render_factory = render_client_factory

    async def discover(self, site: SiteConfig, http: HttpClient) -> DiscovererResult:
        result = DiscovererResult()
        scope = str(site.base_url).rstrip("/")
        seen: set[str] = set()
        queue: deque[str] = deque(normalize_url(str(u)) for u in site.start_urls)
        render: Any = None
        if site.needs_js and self._render_factory is not None:
            render = await self._render_factory()
            await render.__aenter__()

        effective_max = min(self._max_pages, site.max_pages)
        try:
            while queue and len(seen) < effective_max:
                url = queue.popleft()
                if url in seen or not is_in_scope(url, scope):
                    continue
                seen.add(url)
                html = await self._fetch_html(url, site, http, render)
                if html is None:
                    continue
                try:
                    from selectolax.lexbor import LexborHTMLParser

                    tree = LexborHTMLParser(html)
                except Exception as exc:
                    result.warnings.append(f"nav_crawl: parse {url} failed: {exc}")
                    continue
                for node in tree.css("a[href]"):
                    href = (node.attributes.get("href") or "").strip()
                    if (
                        not href
                        or href.startswith("#")
                        or href.startswith("javascript:")
                        or href.startswith("mailto:")
                    ):
                        continue
                    abs_url = normalize_url(href, base=url)
                    if not is_in_scope(abs_url, scope):
                        continue
                    if abs_url not in seen:
                        queue.append(abs_url)
                result.add(DiscoveredUrl(url=url, sources=(self.name,)))
        finally:
            if render is not None:
                await render.__aexit__(None, None, None)
        return result

    async def _fetch_html(
        self,
        url: str,
        site: SiteConfig,
        http: HttpClient,
        render: Any,
    ) -> str | None:
        if render is not None:
            try:
                r = await render.render(url)
            except Exception:
                return None
            if not r.ok:
                return None
            return str(r.html) if r.html is not None else None
        try:
            resp = await http.fetch(url)
        except Exception:
            return None
        if resp.status != 200 or resp.body is None:
            return None
        return resp.body.decode("utf-8", errors="replace")


__all__ = ["NavCrawlDiscoverer"]
