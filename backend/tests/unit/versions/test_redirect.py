"""Tests for the redirect-based version resolver."""

from __future__ import annotations

import pytest

from docscraper.core.models import SiteConfig, VersionSource
from docscraper.versions.redirect import (
    RedirectVersionResolver,
    _parse_version_from_path,
)
from tests.unit.versions.conftest import _StubHttp, _StubResponse


def _site(alias_path: str | None = None) -> SiteConfig:
    overrides: dict[str, str | None] = {}
    if alias_path is not None:
        overrides["version_alias_path"] = alias_path
    return SiteConfig(tech="t", name="T", base_url="https://example.com/", **overrides)


async def test_parses_version_from_path() -> None:
    # /latest -> /v19.0/  (after redirect)
    http = _StubHttp(
        {"https://example.com/latest": _StubResponse(200, url="https://example.com/v19.0/")}
    )
    r = RedirectVersionResolver()
    result = await r.resolve(_site(), http)
    assert result.ok
    assert result.version == "19.0"
    assert result.source == VersionSource.REDIRECT
    assert result.final_url == "https://example.com/v19.0/"


async def test_uses_custom_alias_path() -> None:
    http = _StubHttp(
        {"https://example.com/stable": _StubResponse(200, url="https://example.com/v2.0/")}
    )
    r = RedirectVersionResolver()
    result = await r.resolve(_site(alias_path="stable"), http)
    assert result.version == "2.0"


async def test_default_alias_is_latest() -> None:
    http = _StubHttp(
        {"https://example.com/latest": _StubResponse(200, url="https://example.com/v1.2.3/")}
    )
    r = RedirectVersionResolver()
    result = await r.resolve(_site(), http)
    assert result.version == "1.2.3"
    # Confirms the default path was "latest"
    assert http.calls[0]["url"] == "https://example.com/latest"


async def test_returns_error_for_unparseable_path() -> None:
    http = _StubHttp(
        {"https://example.com/latest": _StubResponse(200, url="https://example.com/blog/")}
    )
    r = RedirectVersionResolver()
    result = await r.resolve(_site(), http)
    assert result.ok is False
    assert "cannot parse" in (result.error or "")


async def test_returns_error_when_fetch_fails() -> None:
    http = _StubHttp()  # no canned response
    r = RedirectVersionResolver()
    result = await r.resolve(_site(), http)
    assert result.ok is False
    assert "fetch failed" in (result.error or "")


def test_parse_version_helper_strips_prefix_and_suffix() -> None:
    assert _parse_version_from_path("https://example.com/v19.0/") == "19.0"
    assert _parse_version_from_path("https://example.com/2.5.0") == "2.5.0"
    assert _parse_version_from_path("https://example.com/v1.2.3-rc1/") == "1.2.3"
    assert _parse_version_from_path("https://example.com/blog/") is None
    assert _parse_version_from_path("https://example.com/") is None
