"""Tests for the LlmsTxtDiscoverer with a stubbed HttpClient."""

from __future__ import annotations

import pytest

from docscraper.core.models import SiteConfig
from docscraper.discover.llms_txt import LlmsTxtDiscoverer
from tests.unit.discover.conftest import _StubHttpClient, _StubResponse


def _site() -> SiteConfig:
    return SiteConfig(
        tech="t",
        name="T",
        base_url="https://example.com/",
        start_urls=[],
    )


async def test_llms_txt_extracts_urls(stub_http) -> None:
    body = (
        "# llms\n"
        "- [Home](https://example.com/)\n"
        "- [About](https://example.com/about)\n"
        "- [Intro](https://example.com/docs/intro)\n"
    )
    stub_http._responses["https://example.com/llms.txt"] = _StubResponse(200, body=body)
    stub_http._responses["https://example.com/llms-full.txt"] = _StubResponse(404, body="not found")
    d = LlmsTxtDiscoverer()
    result = await d.discover(_site(), stub_http)
    assert set(result.urls) == {
        "https://example.com/",
        "https://example.com/about",
        "https://example.com/docs/intro",
    }
    assert all(du.sources == ("llms_txt",) for du in result.urls.values())
    # 404 produces a warning
    assert any("llms-full.txt" in w for w in result.warnings)


async def test_llms_txt_strips_trailing_punctuation(stub_http) -> None:
    body = (
        "# llms\n"
        "- [A](https://example.com/a.)\n"
        "- [B](https://example.com/b,)\n"
        "- [C](https://example.com/c;)\n"
        "- [D](https://example.com/d!)\n"
        "- [E](https://example.com/e?)\n"
    )
    stub_http._responses["https://example.com/llms.txt"] = _StubResponse(200, body=body)
    stub_http._responses["https://example.com/llms-full.txt"] = _StubResponse(404)
    d = LlmsTxtDiscoverer()
    result = await d.discover(_site(), stub_http)
    assert set(result.urls) == {
        "https://example.com/a",
        "https://example.com/b",
        "https://example.com/c",
        "https://example.com/d",
        "https://example.com/e",
    }


async def test_llms_txt_unbalanced_paren(stub_http) -> None:
    # Trailing ")" with no matching "(" → strip.
    body = "see https://example.com/page)\n"
    stub_http._responses["https://example.com/llms.txt"] = _StubResponse(200, body=body)
    stub_http._responses["https://example.com/llms-full.txt"] = _StubResponse(404)
    d = LlmsTxtDiscoverer()
    result = await d.discover(_site(), stub_http)
    assert "https://example.com/page" in result.urls


async def test_llms_txt_records_404_as_warning(stub_http) -> None:
    stub_http._responses["https://example.com/llms.txt"] = _StubResponse(404)
    stub_http._responses["https://example.com/llms-full.txt"] = _StubResponse(404)
    d = LlmsTxtDiscoverer()
    result = await d.discover(_site(), stub_http)
    assert result.urls == {}
    assert len(result.warnings) == 2


async def test_llms_txt_records_5xx_as_warning(stub_http) -> None:
    stub_http._responses["https://example.com/llms.txt"] = _StubResponse(503)
    stub_http._responses["https://example.com/llms-full.txt"] = _StubResponse(503)
    d = LlmsTxtDiscoverer()
    result = await d.discover(_site(), stub_http)
    assert result.urls == {}
    assert len(result.warnings) == 2


async def test_llms_txt_records_get_failures(stub_http) -> None:
    # No canned responses → fetch raises.
    d = LlmsTxtDiscoverer()
    result = await d.discover(_site(), stub_http)
    assert result.urls == {}
    assert any("failed" in w for w in result.warnings)
