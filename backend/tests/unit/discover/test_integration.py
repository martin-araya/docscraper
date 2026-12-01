"""End-to-end integration test for the discover pipeline against the bench server.

The static_site fixture provides a tiny self-contained site that exposes
``/llms.txt``, ``/sitemap.xml``, ``/robots.txt`` and three HTML pages
linked together. The test builds a ``SiteConfig`` pointing at the
server's base URL and verifies the full pipeline.
"""

from __future__ import annotations

import asyncio
import contextlib
import json
import sys
import tempfile
from pathlib import Path
from typing import Any

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from bench.fixtures.build import build_static_site
from bench.server import local_http_server

from docscraper.core.models import SiteConfig
from docscraper.discover import Discoverer, DiscovererPipeline
from docscraper.discover.pipeline import get_discoverer
from docscraper.http import HttpClient
from docscraper.http.config import HttpConfig


def _make_site(base_url: str) -> SiteConfig:
    return SiteConfig(
        tech="static_site",
        name="Static Site",
        base_url=base_url,
        start_urls=[base_url],
        discoverers=["seeds", "llms_txt", "sitemap", "nav_crawl"],
        max_pages=20,
    )


def _build_site(root: Path, base_url: str) -> None:
    """Re-write the static_site fixtures with the actual server URL.

    The ``build_static_site`` builder writes placeholders; here we
    regenerate the llms.txt and sitemap.xml to point at the live
    server URL so the discoverers can find them.
    """
    build_static_site(root)
    (root / "llms.txt").write_text(
        f"# llms\n- [Home]({base_url}/)\n"
        f"- [About]({base_url}/about.html)\n"
        f"- [Intro]({base_url}/docs/intro.html)\n"
    )
    (root / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"<url><loc>{base_url}/</loc></url>"
        f"<url><loc>{base_url}/about.html</loc></url>"
        f"<url><loc>{base_url}/docs/intro.html</loc></url>"
        f"</urlset>"
    )


def test_full_cascade_against_bench_server() -> None:
    """The real pipeline against the real bench server returns the 3 known URLs."""
    asyncio.run(_async_full_cascade())


async def _async_full_cascade() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        server_url: str
        with local_http_server(root) as server:
            _build_site(root, server.base_url)
            site = _make_site(server.base_url)
            from dataclasses import replace

            from docscraper.core.config import Settings

            http_config = replace(
                HttpConfig.from_settings(Settings()),
                bypass_robots_hosts=("127.0.0.1", "localhost"),
            )
            async with HttpClient(http_config) as http:
                pipeline = DiscovererPipeline()
                final, _per_stage = await pipeline.run(site, http)
            server_url = server.base_url
        assert set(final.urls) == {
            server_url + "/",
            server_url + "/about.html",
            server_url + "/docs/intro.html",
        }


def test_integration_discover_against_golden() -> None:
    """Compare the pipeline output against the golden static_site.json.

    The golden is a hand-curated expected set of URLs; the test fails if
    the pipeline produces something different.
    """
    golden_path = Path(__file__).resolve().parents[2] / "golden" / "static_site.json"
    if not golden_path.exists():
        pytest.skip(f"golden file not found: {golden_path}")
    golden = json.loads(golden_path.read_text(encoding="utf-8"))
    asyncio.run(_async_golden(golden))


async def _async_golden(golden: dict[str, Any]) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        server_url: str
        with local_http_server(root) as server:
            _build_site(root, server.base_url)
            site = _make_site(server.base_url)
            from dataclasses import replace

            from docscraper.core.config import Settings

            http_config = replace(
                HttpConfig.from_settings(Settings()),
                bypass_robots_hosts=("127.0.0.1", "localhost"),
            )
            async with HttpClient(http_config) as http:
                pipeline = DiscovererPipeline()
                final, _ = await pipeline.run(site, http)
            server_url = server.base_url
        expected_paths = set(golden["expected_set"])
        actual_normalized = {u.replace(server_url, "http://golden-host") for u in final.urls}
        assert actual_normalized == expected_paths, (
            f"golden mismatch:\n"
            f"  expected: {sorted(expected_paths)}\n"
            f"  actual:   {sorted(actual_normalized)}"
        )


def test_get_discoverer_filters_kwargs() -> None:
    """Pipeline keys (e.g. render_client_factory) only go to discoverers that accept them."""
    from docscraper.discover.nav_crawl import NavCrawlDiscoverer
    from docscraper.discover.seeds import SeedsDiscoverer

    sentinel = object()
    # SeedsDiscoverer takes no kwargs; render_client_factory must be ignored.
    s = get_discoverer("seeds", render_client_factory=sentinel)
    assert isinstance(s, SeedsDiscoverer)
    assert not hasattr(s, "_render_factory") or s._render_factory is None  # type: ignore[attr-defined]

    n = get_discoverer("nav_crawl", render_client_factory=sentinel)
    assert isinstance(n, NavCrawlDiscoverer)
    assert n._render_factory is sentinel  # type: ignore[attr-defined]


def test_discoverer_protocol_runtime_check() -> None:
    """All 4 real discoverers satisfy the runtime Protocol check."""
    from docscraper.discover.llms_txt import LlmsTxtDiscoverer
    from docscraper.discover.nav_crawl import NavCrawlDiscoverer
    from docscraper.discover.seeds import SeedsDiscoverer
    from docscraper.discover.sitemap import SitemapDiscoverer

    for cls in (SeedsDiscoverer, LlmsTxtDiscoverer, SitemapDiscoverer, NavCrawlDiscoverer):
        assert isinstance(cls(), Discoverer)
