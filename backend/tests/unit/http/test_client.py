"""Tests for the HTTP client (HttpClient + FetchResult + helpers)."""

from __future__ import annotations

import asyncio
import json

import httpx
import pytest
import respx

from docscraper.core.errors import NetworkError, RobotsBlocked, UpstreamError
from docscraper.http.client import (
    FetchResult,
    HttpClient,
    conditional_headers_for_page,
    content_hash,
)
from docscraper.http.config import HttpConfig
from docscraper.http.retry import RetryPolicy


def _client(**overrides: object) -> HttpClient:
    cfg = HttpConfig(
        user_agent="test-ua/1.0",
        timeout_s=5.0,
        max_connections=10,
        crawl_delay_s=0.0,
        robots_ttl_s=60,
        bypass_robots_hosts=("example.com",),  # disable robots in tests
    )
    return HttpClient(cfg, **overrides)  # type: ignore[arg-type]


def test_fetch_200_uncompressed() -> None:
    with respx.mock(base_url="https://example.com") as rmock:
        rmock.get("/page").respond(200, text="<html>hi</html>")
        client = _client()
        result = asyncio_run(client.fetch("https://example.com/page"))
    assert result.status == 200
    assert result.body == b"<html>hi</html>"
    assert result.from_cache is False
    assert result.attempts == 1


def test_fetch_304_not_modified() -> None:
    with respx.mock(base_url="https://example.com") as rmock:
        rmock.get("/page").respond(304, headers={"etag": 'W/"abc"'})
        client = _client()
        result = asyncio_run(client.fetch("https://example.com/page"))
    assert result.status == 304
    assert result.from_cache is True
    assert result.etag == 'W/"abc"'


def test_fetch_429_retries_and_eventually_gives_up() -> None:
    policy = RetryPolicy(max_attempts=3, base_delay_s=0.001, max_delay_s=0.01, jitter_pct=0.0)
    with respx.mock(base_url="https://example.com") as rmock:
        rmock.get("/page").mock(return_value=httpx.Response(429))
        client = _client(retry_policy=policy)
        with pytest.raises(UpstreamError):
            asyncio_run(client.fetch("https://example.com/page"))


def test_fetch_503_retries_then_succeeds() -> None:
    """Use a custom MockTransport because respx's side_effect is finicky."""
    policy = RetryPolicy(max_attempts=3, base_delay_s=0.001, max_delay_s=0.01, jitter_pct=0.0)
    counter = {"n": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        counter["n"] += 1
        if counter["n"] < 3:
            return httpx.Response(503)
        return httpx.Response(200, text="ok")

    transport = httpx.MockTransport(handler)
    inner = httpx.AsyncClient(transport=transport)
    cfg = HttpConfig(
        user_agent="test-ua/1.0",
        timeout_s=5.0,
        max_connections=10,
        crawl_delay_s=0.0,
        robots_ttl_s=60,
        bypass_robots_hosts=("example.com",),
    )
    client = HttpClient(cfg, client=inner, retry_policy=policy)
    result = asyncio_run(client.fetch("https://example.com/page"))
    assert result.status == 200
    assert result.attempts == 3
    assert counter["n"] == 3


def test_fetch_404_no_retry() -> None:
    with respx.mock(base_url="https://example.com") as rmock:
        rmock.get("/page").respond(404)
        client = _client()
        with pytest.raises(UpstreamError):
            asyncio_run(client.fetch("https://example.com/page"))


def test_fetch_connection_error_retried() -> None:
    policy = RetryPolicy(max_attempts=2, base_delay_s=0.001, max_delay_s=0.01, jitter_pct=0.0)
    with respx.mock(base_url="https://example.com") as rmock:
        rmock.get("/page").mock(side_effect=httpx.ConnectError("nope"))
        client = _client(retry_policy=policy)
        with pytest.raises(NetworkError):
            asyncio_run(client.fetch("https://example.com/page"))


def test_fetch_respects_retry_after() -> None:
    policy = RetryPolicy(max_attempts=3, base_delay_s=0.001, max_delay_s=0.01, jitter_pct=0.0)
    with respx.mock(base_url="https://example.com") as rmock:
        rmock.get("/page").mock(return_value=httpx.Response(429, headers={"retry-after": "0"}))
        client = _client(retry_policy=policy)
        with pytest.raises(UpstreamError):
            asyncio_run(client.fetch("https://example.com/page"))


def test_fetch_robots_blocked() -> None:
    # example.com is NOT in bypass list for this client
    cfg = HttpConfig(
        user_agent="test-ua/1.0",
        timeout_s=5.0,
        max_connections=10,
        crawl_delay_s=0.0,
        robots_ttl_s=60,
        bypass_robots_hosts=(),
    )
    client = HttpClient(cfg)
    with respx.mock() as rmock:
        rmock.get("https://blocked.example.com/robots.txt").respond(
            200, text="User-agent: *\nDisallow: /\n"
        )
        # Intentionally don't mock /page — the fetch should fail before reaching it
        with pytest.raises(RobotsBlocked):
            asyncio_run(client.fetch("https://blocked.example.com/page"))


def test_fetch_sends_accept_encoding() -> None:
    with respx.mock(base_url="https://example.com") as rmock:
        route = rmock.get("/page").respond(200, text="hi")
        client = _client()
        asyncio_run(client.fetch("https://example.com/page"))
        sent = route.calls.last.request
        assert "gzip" in sent.headers["accept-encoding"].lower()
        assert "br" in sent.headers["accept-encoding"].lower()


def test_fetch_sends_if_none_match() -> None:
    with respx.mock(base_url="https://example.com") as rmock:
        route = rmock.get("/page").respond(304, headers={"etag": 'W/"abc"'})
        client = _client()
        asyncio_run(client.fetch("https://example.com/page", headers={"If-None-Match": 'W/"abc"'}))
        sent = route.calls.last.request
        assert sent.headers["if-none-match"] == 'W/"abc"'


def test_fetch_result_bytes_downloaded() -> None:
    with respx.mock(base_url="https://example.com") as rmock:
        rmock.get("/page").respond(
            200,
            content=b"x" * 4096,
            headers={"content-type": "application/octet-stream"},
        )
        client = _client()
        result = asyncio_run(client.fetch("https://example.com/page"))
    assert result.bytes_downloaded == 4096
    assert result.content_type == "application/octet-stream"


def test_head_200_has_no_body() -> None:
    with respx.mock(base_url="https://example.com") as rmock:
        rmock.head("/page").respond(200)
        client = _client()
        result = asyncio_run(client.head("https://example.com/page"))
    assert result.status == 200
    assert result.ok is True
    assert result.body is None
    assert result.bytes_downloaded == 0


def test_head_404_returns_status_without_raising() -> None:
    with respx.mock(base_url="https://example.com") as rmock:
        rmock.head("/missing").respond(404)
        client = _client()
        result = asyncio_run(client.head("https://example.com/missing"))
    assert result.status == 404
    assert result.ok is False


def test_head_405_falls_back_to_get() -> None:
    with respx.mock(base_url="https://example.com") as rmock:
        rmock.head("/page").respond(405)
        rmock.get("/page").respond(200, text="<html>ok</html>")
        client = _client()
        result = asyncio_run(client.head("https://example.com/page"))
    assert result.status == 200
    assert result.ok is True
    assert result.body is None
    assert result.bytes_downloaded == 0


def test_head_501_falls_back_to_get() -> None:
    with respx.mock(base_url="https://example.com") as rmock:
        rmock.head("/page").respond(501)
        rmock.get("/page").respond(204)
        client = _client()
        result = asyncio_run(client.head("https://example.com/page"))
    assert result.status == 204
    assert result.ok is True


def test_head_respects_robots() -> None:
    cfg = HttpConfig(
        user_agent="test-ua/1.0",
        timeout_s=5.0,
        max_connections=10,
        crawl_delay_s=0.0,
        robots_ttl_s=60,
        bypass_robots_hosts=(),
    )
    client = HttpClient(cfg)
    with respx.mock() as rmock:
        rmock.get("https://blocked.example.com/robots.txt").respond(
            200, text="User-agent: *\nDisallow: /\n"
        )
        with pytest.raises(RobotsBlocked):
            asyncio_run(client.head("https://blocked.example.com/page"))


def test_conditional_headers_for_page_no_page() -> None:
    assert conditional_headers_for_page(None) is None


def test_conditional_headers_for_page_with_etag() -> None:
    class _P:
        etag = 'W/"abc"'
        last_modified = None

    h = conditional_headers_for_page(_P())  # type: ignore[arg-type]
    assert h == {"If-None-Match": 'W/"abc"'}


def test_conditional_headers_for_page_with_last_modified() -> None:
    from datetime import UTC, datetime

    class _P:
        etag = None
        last_modified = datetime(2026, 1, 2, 3, 4, 5, tzinfo=UTC)

    h = conditional_headers_for_page(_P())  # type: ignore[arg-type]
    assert "If-Modified-Since" in h
    assert h["If-Modified-Since"].startswith("Fri, 02 Jan 2026")


def test_conditional_headers_accepts_iso_string() -> None:
    class _P:
        etag = None
        last_modified = "2026-01-02T03:04:05+00:00"

    h = conditional_headers_for_page(_P())  # type: ignore[arg-type]
    assert h["If-Modified-Since"] == "Fri, 02 Jan 2026 03:04:05 GMT"


def test_conditional_headers_accepts_http_date_string() -> None:
    class _P:
        etag = None
        last_modified = "Mon, 23 Nov 2026 17:56:29 GMT"

    h = conditional_headers_for_page(_P())  # type: ignore[arg-type]
    assert h["If-Modified-Since"] == "Mon, 23 Nov 2026 17:56:29 GMT"


def test_conditional_headers_for_page_empty() -> None:
    class _P:
        etag = None
        last_modified = None

    assert conditional_headers_for_page(_P()) is None  # type: ignore[arg-type]


def test_content_hash() -> None:
    assert content_hash(b"hello") is not None
    assert content_hash(None) is None
    assert content_hash(b"hello") == content_hash(b"hello")
    assert content_hash(b"hello") != content_hash(b"world")


# Helper: respx's mock + httpx.AsyncClient interop is async-only.


def asyncio_run(coro: object) -> object:
    """Run ``coro`` in a fresh event loop and return its result.

    Uses :func:`asyncio.run` (which creates and closes a fresh loop)
    so we are not affected by the absence of a running event loop in
    sync tests.
    """
    return asyncio.run(coro)  # type: ignore[arg-type, no-any-return]
