"""Tests for the SitemapDiscoverer."""

from __future__ import annotations

import gzip

import pytest

from docscraper.core.models import SiteConfig
from docscraper.discover.sitemap import SitemapDiscoverer
from tests.unit.discover.conftest import _StubHttpClient, _StubResponse


def _site() -> SiteConfig:
    return SiteConfig(
        tech="t",
        name="T",
        base_url="https://example.com/",
        start_urls=[],
    )


URLSET = (
    '<?xml version="1.0" encoding="UTF-8"?>'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    "<url><loc>https://example.com/</loc><priority>0.8</priority></url>"
    "<url><loc>https://example.com/about</loc>"
    "<lastmod>2024-01-01</lastmod></url>"
    "</urlset>"
)


async def test_sitemap_parses_urlset(stub_http) -> None:
    stub_http._responses["https://example.com/sitemap.xml"] = _StubResponse(200, body=URLSET)
    stub_http._responses["https://example.com/sitemap_index.xml"] = _StubResponse(404)
    stub_http._responses["https://example.com/sitemap.xml.gz"] = _StubResponse(404)
    d = SitemapDiscoverer()
    result = await d.discover(_site(), stub_http)
    assert "https://example.com/" in result.urls
    assert "https://example.com/about" in result.urls
    assert result.urls["https://example.com/"].priority == 0.8
    assert result.urls["https://example.com/about"].lastmod == "2024-01-01"
    assert all(du.sources == ("sitemap",) for du in result.urls.values())


async def test_sitemap_decompresses_gzipped_xml(stub_http) -> None:
    gz_body = gzip.compress(URLSET.encode("utf-8"))
    stub_http._responses["https://example.com/sitemap.xml"] = _StubResponse(404)
    stub_http._responses["https://example.com/sitemap_index.xml"] = _StubResponse(404)
    stub_http._responses["https://example.com/sitemap.xml.gz"] = _StubResponse(200, body=gz_body)
    d = SitemapDiscoverer()
    result = await d.discover(_site(), stub_http)
    assert "https://example.com/" in result.urls


async def test_sitemap_handles_404_quietly(stub_http) -> None:
    for path in (
        "/sitemap.xml",
        "/sitemap-index.xml",
        "/sitemap_index.xml",
        "/sitemap.xml.gz",
    ):
        stub_http._responses[f"https://example.com{path}"] = _StubResponse(404)
    d = SitemapDiscoverer()
    result = await d.discover(_site(), stub_http)
    assert result.urls == {}
    assert len(result.warnings) == 4


async def test_sitemap_records_parse_errors(stub_http) -> None:
    stub_http._responses["https://example.com/sitemap.xml"] = _StubResponse(200, body="<not-xml")
    stub_http._responses["https://example.com/sitemap_index.xml"] = _StubResponse(404)
    stub_http._responses["https://example.com/sitemap.xml.gz"] = _StubResponse(404)
    d = SitemapDiscoverer()
    result = await d.discover(_site(), stub_http)
    assert result.urls == {}
    assert any("parse" in w.lower() for w in result.warnings)


async def test_sitemap_handles_sitemap_index_basic(stub_http) -> None:
    body = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        "<sitemap><loc>https://example.com/sub.xml</loc></sitemap>"
        "</sitemapindex>"
    )
    stub_http._responses["https://example.com/sitemap.xml"] = _StubResponse(404)
    stub_http._responses["https://example.com/sitemap_index.xml"] = _StubResponse(200, body=body)
    stub_http._responses["https://example.com/sitemap.xml.gz"] = _StubResponse(404)
    stub_http._responses["https://example.com/sub.xml"] = _StubResponse(200, body=URLSET)
    d = SitemapDiscoverer()
    result = await d.discover(_site(), stub_http)
    assert "https://example.com/sub.xml" not in result.urls
    assert "https://example.com/" in result.urls
    assert "https://example.com/about" in result.urls


async def test_sitemap_follows_hyphenated_sitemap_index(stub_http) -> None:
    index = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        "<sitemap><loc>https://example.com/sitemap-0.xml</loc></sitemap>"
        "</sitemapindex>"
    )
    stub_http._responses["https://example.com/sitemap.xml"] = _StubResponse(404)
    stub_http._responses["https://example.com/sitemap-index.xml"] = _StubResponse(200, body=index)
    stub_http._responses["https://example.com/sitemap-0.xml"] = _StubResponse(200, body=URLSET)
    d = SitemapDiscoverer()
    result = await d.discover(_site(), stub_http)
    assert "https://example.com/" in result.urls
    assert "https://example.com/about" in result.urls
