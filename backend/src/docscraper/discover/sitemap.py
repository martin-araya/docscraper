"""Sitemap discoverer: GET ``/sitemap.xml`` (and friends), parse ``<urlset>``.

The first version supports a single sitemap (no ``<sitemapindex>``
recursion). The discoverer handles three paths:

* ``/sitemap.xml`` (XML)
* ``/sitemap_index.xml`` (XML index, treated as a single sitemap)
* ``/sitemap.xml.gz`` (pre-gzipped XML)

The body is parsed with :mod:`xml.etree.ElementTree`. We do not pull
the sitemap namespace declaration into scope — we match tag names
suffix-by-``}localname`` to be robust against different declarations.
"""

from __future__ import annotations

import gzip
from xml.etree import ElementTree as ET

from docscraper.core.models import SiteConfig
from docscraper.discover.normalize import normalize_url
from docscraper.discover.types import DiscoveredUrl, DiscovererResult
from docscraper.http.client import HttpClient

_PATHS: tuple[str, ...] = (
    "/sitemap.xml",
    "/sitemap_index.xml",
    "/sitemap.xml.gz",
)


def _localname(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


class SitemapDiscoverer:
    """Parse a single sitemap (no index recursion in Fase 7)."""

    name = "sitemap"

    async def discover(self, site: SiteConfig, http: HttpClient) -> DiscovererResult:
        result = DiscovererResult()
        base = str(site.base_url).rstrip("/")
        from urllib.parse import urlsplit

        parsed_base = urlsplit(base)
        root_base = f"{parsed_base.scheme}://{parsed_base.netloc}"
        bases = [base]
        if root_base != base:
            bases.append(root_base)

        found_any = False
        for b in bases:
            for path in _PATHS:
                url = b + path
                try:
                    resp = await http.fetch(url)
                except Exception as exc:
                    result.warnings.append(f"sitemap: GET {url} failed: {exc}")
                    continue
                if resp.status != 200 or resp.body is None:
                    result.warnings.append(f"sitemap: {url} missing or non-200")
                    continue
                body = resp.body
                # Pre-gzipped sitemap file: when the file ends in ``.gz`` and the
                # response is not transport-encoded as gzip (because it is
                # already-compressed bytes), we decompress it ourselves.
                if path.endswith(".gz") and resp.content_encoding != "gzip":
                    if not body.startswith(b"\x1f\x8b"):
                        # Not actual gzip bytes (e.g. SPA fallback returning HTML 200)
                        continue
                    try:
                        body = gzip.decompress(body)
                    except (OSError, EOFError) as exc:
                        result.warnings.append(f"sitemap: {url} gzip decode failed: {exc}")
                        continue
                stripped = body.lstrip()
                if stripped.startswith(b"<!DOCTYPE html") or stripped.startswith(b"<html"):
                    continue
                self._parse(body, result)
                if result.urls:
                    found_any = True
            if found_any:
                break
        return result

    def _parse(self, body: bytes, out: DiscovererResult) -> None:
        try:
            root = ET.fromstring(body)
        except ET.ParseError as exc:
            out.warnings.append(f"sitemap: XML parse error: {exc}")
            return
        # Walk the tree once; both ``<urlset>`` and ``<sitemapindex>``
        # share the same ``<loc>`` child for the URL. Only ``<url>``
        # carries ``<lastmod>`` / ``<priority>``.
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
            out.add(
                DiscoveredUrl(
                    url=normalize_url(loc),
                    sources=("sitemap",),
                    lastmod=lastmod,
                    priority=priority,
                )
            )


__all__ = ["SitemapDiscoverer"]
