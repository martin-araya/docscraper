"""Tests for the robots.txt cache."""

from __future__ import annotations

from typing import Any

import httpx
import pytest

from docscraper.http.robots import RobotsCache


class _FakeClientFactory:
    """Mimics ``httpx.Client`` for the robots cache; returns canned responses."""

    def __init__(self, responses: list[httpx.Response]) -> None:
        self._responses = list(responses)
        self.calls: list[str] = []

    def __call__(self, *args: Any, **kwargs: Any) -> _FakeSession:
        return _FakeSession(self._responses, self.calls)


class _FakeSession:
    def __init__(self, responses: list[httpx.Response], calls: list[str]) -> None:
        self._responses = responses
        self._calls = calls
        self._idx = 0

    def __enter__(self) -> _FakeSession:
        return self

    def __exit__(self, *args: Any) -> None:
        pass

    def get(self, url: str) -> httpx.Response:
        self._calls.append(url)
        if self._idx >= len(self._responses):
            raise httpx.HTTPError("no more canned responses")
        r = self._responses[self._idx]
        self._idx += 1
        return r


def _resp(status: int, body: str = "", url: str = "https://x/robots.txt") -> httpx.Response:
    return httpx.Response(
        status_code=status, content=body.encode(), request=httpx.Request("GET", url)
    )


def test_bypass_host_always_allowed() -> None:
    factory = _FakeClientFactory([])
    cache = RobotsCache(
        client_factory=factory,  # type: ignore[arg-type]
        bypass_hosts=("127.0.0.1",),
    )
    assert cache.allowed("https://127.0.0.1/anything")
    assert cache.crawl_delay("https://127.0.0.1/anything") is None
    assert factory.calls == []


def test_missing_robots_is_allowed() -> None:
    factory = _FakeClientFactory([_resp(404)])
    cache = RobotsCache(client_factory=factory)  # type: ignore[arg-type]
    assert cache.allowed("https://example.com/")
    assert cache.crawl_delay("https://example.com/") is None


def test_disallow_rule_blocks_path() -> None:
    body = "User-agent: *\nDisallow: /private\n"
    factory = _FakeClientFactory([_resp(200, body)])
    cache = RobotsCache(client_factory=factory)  # type: ignore[arg-type]
    assert cache.allowed("https://example.com/") is True
    assert cache.allowed("https://example.com/private/x") is False
    assert cache.allowed("https://example.com/public") is True


def test_crawl_delay() -> None:
    body = "User-agent: *\nCrawl-delay: 3\n"
    factory = _FakeClientFactory([_resp(200, body)])
    cache = RobotsCache(client_factory=factory)  # type: ignore[arg-type]
    assert cache.crawl_delay("https://example.com/") == 3.0


def test_cache_avoids_repeated_fetch() -> None:
    body = "User-agent: *\nDisallow: /private\n"
    factory = _FakeClientFactory([_resp(200, body)])
    cache = RobotsCache(
        client_factory=factory,  # type: ignore[arg-type]
        ttl_seconds=60,
    )
    assert cache.allowed("https://example.com/a") is True
    assert cache.allowed("https://example.com/b") is True
    assert cache.allowed("https://example.com/private") is False
    # Only one HTTP call (cached after the first)
    assert len(factory.calls) == 1


def test_invalidate() -> None:
    body = "User-agent: *\nDisallow: /private\n"
    factory = _FakeClientFactory([_resp(200, body), _resp(200, body), _resp(200, body)])
    cache = RobotsCache(
        client_factory=factory,  # type: ignore[arg-type]
        ttl_seconds=60,
    )
    cache.allowed("https://example.com/a")
    cache.invalidate()
    cache.allowed("https://example.com/a")
    assert len(factory.calls) == 2
