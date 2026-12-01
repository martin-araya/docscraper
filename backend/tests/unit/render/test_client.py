"""Tests for RenderClient with a stub Page."""

from __future__ import annotations

import asyncio
from datetime import datetime, timezone

import pytest

from docscraper.render.client import RenderClient, RenderResult
from docscraper.render.config import RenderConfig
from docscraper.render.pool import BrowserPool
from tests.unit.render.conftest import _StubPage


class _StubPool(BrowserPool):
    """BrowserPool that always returns the given page from acquire()."""

    def __init__(self, page: _StubPage) -> None:
        super().__init__(RenderConfig())
        self._page = page
        self.released: list[_StubPage] = []

    async def _start(self) -> None:  # type: ignore[override]
        return None

    async def acquire(self, kind: str = "static"):  # type: ignore[override]
        from docscraper.render.pool import TrackedPage

        return TrackedPage(self._page, context=None)

    async def release(self, tracked) -> None:  # type: ignore[override]
        self.released.append(tracked.page)

    async def close(self) -> None:  # type: ignore[override]
        return None


async def test_render_success(stub_page: _StubPage) -> None:
    stub_page.set_content(
        "<html><head><title>My Page</title></head><body>x</body></html>",
        title="My Page",
    )
    pool = _StubPool(stub_page)
    client = RenderClient(RenderConfig(), pool=pool)  # type: ignore[arg-type]
    result = await client.render("https://example.com/x")
    assert result.ok is True
    assert result.status == 200
    assert result.url == "https://example.com/x"
    assert result.title == "My Page"
    assert result.html is not None
    assert "<body>x</body>" in result.html
    assert result.from_browser is True
    assert stub_page.route_handler_installed is True
    assert stub_page in pool.released
    # Default wait_until=domcontentloaded
    assert stub_page.goto_calls == [
        (
            "https://example.com/x",
            {"wait_until": "domcontentloaded", "timeout": 30000.0},
        )
    ]


async def test_render_with_selector(stub_page: _StubPage) -> None:
    stub_page.set_content("<html><body><div id='main'>hi</div></body></html>")
    pool = _StubPool(stub_page)
    client = RenderClient(RenderConfig(), pool=pool)  # type: ignore[arg-type]
    result = await client.render("https://example.com/y", selector="#main", timeout_s=5.0)
    assert result.ok is True
    assert result.selector_found == "#main"
    assert stub_page.wait_calls == [("#main", 5000.0)]


async def test_render_selector_not_found(stub_page: _StubPage) -> None:
    from playwright.async_api import TimeoutError as PWTimeout

    stub_page.set_wait_error(PWTimeout("not found"))
    pool = _StubPool(stub_page)
    client = RenderClient(RenderConfig(), pool=pool)  # type: ignore[arg-type]
    # Call the async render directly (we are inside an event loop)
    result = await client.render("https://example.com/z", selector=".missing")
    assert result.ok is False
    assert result.status == 0
    assert "not found" in (result.error or "")


async def test_render_goto_error(stub_page: _StubPage) -> None:
    stub_page.set_goto_error(ConnectionError("refused"))
    pool = _StubPool(stub_page)
    client = RenderClient(RenderConfig(), pool=pool)  # type: ignore[arg-type]
    result = await client.render("https://example.com/q")
    assert result.ok is False
    assert result.status == 0
    assert "ConnectionError" in (result.error or "")


def test_render_sync_creates_and_closes_pool() -> None:
    page = _StubPage()
    page.set_content("<html><body>x</body></html>")

    config = RenderConfig()

    async def factory() -> list[_StubPage]:
        return [page]

    client = RenderClient(config, playwright_factory=factory)
    result = client.render_sync("https://example.com/sync")
    assert result.ok is True


def test_render_result_ok_property() -> None:
    ok = RenderResult(
        url="u",
        final_url="u",
        status=200,
        html="<html></html>",
        title="t",
        selector_found=None,
    )
    assert ok.ok is True
    bad = RenderResult(
        url="u",
        final_url="u",
        status=500,
        html="<html></html>",
        title=None,
        selector_found=None,
        error="oops",
    )
    assert bad.ok is False
    no_body = RenderResult(
        url="u", final_url="u", status=200, html=None, title=None, selector_found=None
    )
    assert no_body.ok is False
