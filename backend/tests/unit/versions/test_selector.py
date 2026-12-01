"""Tests for the CSS-selector + regex version resolver."""

from __future__ import annotations

import pytest

from docscraper.core.models import SiteConfig
from docscraper.versions.selector import SelectorVersionResolver, _parse_version
from tests.unit.versions.conftest import _StubHttp, _StubResponse


def _site(
    list_url: str | None = None,
    selector: str | None = None,
    regex: str | None = None,
) -> SiteConfig:
    overrides: dict[str, str | None] = {}
    if list_url is not None:
        overrides["version_list_url"] = list_url
    if selector is not None:
        overrides["version_selector"] = selector
    if regex is not None:
        overrides["version_regex"] = regex
    return SiteConfig(tech="t", name="T", base_url="https://example.com/", **overrides)


async def test_extracts_first_matching_version() -> None:
    body = (
        "<html><body><h2>Versions</h2>"
        '<ul><li><a href="/v2.5.0/">2.5.0</a></li>'
        '<li><a href="/v2.4.0/">2.4.0</a></li>'
        "</ul></body></html>"
    )
    http = _StubHttp({"https://example.com/versions": _StubResponse(200, body=body)})
    r = SelectorVersionResolver()
    result = await r.resolve(
        _site(
            list_url="https://example.com/versions",
            selector="ul li a",
        ),
        http,
    )
    assert result.version == "2.5.0"
    assert result.candidates == ("2.5.0",)


async def test_custom_regex() -> None:
    body = '<html><body><span class="v">v3.1.4-rc.2</span></body></html>'
    http = _StubHttp({"https://example.com/v": _StubResponse(200, body=body)})
    r = SelectorVersionResolver()
    result = await r.resolve(
        _site(
            list_url="https://example.com/v",
            selector="span.v",
            regex=r"v(\d+\.\d+\.\d+-\w+\.\d+)",
        ),
        http,
    )
    assert result.version == "3.1.4-rc.2"


async def test_returns_error_when_config_missing() -> None:
    r = SelectorVersionResolver()
    result = await r.resolve(_site(), _StubHttp())
    assert result.ok is False
    assert "version_list_url" in (result.error or "")


async def test_returns_error_when_no_match() -> None:
    body = "<html><body><p>nothing here</p></body></html>"
    http = _StubHttp({"https://example.com/v": _StubResponse(200, body=body)})
    r = SelectorVersionResolver()
    result = await r.resolve(
        _site(list_url="https://example.com/v", selector="a.b"),
        http,
    )
    assert result.ok is False
    assert "no element" in (result.error or "")


async def test_returns_error_when_fetch_fails() -> None:
    r = SelectorVersionResolver()
    result = await r.resolve(
        _site(list_url="https://example.com/v", selector="a"),
        _StubHttp(),
    )
    assert result.ok is False


def test_parse_version_truncates_to_three_parts() -> None:
    import re

    pat = re.compile(r"(\d+\.\d+(?:\.\d+)?)")
    assert _parse_version("1.2.3.4-extra", pat) == "1.2.3"
    assert _parse_version("1.2", pat) == "1.2"
    assert _parse_version("nope", pat) is None
