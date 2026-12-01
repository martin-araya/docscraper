"""Tests for the NavCrawlDiscoverer with a stubbed HttpClient."""

from __future__ import annotations

import pytest

from docscraper.core.models import SiteConfig
from docscraper.discover.nav_crawl import NavCrawlDiscoverer
from tests.unit.discover.conftest import _StubHttpClient, _StubResponse


def _site(start_urls: list[str] | None = None) -> SiteConfig:
    return SiteConfig(
        tech="t",
        name="T",
        base_url="https://example.com/",
        start_urls=start_urls or ["https://example.com/"],
    )


async def test_nav_crawl_follows_links_within_scope(stub_http) -> None:
    stub_http._responses["https://example.com/"] = _StubResponse(
        200,
        body=(
            '<html><body><a href="/about">About</a><a href="/docs/intro">Intro</a></body></html>'
        ),
    )
    stub_http._responses["https://example.com/about"] = _StubResponse(
        200, body="<html><body>about</body></html>"
    )
    stub_http._responses["https://example.com/docs/intro"] = _StubResponse(
        200, body="<html><body>intro</body></html>"
    )
    d = NavCrawlDiscoverer(max_pages=10)
    result = await d.discover(_site(), stub_http)
    assert set(result.urls) == {
        "https://example.com/",
        "https://example.com/about",
        "https://example.com/docs/intro",
    }
    assert all(du.sources == ("nav_crawl",) for du in result.urls.values())


async def test_nav_crawl_does_not_follow_out_of_scope(stub_http) -> None:
    stub_http._responses["https://example.com/"] = _StubResponse(
        200,
        body=(
            "<html><body>"
            '<a href="/about">About</a>'
            '<a href="https://other.com/page">Other</a>'
            "</body></html>"
        ),
    )
    stub_http._responses["https://example.com/about"] = _StubResponse(200, body="<html></html>")
    d = NavCrawlDiscoverer(max_pages=10)
    result = await d.discover(_site(), stub_http)
    assert set(result.urls) == {
        "https://example.com/",
        "https://example.com/about",
    }


async def test_nav_crawl_skips_anchor_javascript_mailto(stub_http) -> None:
    stub_http._responses["https://example.com/"] = _StubResponse(
        200,
        body=(
            "<html><body>"
            '<a href="#section">Section</a>'
            '<a href="javascript:void(0)">JS</a>'
            '<a href="mailto:a@b.c">Mail</a>'
            '<a href="/real">Real</a>'
            "</body></html>"
        ),
    )
    stub_http._responses["https://example.com/real"] = _StubResponse(200, body="<html></html>")
    d = NavCrawlDiscoverer(max_pages=10)
    result = await d.discover(_site(), stub_http)
    assert set(result.urls) == {
        "https://example.com/",
        "https://example.com/real",
    }


async def test_nav_crawl_respects_max_pages(stub_http) -> None:
    def _page(name: str) -> bytes:
        links = "".join(f'<a href="/{name}-{i}">L{i}</a>' for i in range(3))
        return f"<html><body>{links}</body></html>".encode()

    pages: dict[str, _StubResponse] = {
        "https://example.com/": _StubResponse(200, body=_page("p")),
        "https://example.com/p-0": _StubResponse(200, body=_page("q")),
        "https://example.com/p-1": _StubResponse(200, body=_page("r")),
        "https://example.com/p-2": _StubResponse(200, body=_page("s")),
        "https://example.com/q-0": _StubResponse(200, body="<html></html>"),
        "https://example.com/q-1": _StubResponse(200, body="<html></html>"),
        "https://example.com/q-2": _StubResponse(200, body="<html></html>"),
        "https://example.com/r-0": _StubResponse(200, body="<html></html>"),
        "https://example.com/r-1": _StubResponse(200, body="<html></html>"),
        "https://example.com/r-2": _StubResponse(200, body="<html></html>"),
        "https://example.com/s-0": _StubResponse(200, body="<html></html>"),
        "https://example.com/s-1": _StubResponse(200, body="<html></html>"),
        "https://example.com/s-2": _StubResponse(200, body="<html></html>"),
    }
    stub_http._responses = pages
    d = NavCrawlDiscoverer(max_pages=5)
    result = await d.discover(_site(), stub_http)
    assert len(result.urls) <= 5


async def test_nav_crawl_skips_non_200_pages(stub_http) -> None:
    stub_http._responses["https://example.com/"] = _StubResponse(
        200, body='<a href="/broken">Broken</a>'
    )
    stub_http._responses["https://example.com/broken"] = _StubResponse(404)
    d = NavCrawlDiscoverer(max_pages=10)
    result = await d.discover(_site(), stub_http)
    assert "https://example.com/" in result.urls
    assert "https://example.com/broken" not in result.urls
