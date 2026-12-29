"""Sitemap discoverer: GET ``/sitemap.xml`` (and friends), parse ``<urlset>``.

Handles these paths:

* ``/sitemap.xml`` (XML)
* ``/sitemap-index.xml`` / ``/sitemap_index.xml`` (XML index; children are fetched)
* ``/sitemap.xml.gz`` (pre-gzipped XML)

When a sitemap index is encountered, its child sitemaps are fetched
(recursively, one level) and only page URLs are kept.

The body is parsed with :mod:`xml.etree.ElementTree`. We do not pull
the sitemap namespace declaration into scope — we match tag names
suffix-by-``}localname`` to be robust against different declarations.
"""

from __future__ import annotations

import gzip
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

from docscraper.core.models import SiteConfig
from docscraper.discover.normalize import normalize_url
from docscraper.discover.types import DiscoveredUrl, DiscovererResult
from docscraper.http.client import HttpClient

_PATHS: tuple[str, ...] = (
    "/sitemap.xml",
    "/sitemap-index.xml",
    "/sitemap_index.xml",
    "/sitemap.xml.gz",
)

_MAX_INDEX_DEPTH = 2
_MAX_CHILD_SITEMAPS = 100


def _localname(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


class SitemapDiscoverer:
    """Parse a single sitemap (no index recursion in Fase 7)."""

    name = "sitemap"

    async def discover(self, site: SiteConfig, http: HttpClient) -> DiscovererResult:
        result = DiscovererResult()
        base = str(site.base_url).rstrip("/")

        parsed_base = urlsplit(base)
        root_base = f"{parsed_base.scheme}://{parsed_base.netloc}"
        bases = [base]
        if root_base != base:
            bases.append(root_base)

        found_any = False
        fetched: set[str] = set()
        for b in bases:
            for path in _PATHS:
                url = b + path
                if url in fetched:
                    continue
                fetched.add(url)
                try:
                    resp = await http.fetch(url)
                except Exception as exc:
                    result.warnings.append(f"sitemap: GET {url} failed: {exc}")
                    continue
                if resp.status != 200 or resp.body is None:
                    result.warnings.append(f"sitemap: {url} missing or non-200")
                    continue
                body = self._decompress(resp.body, path, resp, url, result)
                if body is None:
                    continue
                stripped = body.lstrip()
                if stripped.startswith(b"<!DOCTYPE html") or stripped.startswith(b"<html"):
                    continue
                children = self._parse(body, result)
                for child in children[:_MAX_CHILD_SITEMAPS]:
                    await self._fetch_child(child, result, http, fetched, depth=1)
                if result.urls:
                    found_any = True
            if found_any:
                break
        return result

    def _decompress(
        self, raw: bytes, path: str, resp: object, url: str, result: DiscovererResult
    ) -> bytes | None:
        body = raw
        # Pre-gzipped sitemap file: when the file ends in ``.gz`` and the
        # response is not transport-encoded as gzip (because it is
        # already-compressed bytes), we decompress it ourselves.
        if path.endswith(".gz") and getattr(resp, "content_encoding", None) != "gzip":
            if not body.startswith(b"\x1f\x8b"):
                # Not actual gzip bytes (e.g. SPA fallback returning HTML 200)
                return None
            try:
                body = gzip.decompress(body)
            except (OSError, EOFError) as exc:
                result.warnings.append(f"sitemap: {url} gzip decode failed: {exc}")
                return None
        return body

    async def _fetch_child(
        self,
        child_url: str,
        out: DiscovererResult,
        http: HttpClient,
        fetched: set[str],
        depth: int,
    ) -> None:
        if depth > _MAX_INDEX_DEPTH or child_url in fetched:
            return
        fetched.add(child_url)
        try:
            resp = await http.fetch(child_url)
        except Exception as exc:
            out.warnings.append(f"sitemap: GET {child_url} failed: {exc}")
            return
        if resp.status != 200 or resp.body is None:
            out.warnings.append(f"sitemap: {child_url} missing or non-200")
            return
        body = self._decompress(resp.body, urlsplit(child_url).path, resp, child_url, out)
        if body is None:
            return
        stripped = body.lstrip()
        if stripped.startswith(b"<!DOCTYPE html") or stripped.startswith(b"<html"):
            return
        children = self._parse(body, out)
        for grandchild in children[:_MAX_CHILD_SITEMAPS]:
            await self._fetch_child(grandchild, out, http, fetched, depth + 1)

    def _parse(self, body: bytes, out: DiscovererResult) -> list[str]:
        try:
            root = ET.fromstring(body)
        except ET.ParseError as exc:
            out.warnings.append(f"sitemap: XML parse error: {exc}")
            return []
        root_name = _localname(root.tag)
        child_sitemaps: list[str] = []
        for node in root.iter():
            name = _localname(node.tag)
            if name not in ("url", "sitemap"):
                continue
            loc: str | None = None
            lastmod: str | None = None
            priority: float | None = None
            for child in node:
                cname = _localname(child.tag)
                if cname == "loc" and child.text:
                    loc = child.text.strip()
                elif cname == "lastmod" and child.text:
                    lastmod = child.text.strip()
                elif cname == "priority" and child.text:
                    try:
                        priority = float(child.text.strip())
                    except ValueError:
                        priority = None
            if not loc:
                continue
            if name == "sitemap" or root_name == "sitemapindex":
                child_sitemaps.append(normalize_url(loc, base=None))
                continue
            out.add(
                DiscoveredUrl(
                    url=normalize_url(loc),
                    sources=("sitemap",),
                    lastmod=lastmod,
                    priority=priority,
                )
            )
        return child_sitemaps


__all__ = ["SitemapDiscoverer"]
