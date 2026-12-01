"""Shared pytest fixtures for the discover unit tests."""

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
        content_encoding: str | None = None,
        url: str = "https://x/",
    ) -> None:
        self.status = status
        self.body = body.encode("utf-8") if isinstance(body, str) else body
        self.content_encoding = content_encoding
        self.headers = {"content-encoding": content_encoding} if content_encoding else {}
        self.url = url

    def raise_for_status(self) -> None:
        if self.status >= 400:
            raise RuntimeError(f"http {self.status}")


class _StubHttpClient:
    """Minimal stub for :class:`docscraper.http.client.HttpClient`."""

    def __init__(self, responses: dict[str, _StubResponse]) -> None:
        self._responses = responses
        self.calls: list[str] = []

    async def fetch(self, url: str, **kwargs: Any) -> _StubResponse:
        self.calls.append(url)
        if url not in self._responses:
            raise RuntimeError(f"no canned response for {url}")
        return self._responses[url]


@pytest.fixture
def stub_http() -> _StubHttpClient:
    return _StubHttpClient({})
