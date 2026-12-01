"""Tests for the meta-tag version resolver."""

from __future__ import annotations

import pytest

from docscraper.core.models import SiteConfig, VersionSource
from docscraper.versions.meta import MetaVersionResolver
from tests.unit.versions.conftest import _StubHttp, _StubResponse


def _site() -> SiteConfig:
    return SiteConfig(tech="t", name="T", base_url="https://example.com/")


async def test_extracts_name_version() -> None:
    body = '<html><head><meta name="version" content="2.5.0"></head></html>'
    http = _StubHttp(
        {"https://example.com/": _StubResponse(200, body=body, url="https://example.com/")}
    )
    r = MetaVersionResolver()
    result = await r.resolve(_site(), http)
    assert result.ok
    assert result.version == "2.5.0"
    assert result.source == VersionSource.META
    assert result.candidates == ("2.5.0",)
    assert result.final_url == "https://example.com/"


async def test_extracts_og_version() -> None:
    body = '<html><head><meta property="og:version" content="v3.1.4"></head></html>'
    http = _StubHttp({"https://example.com/": _StubResponse(200, body=body)})
    r = MetaVersionResolver()
    result = await r.resolve(_site(), http)
    assert result.version == "v3.1.4"
    assert result.source == VersionSource.META


async def test_extracts_release_meta() -> None:
    body = '<html><head><meta name="release" content="1.2.3-rc1"></head></html>'
    http = _StubHttp({"https://example.com/": _StubResponse(200, body=body)})
    r = MetaVersionResolver()
    result = await r.resolve(_site(), http)
    assert result.version == "1.2.3-rc1"


async def test_extracts_docspackage_version() -> None:
    body = '<html><head><meta name="docspackage:version" content="4.2.0"></head></html>'
    http = _StubHttp({"https://example.com/": _StubResponse(200, body=body)})
    r = MetaVersionResolver()
    result = await r.resolve(_site(), http)
    assert result.version == "4.2.0"


async def test_returns_error_when_no_meta() -> None:
    body = "<html><head><title>no version</title></head></html>"
    http = _StubHttp({"https://example.com/": _StubResponse(200, body=body)})
    r = MetaVersionResolver()
    result = await r.resolve(_site(), http)
    assert result.ok is False
    assert "no <meta" in (result.error or "")


async def test_returns_error_when_non_200() -> None:
    http = _StubHttp({"https://example.com/": _StubResponse(404)})
    r = MetaVersionResolver()
    result = await r.resolve(_site(), http)
    assert result.ok is False
    assert "404" in (result.error or "")


async def test_returns_error_when_fetch_fails() -> None:
    http = _StubHttp()  # no canned response → fetch raises
    r = MetaVersionResolver()
    result = await r.resolve(_site(), http)
    assert result.ok is False
    assert "fetch failed" in (result.error or "")
