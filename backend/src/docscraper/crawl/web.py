"""Scan any website into one Markdown file.

Unlike ``crawl-links``, which knows about documentation sites, this follows
the links of whatever site it is given. Pages are converted in a temporary
folder that disappears; only the final file is written.
"""

from __future__ import annotations

import asyncio
import os
import re
import tempfile
import time
import zlib
from collections import deque
from collections.abc import Callable
from dataclasses import dataclass, field, replace
from datetime import date
from pathlib import Path
from typing import TYPE_CHECKING
from urllib.parse import urldefrag, urljoin, urlsplit

import httpx

from docscraper.core.errors import DocscraperError
from docscraper.core.models import SiteConfig
from docscraper.crawl.plan import CrawlPlan, PlannedPage
from docscraper.crawl.recorder import PageOutcome
from docscraper.crawl.single_file import ScannedPage, build_single_markdown, page_key
from docscraper.discover.sitemap import SitemapDiscoverer
from docscraper.extract.common import DEFAULT_REMOVE_SELECTORS
from docscraper.extract.generic import GenericAdapter
from docscraper.extract.types import ExtractedPage
from docscraper.http.client import FetchResult, HttpClient

if TYPE_CHECKING:
    from selectolax.lexbor import LexborNode

    from docscraper.core.config import Settings

WEB_FOLDER = "web"
"""Folder inside the output directory that holds one file per site."""

MAX_PAGES = 2000

_THIN_PAGE = 300
_SITEMAP_SECONDS = 15

_NOT_A_PAGE = re.compile(
    r"\.(?:pdf|zip|gz|tgz|bz2|xz|7z|rar|tar|dmg|pkg|exe|msi|deb|rpm|apk|iso|jar|whl"
    r"|png|jpe?g|gif|svg|webp|avif|ico|bmp|tiff?|mp[34]|m4[av]|webm|mov|avi|ogg|wav"
    r"|css|js|mjs|map|json|xml|rss|atom|txt|csv|ya?ml|md|woff2?|ttf|otf|eot"
    r"|docx?|xlsx?|pptx?|epub)$",
    re.IGNORECASE,
)
_FILE_NAME = re.compile(r"[^/]+\.[A-Za-z]\w{1,4}$")


class WebScanError(Exception):
    """The scan cannot start. The message is meant for the user."""


@dataclass
class SitePages:
    """What a site offers, in reading order."""

    seed_url: str
    urls: list[str]
    truncated: bool = False
    robots_skipped: int = 0
    needs_js: bool = False
    """The first page is drawn by JavaScript."""
    fetched: dict[str, FetchResult] = field(default_factory=dict)
    """Pages already downloaded while looking for links (zlib bodies)."""


@dataclass(frozen=True)
class WebScanResult:
    path: Path | None
    pages: int
    duplicates: list[tuple[str, str]]
    failed: list[tuple[str, str]]
    seconds: float
    thin: bool = False
    """Hardly any text came out."""


def _is_html(response: FetchResult) -> bool:
    kind = (response.content_type or "text/html").partition(";")[0].strip().lower()
    return kind in {"text/html", "application/xhtml+xml"}


def _text_length(node: LexborNode | None) -> int:
    return len(" ".join((node.text() or "").split())) if node is not None else 0


class _AnyPageAdapter(GenericAdapter):
    """Extraction for pages that do not mark where their content is.

    The generic adapter turns those into plain text, which loses titles,
    links, lists and tables, and keeps only the first entry of a page made
    of several ``<article>``. Here the whole body is kept in both cases,
    minus menus, footers and the like.
    """

    def __init__(self) -> None:
        # Outside documentation, "edit" in a link means nothing.
        cruft = [s for s in DEFAULT_REMOVE_SELECTORS if "edit" not in s]
        super().__init__(custom_remove_selectors=(*cruft, "script", "style", "template"))

    async def extract(self, html: str, url: str) -> ExtractedPage:
        from selectolax.lexbor import LexborHTMLParser

        page = await super().extract(html, url)
        strategy = page.metadata.get("strategy")
        selector = str(page.metadata.get("selector") or "")
        if strategy not in {"trafilatura", "heuristic"} or selector in {"main", "[role='main']"}:
            return page
        tree = LexborHTMLParser(html)
        title = tree.css_first("title")
        for cruft in self._remove_selectors:
            for node in tree.css(cruft):
                if node.tag not in {"body", "html"}:
                    node.decompose()
        body = tree.body
        if body is None or not body.html:
            return page
        found = _text_length(body)
        if found < 20:
            return page
        if strategy == "heuristic":
            whole = len(tree.css(selector)) == 1
            if whole and _text_length(LexborHTMLParser(page.content).body) * 2 >= found:
                return page
        return replace(
            page,
            title=(title.text().strip() if title is not None else "") or page.title,
            content=body.html,
            metadata={"adapter": "generic", "strategy": "body"},
        )


class _PageClient(HttpClient):
    """Client for the conversion: reuses downloads and notes redirects."""

    def __init__(self, base: HttpClient, fetched: dict[str, FetchResult]) -> None:
        super().__init__(base._config)
        self._fetched = fetched
        self.final_urls: dict[str, str] = {}

    async def fetch(
        self,
        url: str,
        *,
        headers: dict[str, str] | None = None,
        timeout_s: float | None = None,
    ) -> FetchResult:
        known = self._fetched.pop(url, None)
        if known is not None:
            response = replace(known, body=zlib.decompress(known.body or b""))
        else:
            response = await super().fetch(url, headers=headers, timeout_s=timeout_s)
            if response.ok and not _is_html(response):
                raise WebScanError(f"no es una página web ({response.content_type})")
        self.final_urls[url] = response.final_url
        return response


def _http_client(settings: Settings, concurrency: int) -> HttpClient:
    return HttpClient.from_settings(
        settings.model_copy(
            update={
                "crawl_delay_default_seconds": 0.0,
                "http_concurrent_per_host": max(concurrency, settings.http_concurrent_per_host),
            }
        )
    )


def _scope(url: str) -> tuple[str, str]:
    """Host and folder a scan of ``url`` stays in."""
    parts = urlsplit(url)
    path = _FILE_NAME.sub("", parts.path).rstrip("/")
    return parts.netloc.lower().removeprefix("www."), path


def _in_scope(url: str, scope: tuple[str, str]) -> bool:
    parts = urlsplit(url)
    host, folder = scope
    return (
        parts.scheme in {"http", "https"}
        and parts.netloc.lower().removeprefix("www.") == host
        and (parts.path.rstrip("/") == folder or parts.path.startswith(folder + "/"))
        and not _NOT_A_PAGE.search(parts.path)
    )


def _links(response: FetchResult) -> list[str]:
    from selectolax.lexbor import LexborHTMLParser

    found: list[str] = []
    for node in LexborHTMLParser((response.body or b"").decode("utf-8", "replace")).css("a[href]"):
        href = (node.attributes.get("href") or "").strip()
        try:
            url = urldefrag(urljoin(response.final_url, href)).url
            urlsplit(url).port  # noqa: B018 - raises on a malformed address
        except ValueError:
            continue
        found.append(url)
    return found


async def _sitemap(url: str, folder: str, http: HttpClient) -> list[str]:
    """Pages in the sitemap; none if it takes too long.

    The sitemap of a huge site is split in hundreds of files with millions
    of pages, which says little about the part someone wants to scan.
    """
    origin = urlsplit(url)
    site = SiteConfig(
        tech=WEB_FOLDER,
        name=WEB_FOLDER,
        base_url=f"{origin.scheme}://{origin.netloc}{folder}",  # type: ignore[arg-type]
    )
    try:
        async with asyncio.timeout(_SITEMAP_SECONDS):
            return list((await SitemapDiscoverer().discover(site, http)).urls)
    except TimeoutError:
        return []


async def find_pages(
    seed_url: str,
    settings: Settings,
    *,
    only_page: bool = False,
    limit: int | None = None,
    concurrency: int = 4,
    on_progress: Callable[[int], None] | None = None,
) -> SitePages:
    """List the pages under ``seed_url``.

    A sitemap is taken as the full list. Without one, links are followed
    page by page. Raises :class:`WebScanError` if the first page fails.
    """
    async with _http_client(settings, concurrency) as http:
        try:
            first = await http.fetch(seed_url)
        except (DocscraperError, httpx.InvalidURL) as exc:
            raise WebScanError(f"No se pudo abrir {seed_url}: {exc}") from exc
        if not _is_html(first):
            raise WebScanError(f"{seed_url} no es una página web ({first.content_type}).")

        site = SitePages(seed_url=seed_url, urls=[], needs_js=http.needs_js(seed_url, first.body))

        def keep(url: str, response: FetchResult) -> None:
            body = zlib.compress(response.body or b"", 1)
            site.fetched[url] = replace(response, body=body)

        keep(seed_url, first)
        if only_page:
            site.urls = [seed_url]
            return site

        # A site may answer from another host (example.com -> www.example.org).
        scope = (_scope(first.final_url)[0], _scope(seed_url)[1])
        cap = min(limit or MAX_PAGES, MAX_PAGES)
        seen = {page_key(seed_url), page_key(first.final_url)}

        def new_urls(candidates: list[str]) -> list[str]:
            fresh: list[str] = []
            for url in candidates:
                key = page_key(url)
                if key in seen or not _in_scope(url, scope):
                    continue
                seen.add(key)
                if http.allowed_by_robots(url):
                    fresh.append(url)
                else:
                    site.robots_skipped += 1
            return fresh

        links = _links(first)
        if sum(_in_scope(url, scope) for url in links) <= 1 and site.needs_js:
            # The menu is drawn by JavaScript: ask a browser, if there is one.
            from docscraper.discover.associated import _extract_seed_page_links

            links += await _extract_seed_page_links(seed_url, http)

        listed = [
            url for url in await _sitemap(first.final_url, scope[1], http) if _in_scope(url, scope)
        ]
        follow = len(listed) <= 1
        site.urls = [seed_url]
        queue = deque(new_urls(links))
        while queue and len(site.urls) < cap:
            room = min(concurrency, cap - len(site.urls))
            batch = [queue.popleft() for _ in range(min(room, len(queue)))]
            answers = await asyncio.gather(
                *(http.fetch(url) for url in batch), return_exceptions=True
            )
            for url, response in zip(batch, answers, strict=True):
                # A page that failed is tried again, and reported, later on.
                if not isinstance(response, BaseException):
                    final = page_key(response.final_url)
                    if final != page_key(url) and final in seen:
                        continue  # redirects to a page we already have
                    if not _is_html(response) or not _in_scope(response.final_url, scope):
                        continue
                    seen.add(final)
                    keep(url, response)
                    if follow:
                        queue.extend(new_urls(_links(response)))
                site.urls.append(url)
            if on_progress is not None:
                on_progress(len(site.urls))
        rest = [*queue, *new_urls(listed)]
        room = cap - len(site.urls)
        site.urls += rest[:room]
        site.truncated = len(rest) > room
        return site


def _write_atomically(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    draft = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    try:
        draft.write_text(text, encoding="utf-8")
        draft.replace(path)
    finally:
        draft.unlink(missing_ok=True)


async def scan_to_file(
    site: SitePages,
    target: Path,
    settings: Settings,
    *,
    concurrency: int = 4,
    log_path: Path | None = None,
    on_page: Callable[[PageOutcome], None] | None = None,
) -> WebScanResult:
    """Convert the pages of ``site`` and write them all to ``target``.

    ``target`` is replaced at the very end, so a scan that is cancelled or
    fails leaves the previous file as it was.
    """
    from docscraper.crawl.runner import execute_crawl_plan

    started = time.perf_counter()
    config = GenericAdapter().find_matching_site_config(site.seed_url)
    plan = CrawlPlan(
        seed_url=site.seed_url,
        root_folder_name=WEB_FOLDER,
        discovery_strategy="web",
        concurrency=concurrency,
        pages=[
            PlannedPage(url=url, relative_path="", target_file=f"{number:05}.md", section="")
            for number, url in enumerate(site.urls, start=1)
        ],
    )
    titles: dict[str, str | None] = {}

    def page_done(outcome: PageOutcome) -> None:
        titles[outcome.url] = outcome.title
        if on_page is not None:
            # The page has no file of its own once the scan ends.
            on_page(replace(outcome, target_file=None))

    with tempfile.TemporaryDirectory(prefix="docscraper-web-") as scratch:
        client = _PageClient(_http_client(settings, concurrency), site.fetched)
        async with client:
            result = await execute_crawl_plan(
                plan,
                Path(scratch),
                config.tech if config is not None else None,
                mermaid_tables=False,
                client=client,
                settings=settings,
                log_path=log_path,
                on_page=page_done,
                fallback_adapter=_AnyPageAdapter(),
            )
        aliases: dict[str, list[str]] = {}
        for url, canonical in result.duplicate_urls:
            aliases.setdefault(canonical, []).append(url)
        pages = []
        for planned in plan.pages:
            file = Path(scratch) / WEB_FOLDER / planned.target_file
            if file.is_file():
                pages.append(
                    ScannedPage(
                        url=planned.url,
                        base_url=client.final_urls.get(planned.url, ""),
                        title=titles.get(planned.url),
                        markdown=file.read_text(encoding="utf-8"),
                        aliases=tuple(aliases.get(planned.url, ())),
                    )
                )
    if pages:
        _write_atomically(
            target,
            build_single_markdown(
                seed_url=site.seed_url,
                pages=pages,
                missing=result.failed_urls,
                scanned_on=date.today(),
            ),
        )
    return WebScanResult(
        path=target if pages else None,
        pages=len(pages),
        duplicates=result.duplicate_urls,
        failed=result.failed_urls,
        seconds=time.perf_counter() - started,
        thin=sum(len(page.markdown) for page in pages) < _THIN_PAGE * len(pages),
    )


__all__ = [
    "MAX_PAGES",
    "WEB_FOLDER",
    "SitePages",
    "WebScanError",
    "WebScanResult",
    "find_pages",
    "scan_to_file",
]
