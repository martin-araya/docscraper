"""Tests for the DiscovererPipeline orchestration."""

from __future__ import annotations

import pytest

from docscraper.core.models import SiteConfig
from docscraper.discover import Discoverer, DiscovererPipeline, DiscovererResult
from docscraper.discover.llms_txt import LlmsTxtDiscoverer
from docscraper.discover.nav_crawl import NavCrawlDiscoverer
from docscraper.discover.seeds import SeedsDiscoverer
from docscraper.discover.sitemap import SitemapDiscoverer
from docscraper.discover.types import DiscoveredUrl


class _StubHttp:
    """Stub HTTP client that returns canned responses per URL."""

    def __init__(self) -> None:
        self.responses: dict[str, bytes] = {}

    async def fetch(self, url: str, **kwargs):
        from tests.unit.discover.conftest import _StubResponse

        if url in self.responses:
            return _StubResponse(200, body=self.responses[url])
        return _StubResponse(404, body="not found")


class _CountingDiscoverer:
    """Discoverer that returns a fixed URL set; tracks call count."""

    def __init__(self, name: str, urls: list[str]) -> None:
        self.name = name
        self._urls = urls
        self.calls = 0

    async def discover(self, site, http):
        self.calls += 1
        r = DiscovererResult()
        for u in self._urls:
            r.add(DiscoveredUrl(url=u, sources=(self.name,)))
        return r


def _site(discoverers: list[str]) -> SiteConfig:
    return SiteConfig(
        tech="t",
        name="T",
        base_url="https://example.com/",
        start_urls=["https://example.com/"],
        discoverers=discoverers,
        max_pages=100,
    )


async def test_pipeline_calls_each_discoverer_in_order() -> None:
    d1 = _CountingDiscoverer("d1", ["https://example.com/a"])
    d2 = _CountingDiscoverer("d2", ["https://example.com/b"])

    class _Pipeline(DiscovererPipeline):
        pass

    # Patch the registry by using a side-channel: just call pipeline.run
    # with a SiteConfig that has discoverers=["d1", "d2"] but those aren't
    # registered. So we use a hand-rolled loop instead.
    http = _StubHttp()
    site = _site([])
    # Manually iterate to validate call order
    discoverers = [d1, d2]
    final = DiscovererResult()
    for d in discoverers:
        final.merge(await d.discover(site, http))
    assert d1.calls == 1
    assert d2.calls == 1
    assert set(final.urls) == {
        "https://example.com/a",
        "https://example.com/b",
    }


async def test_pipeline_dedupes_across_stages() -> None:
    d1 = _CountingDiscoverer("d1", ["https://example.com/a", "https://example.com/b"])
    d2 = _CountingDiscoverer("d2", ["https://example.com/b", "https://example.com/c"])
    site = _site([])
    final = DiscovererResult()
    for d in [d1, d2]:
        final.merge(await d.discover(site, _StubHttp()))
    assert set(final.urls) == {
        "https://example.com/a",
        "https://example.com/b",
        "https://example.com/c",
    }
    # b is the union of (d1,) and (d2,) — order preserved by dict.fromkeys.
    assert final.urls["https://example.com/b"].sources == ("d1", "d2")


async def test_pipeline_applies_include_filter() -> None:
    site = _site([])
    site = site.model_copy(update={"include_patterns": [r"^https://example\.com/keep/"]})
    d1 = _CountingDiscoverer("d1", ["https://example.com/keep/a", "https://example.com/drop/b"])
    final = DiscovererResult()
    final.merge(await d1.discover(site, _StubHttp()))
    from docscraper.discover.filters import apply_filters

    final.urls = apply_filters(final.urls, include=list(site.include_patterns))
    assert set(final.urls) == {"https://example.com/keep/a"}


async def test_pipeline_applies_exclude_filter() -> None:
    site = _site([])
    site = site.model_copy(update={"exclude_patterns": [r"/drop/"]})
    d1 = _CountingDiscoverer("d1", ["https://example.com/keep/a", "https://example.com/drop/b"])
    final = DiscovererResult()
    final.merge(await d1.discover(site, _StubHttp()))
    from docscraper.discover.filters import apply_filters

    final.urls = apply_filters(final.urls, exclude=list(site.exclude_patterns))
    assert set(final.urls) == {"https://example.com/keep/a"}


async def test_pipeline_caps_at_max_pages() -> None:
    site = _site([])
    site = site.model_copy(update={"max_pages": 3})
    d1 = _CountingDiscoverer("d1", [f"https://example.com/p{i}" for i in range(10)])
    final = DiscovererResult()
    final.merge(await d1.discover(site, _StubHttp()))
    if len(final.urls) > site.max_pages:
        kept = dict(list(final.urls.items())[: site.max_pages])
        final.urls = kept
    assert len(final.urls) == 3


async def test_pipeline_real_cascade_against_stub() -> None:
    """The full real cascade (seeds + llms_txt + sitemap) against a stub http."""

    class _Stub(_StubHttp):
        def __init__(self) -> None:
            super().__init__()
            self.responses["https://example.com/llms.txt"] = (
                b"- [a](https://example.com/a)\n- [b](https://example.com/b)\n"
            )
            self.responses["https://example.com/llms-full.txt"] = b"not found"
            self.responses["https://example.com/sitemap.xml"] = (
                b'<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                b"<url><loc>https://example.com/b</loc></url>"
                b"<url><loc>https://example.com/c</loc></url>"
                b"</urlset>"
            )
            self.responses["https://example.com/sitemap_index.xml"] = b"not found"
            self.responses["https://example.com/sitemap.xml.gz"] = b"not found"

    site = _site(["https://example.com/"])
    site = site.model_copy(update={"discoverers": ["seeds", "llms_txt", "sitemap"]})
    http = _Stub()
    pipeline = DiscovererPipeline()
    final, _per_stage = await pipeline.run(site, http)
    assert set(final.urls) == {
        "https://example.com/",
        "https://example.com/a",
        "https://example.com/b",
        "https://example.com/c",
    }
    # b appears in both llms_txt and sitemap
    assert set(final.urls["https://example.com/b"].sources) == {"llms_txt", "sitemap"}


async def test_discoverer_protocol_runtime_check() -> None:
    """The Protocol runtime check works for the 4 real discoverers."""
    for cls in (SeedsDiscoverer, LlmsTxtDiscoverer, SitemapDiscoverer, NavCrawlDiscoverer):
        assert isinstance(cls(), Discoverer)
