"""Shared pytest fixtures for the render unit tests."""

from __future__ import annotations

from typing import Any

import pytest


class _StubResponse:
    """Minimal stand-in for ``playwright.async_api.Response``."""

    def __init__(
        self,
        status: int = 200,
        url: str = "https://example.com/",
        headers: dict[str, str] | None = None,
    ) -> None:
        self.status = status
        self.url = url
        self.headers = headers or {}


class _StubPage:
    """Async-friendly stand-in for a Playwright ``Page``.

    The bench and tests don't need a real Chromium; they need an object
    whose ``goto``, ``content``, ``title``, ``wait_for_selector`` and
    ``route`` methods can be awaited and whose attributes can be set.
    """

    def __init__(self) -> None:
        self.url = "about:blank"
        self._response: _StubResponse | None = None
        self._content_html: str = "<html><head><title>t</title></head><body>hi</body></html>"
        self._title: str = "t"
        self._selector_found: str | None = None
        self._goto_raises: Exception | None = None
        self._wait_raises: Exception | None = None
        self.route_handler_installed = False
        self.closed = False
        self.goto_calls: list[tuple[str, dict[str, Any] | None]] = []
        self.wait_calls: list[tuple[str, float]] = []

    async def goto(
        self,
        url: str,
        *,
        wait_until: str | None = None,
        timeout: float | None = None,
    ) -> _StubResponse:
        self.goto_calls.append((url, {"wait_until": wait_until, "timeout": timeout}))
        self.url = url
        if self._goto_raises is not None:
            raise self._goto_raises
        self._response = _StubResponse(status=200, url=url)
        return self._response

    async def content(self) -> str:
        return self._content_html

    async def title(self) -> str:
        return self._title

    async def wait_for_selector(self, selector: str, *, timeout: float | None = None) -> None:
        self.wait_calls.append((selector, timeout or 0))
        if self._wait_raises is not None:
            raise self._wait_raises
        self._selector_found = selector

    async def route(self, pattern: str, handler: Any) -> None:
        self.route_handler_installed = True

    async def close(self) -> None:
        self.closed = True

    def set_goto_error(self, exc: Exception) -> None:
        self._goto_raises = exc

    def set_wait_error(self, exc: Exception) -> None:
        self._wait_raises = exc

    def set_content(self, html: str, title: str = "t") -> None:
        self._content_html = html
        self._title = title


@pytest.fixture
def stub_page() -> _StubPage:
    return _StubPage()
