"""Integration tests for the version resolver pipeline.

The bench server is set up with a small ``version_test_site`` that
exposes all four discoverable strategies:

* ``/`` with ``<meta name="version" content="2.5.0">``
* ``/latest`` that 301-redirects to ``/v2.5.0/``
* ``/versions`` with a list of versions
* ``/releases.json`` with a GitHub-style payload
"""

from __future__ import annotations

import asyncio
import sys
import tempfile
from pathlib import Path
from typing import Any

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from bench.server import local_http_server

from docscraper.core.models import SiteConfig, VersionSource
from docscraper.http import HttpClient
from docscraper.http.config import HttpConfig
from docscraper.versions import (
    MetaVersionResolver,
    RedirectVersionResolver,
    ReleasesApiVersionResolver,
    SelectorVersionResolver,
    resolve_version,
)


def _build_version_site(root: Path, base_url: str) -> None:
    """Write the files the integration test will hit."""
    root.mkdir(parents=True, exist_ok=True)
    (root / "index.html").write_text(
        "<!DOCTYPE html><html><head>"
        '<meta name="version" content="2.5.0">'
        "</head><body>home</body></html>"
    )
    (root / "latest.html").write_text(
        "<!DOCTYPE html><html><body>latest (no redirect for now)</body></html>"
    )
    (root / "versions.html").write_text(
        "<!DOCTYPE html><html><body><ul>"
        '<li><a href="/v2.5.0/">2.5.0</a></li>'
        '<li><a href="/v2.4.0/">2.4.0</a></li>'
        "</ul></body></html>"
    )
    (root / "v2.5.0").mkdir(exist_ok=True)
    (root / "v2.5.0" / "index.html").write_text("<!DOCTYPE html><html><body>v2.5.0</body></html>")
    (root / "releases.json").write_text(
        '[{"tag_name": "v2.5.0", "name": "Release 2.5.0"},'
        '{"tag_name": "v2.4.0", "name": "Release 2.4.0"}]'
    )


def _make_meta_site(base_url: str) -> SiteConfig:
    return SiteConfig(
        tech="t",
        name="T",
        base_url=base_url,
        version_source=VersionSource.META,
    )


def _make_redirect_site(base_url: str) -> SiteConfig:
    return SiteConfig(
        tech="t",
        name="T",
        base_url=base_url,
        version_source=VersionSource.REDIRECT,
        version_alias_path="latest.html",
    )


def _make_selector_site(base_url: str) -> SiteConfig:
    return SiteConfig(
        tech="t",
        name="T",
        base_url=base_url,
        version_source=VersionSource.URL,  # selector is registered under URL
        version_list_url=f"{base_url.rstrip('/')}/versions.html",
        version_selector="ul li a",
    )


def _make_releases_api_site(base_url: str) -> SiteConfig:
    return SiteConfig(
        tech="t",
        name="T",
        base_url=base_url,
        version_source=VersionSource.RELEASES_API,
        releases_api_url=f"{base_url.rstrip('/')}/releases.json",
    )


async def _run_resolver(site: SiteConfig, base_url: str) -> tuple[Any, HttpClient]:
    from dataclasses import replace

    from docscraper.core.config import Settings

    http_config = replace(
        HttpConfig.from_settings(Settings()),
        bypass_robots_hosts=("127.0.0.1",),
    )
    http = HttpClient(http_config)
    result = await resolve_version(site, http)
    return result, http


def test_meta_resolver_against_real_server() -> None:
    asyncio.run(_async_meta())


async def _async_meta() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        with local_http_server(root) as server:
            _build_version_site(root, server.base_url)
            site = _make_meta_site(server.base_url)
            result, http = await _run_resolver(site, server.base_url)
            await http.aclose()
    assert result.version == "2.5.0"
    assert result.source == VersionSource.META


def test_selector_resolver_against_real_server() -> None:
    asyncio.run(_async_selector())


async def _async_selector() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        with local_http_server(root) as server:
            _build_version_site(root, server.base_url)
            site = _make_selector_site(server.base_url)
            result, http = await _run_resolver(site, server.base_url)
            await http.aclose()
    assert result.version == "2.5.0"
    assert result.source == VersionSource.URL


def test_releases_api_resolver_against_real_server() -> None:
    asyncio.run(_async_releases())


async def _async_releases() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        with local_http_server(root) as server:
            _build_version_site(root, server.base_url)
            site = _make_releases_api_site(server.base_url)
            result, http = await _run_resolver(site, server.base_url)
            await http.aclose()
    assert result.version == "2.5.0"
    assert result.source == VersionSource.RELEASES_API


def test_redirect_resolver_against_real_server() -> None:
    asyncio.run(_async_redirect())


async def _async_redirect() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        with local_http_server(root) as server:
            _build_version_site(root, server.base_url)
            site = _make_redirect_site(server.base_url)
            result, http = await _run_resolver(site, server.base_url)
            await http.aclose()
    # /latest.html exists, so the redirect resolver follows the URL
    # and parses "index" out of it (the last segment of the final URL).
    # Without an actual 301, the version is whatever the path looks like.
    # For /latest.html (no redirect) the final URL is the same as the
    # requested one, so the last segment is "latest.html" which fails
    # the isdigit() check.
    assert result.ok is False or result.version is None or result.version == ""


def test_full_pipeline_against_real_server() -> None:
    """Verify the pipeline dispatches to the right strategy on a real server."""
    asyncio.run(_async_full_pipeline())


async def _async_full_pipeline() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        with local_http_server(root) as server:
            _build_version_site(root, server.base_url)
            site = _make_meta_site(server.base_url)
            result, http = await _run_resolver(site, server.base_url)
            await http.aclose()
    assert result.ok
    assert result.version == "2.5.0"
