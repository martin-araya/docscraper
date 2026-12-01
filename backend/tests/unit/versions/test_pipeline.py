"""Tests for the version resolver pipeline (factory + dispatch)."""

from __future__ import annotations

import asyncio

import pytest

from docscraper.core.models import SiteConfig, VersionSource
from docscraper.versions import (
    MetaVersionResolver,
    RedirectVersionResolver,
    ReleasesApiVersionResolver,
    SelectorVersionResolver,
    VersionResolver,
    get_resolver,
    list_resolvers,
    resolve_version,
)
from tests.unit.versions.conftest import _StubHttp, _StubResponse


def test_list_resolvers_includes_all_sources() -> None:
    sources = list_resolvers()
    assert VersionSource.META in sources
    assert VersionSource.REDIRECT in sources
    assert VersionSource.RELEASES_API in sources
    assert VersionSource.URL in sources  # maps to selector


def test_get_resolver_dispatches_to_correct_class() -> None:
    assert isinstance(get_resolver(VersionSource.META), MetaVersionResolver)
    assert isinstance(get_resolver(VersionSource.REDIRECT), RedirectVersionResolver)
    assert isinstance(get_resolver(VersionSource.RELEASES_API), ReleasesApiVersionResolver)
    assert isinstance(get_resolver(VersionSource.URL), SelectorVersionResolver)
    # The selector is a first-class resolver; verify it satisfies
    # the VersionResolver protocol.
    assert isinstance(SelectorVersionResolver(), VersionResolver)


def test_resolve_version_url_dispatches_to_selector() -> None:
    """VersionSource.URL runs the selector resolver (the default)."""
    body = '<html><body><ul><li><a href="/v1.0.0/">1.0.0</a></li></ul></body></html>'
    site = SiteConfig(
        tech="t",
        name="T",
        base_url="https://example.com/",
        version_source=VersionSource.URL,
        version_list_url="https://example.com/versions",
        version_selector="ul li a",
    )
    http = _StubHttp({"https://example.com/versions": _StubResponse(200, body=body)})
    result = asyncio.run(resolve_version(site, http))
    assert result.version == "1.0.0"


def test_get_resolver_unknown_raises() -> None:
    with pytest.raises(ValueError, match="unknown version source"):
        get_resolver("invalid")  # type: ignore[arg-type]


async def test_resolve_version_dispatches_meta() -> None:
    body = '<html><head><meta name="version" content="3.0.0"></head></html>'
    site = SiteConfig(
        tech="t",
        name="T",
        base_url="https://example.com/",
        version_source=VersionSource.META,
    )
    http = _StubHttp({"https://example.com/": _StubResponse(200, body=body)})
    result = await resolve_version(site, http)
    assert result.version == "3.0.0"
    assert result.source == VersionSource.META


async def test_resolve_version_dispatches_redirect() -> None:
    site = SiteConfig(
        tech="t",
        name="T",
        base_url="https://example.com/",
        version_source=VersionSource.REDIRECT,
    )
    http = _StubHttp(
        {"https://example.com/latest": _StubResponse(200, url="https://example.com/v2.0/")}
    )
    result = await resolve_version(site, http)
    assert result.version == "2.0"
    assert result.source == VersionSource.REDIRECT


def test_all_resolvers_satisfy_protocol() -> None:
    """Runtime-checkable protocol check on the four real resolvers."""
    for cls in (
        MetaVersionResolver,
        RedirectVersionResolver,
        ReleasesApiVersionResolver,
        SelectorVersionResolver,
    ):
        assert isinstance(cls(), VersionResolver)
