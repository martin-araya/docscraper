"""Tests for the SeedsDiscoverer."""

from __future__ import annotations

import pytest

from docscraper.core.models import SiteConfig
from docscraper.discover.seeds import SeedsDiscoverer
from docscraper.discover.types import DiscoveredUrl


def _site(start_urls: list[str] | None = None) -> SiteConfig:
    return SiteConfig(
        tech="t",
        name="T",
        base_url="https://example.com/",
        start_urls=start_urls or [],
    )


async def test_seeds_returns_start_urls_normalized(stub_http) -> None:
    d = SeedsDiscoverer()
    site = _site(["https://example.com/", "HTTPS://EXAMPLE.COM/docs/", "https://example.com/blog/"])
    result = await d.discover(site, stub_http)
    assert set(result.urls) == {
        "https://example.com/",
        "https://example.com/docs",
        "https://example.com/blog",
    }
    for du in result.urls.values():
        assert du.sources == ("seeds",)
    assert stub_http.calls == []  # Seeds never makes HTTP calls
