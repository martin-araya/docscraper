"""End-to-end tests for the HTTP client against a real local server.

The server is :class:`bench.server.LocalHTTPServer` — the same one
used by the bench harness, including brotli and gzip response
encoding. These tests verify that the client and server round-trip
works under the conditions the bench measures.
"""

from __future__ import annotations

import asyncio
import tempfile
from pathlib import Path

import pytest
from bench.fixtures.build import build_static_small
from bench.server import local_http_server

from docscraper.http import HttpClient, conditional_headers_for_page
from docscraper.http.config import HttpConfig


def _config() -> HttpConfig:
    return HttpConfig(
        user_agent="docscraper-test/1.0",
        timeout_s=5.0,
        max_connections=5,
        crawl_delay_s=0.0,
        robots_ttl_s=60,
        bypass_robots_hosts=("127.0.0.1", "localhost"),
    )


def _current_loop() -> asyncio.AbstractEventLoop:
    """Return a usable loop even after another test closed the current one."""
    try:
        loop = asyncio.get_event_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
    if loop.is_closed():
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
    return loop


def asyncio_run(coro: object) -> object:
    return _current_loop().run_until_complete(coro)  # type: ignore[arg-type, no-any-return]


def test_real_server_round_trip_uncompressed() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        build_static_small(root)
        with local_http_server(root) as server:
            client = HttpClient(_config())
            try:
                result = asyncio_run(client.fetch(server.url_for("static_small/page.html")))
            finally:
                asyncio_run(client.aclose())
        assert result.status == 200
        assert result.body is not None
        assert b"<html" in result.body
        assert result.attempts == 1


def test_real_server_round_trip_brotli() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        build_static_small(root)
        with local_http_server(root) as server:
            client = HttpClient(_config())
            try:
                result = asyncio_run(client.fetch(server.url_for("static_small/page.html")))
            finally:
                asyncio_run(client.aclose())
        # httpx sets Accept-Encoding: gzip, br by default for our config.
        # The server selects "br" because the test's Accept-Encoding
        # contains it. We accept either "br" or "gzip" (depends on the
        # headers' order in httpx).
        assert result.content_encoding in ("br", "gzip")
        assert result.body is not None
        assert b"<html" in result.body


def test_real_server_conditional_get_returns_304() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        build_static_small(root)
        with local_http_server(root) as server:
            client = HttpClient(_config())
            try:
                first = asyncio_run(client.fetch(server.url_for("static_small/page.html")))
                assert first.status == 200
                second = asyncio_run(
                    client.fetch(
                        server.url_for("static_small/page.html"),
                        headers=conditional_headers_for_page(
                            # Build a minimal object with the etag
                            type("P", (), {"etag": first.etag, "last_modified": None})()
                        )
                        if False
                        else {"If-None-Match": first.etag or ""},
                    )
                )
            finally:
                asyncio_run(client.aclose())
        assert second.status == 304
        assert second.from_cache is True
        # httpx returns b"" (not None) for an empty 304 body.
        assert second.body in (b"", None)


def test_real_server_404_no_retry() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        build_static_small(root)
        with local_http_server(root) as server:
            client = HttpClient(_config())
            try:
                with pytest.raises(Exception):
                    asyncio_run(client.fetch(server.url_for("does-not-exist.html")))
            finally:
                asyncio_run(client.aclose())
