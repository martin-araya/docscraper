"""Shared pytest fixtures for the version resolver unit tests."""

from __future__ import annotations

from typing import Any

import pytest


class _StubResponse:
    """Stub shaped like :class:`docscraper.http.client.FetchResult`."""

    def __init__(
        self,
        status: int,
        body: str | bytes | None = None,
        *,
        url: str = "https://x/",
        headers: dict[str, str] | None = None,
    ) -> None:
        self.status = status
        self.body = body.encode("utf-8") if isinstance(body, str) else body
        self.url = url
        self.headers = headers or {}


class _StubHttp:
    """Stub for :class:`docscraper.http.client.HttpClient`."""

    def __init__(self, responses: dict[str, _StubResponse] | None = None) -> None:
        self._responses = responses or {}
        self.calls: list[dict[str, Any]] = []

    async def fetch(self, url: str, **kwargs: Any) -> _StubResponse:
        self.calls.append({"url": url, **kwargs})
        if url not in self._responses:
            raise RuntimeError(f"no canned response for {url}")
        return self._responses[url]


@pytest.fixture
def stub_http() -> _StubHttp:
    return _StubHttp({})
