"""Tests for the releases-API version resolver."""

from __future__ import annotations

import json

import pytest

from docscraper.core.models import SiteConfig, VersionSource
from docscraper.versions.releases_api import ReleasesApiVersionResolver, _first_tag
from tests.unit.versions.conftest import _StubHttp, _StubResponse


def _site(api_url: str | None = None) -> SiteConfig:
    overrides: dict[str, str | None] = {}
    if api_url is not None:
        overrides["releases_api_url"] = api_url
    return SiteConfig(tech="t", name="T", base_url="https://example.com/", **overrides)


async def test_extracts_tag_name_from_list() -> None:
    body = json.dumps(
        [
            {"tag_name": "v2.5.0", "name": "Release 2.5.0"},
            {"tag_name": "v2.4.0", "name": "Release 2.4.0"},
        ]
    )
    http = _StubHttp({"https://api.example.com/releases": _StubResponse(200, body=body)})
    r = ReleasesApiVersionResolver()
    result = await r.resolve(_site(api_url="https://api.example.com/releases"), http)
    assert result.version == "2.5.0"
    assert result.source == VersionSource.RELEASES_API
    assert result.candidates == ("2.5.0",)


async def test_extracts_from_single_object() -> None:
    body = json.dumps({"tag_name": "v1.0.0"})
    http = _StubHttp({"https://api.example.com/latest": _StubResponse(200, body=body)})
    r = ReleasesApiVersionResolver()
    result = await r.resolve(_site(api_url="https://api.example.com/latest"), http)
    assert result.version == "1.0.0"


async def test_falls_back_to_name_key() -> None:
    body = json.dumps([{"name": "v0.9.0", "tag_name": None}])
    http = _StubHttp({"https://api.example.com/r": _StubResponse(200, body=body)})
    r = ReleasesApiVersionResolver()
    result = await r.resolve(_site(api_url="https://api.example.com/r"), http)
    assert result.version == "0.9.0"


async def test_falls_back_to_version_key() -> None:
    body = json.dumps([{"version": "0.1.0"}])
    http = _StubHttp({"https://api.example.com/r": _StubResponse(200, body=body)})
    r = ReleasesApiVersionResolver()
    result = await r.resolve(_site(api_url="https://api.example.com/r"), http)
    assert result.version == "0.1.0"


async def test_returns_error_when_no_version_key() -> None:
    body = json.dumps([{"other": "value"}])
    http = _StubHttp({"https://api.example.com/r": _StubResponse(200, body=body)})
    r = ReleasesApiVersionResolver()
    result = await r.resolve(_site(api_url="https://api.example.com/r"), http)
    assert result.ok is False
    assert "no tag_name" in (result.error or "")


async def test_returns_error_when_empty_list() -> None:
    body = json.dumps([])
    http = _StubHttp({"https://api.example.com/r": _StubResponse(200, body=body)})
    r = ReleasesApiVersionResolver()
    result = await r.resolve(_site(api_url="https://api.example.com/r"), http)
    assert "no tag_name" in (result.error or "")


async def test_returns_error_when_invalid_json() -> None:
    http = _StubHttp({"https://api.example.com/r": _StubResponse(200, body="not-json{")})
    r = ReleasesApiVersionResolver()
    result = await r.resolve(_site(api_url="https://api.example.com/r"), http)
    assert "JSON parse" in (result.error or "")


async def test_returns_error_when_config_missing() -> None:
    r = ReleasesApiVersionResolver()
    result = await r.resolve(_site(), _StubHttp())
    assert "releases_api_url" in (result.error or "")


async def test_returns_error_when_status_not_200() -> None:
    http = _StubHttp({"https://api.example.com/r": _StubResponse(500)})
    r = ReleasesApiVersionResolver()
    result = await r.resolve(_site(api_url="https://api.example.com/r"), http)
    assert "500" in (result.error or "")


def test_first_tag_helper() -> None:
    assert _first_tag([{"tag_name": "v1.0.0"}]) == "1.0.0"
    assert _first_tag({"tag_name": "v1.0.0"}) == "1.0.0"
    assert _first_tag([]) is None
    assert _first_tag([{"foo": "bar"}]) is None
    assert _first_tag("not a dict") is None
    # Strips leading v
    assert _first_tag([{"tag_name": "v2.0.0-rc.1"}]) == "2.0.0-rc.1"
