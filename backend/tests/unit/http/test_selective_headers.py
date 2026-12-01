"""Tests for the selective-headers copy in :class:`HttpClient` (Phase 29 B.2).

The client used to copy **all** response headers into
``FetchResult.headers``, which is wasted memory (httpx responses carry
30+ headers; docscraper only ever reads ~5). The new
``_selective_headers`` helper copies only the canonical set.
"""

from __future__ import annotations

import httpx

from docscraper.http.client import _selective_headers


class _FakeHeaders:
    """Minimal stand-in for ``httpx.Headers`` that only implements ``get``."""

    def __init__(self, items: dict[str, str]) -> None:
        self._items = {k.lower(): v for k, v in items.items()}

    def get(self, name: str) -> str | None:
        return self._items.get(name.lower())


class _FakeResponse:
    def __init__(self, headers: dict[str, str]) -> None:
        self.headers = _FakeHeaders(headers)


def test_selective_headers_copies_known_only() -> None:
    response = _FakeResponse(
        {
            "etag": 'W/"abc"',
            "last-modified": "Wed, 21 Oct 2026 07:28:00 GMT",
            "content-type": "text/html",
            "content-encoding": "gzip",
            "content-length": "1024",
            "retry-after": "5",
            "cache-control": "public, max-age=60",
            "date": "Wed, 21 Oct 2026 07:28:00 GMT",
            "x-powered-by": "Express",  # not in the selective set
            "server": "nginx",  # not in the selective set
            "set-cookie": "session=abc",  # not in the selective set
            "vary": "Accept-Encoding",  # not in the selective set
        }
    )
    out = _selective_headers(response)  # type: ignore[arg-type]
    assert out == {
        "etag": 'W/"abc"',
        "last-modified": "Wed, 21 Oct 2026 07:28:00 GMT",
        "content-type": "text/html",
        "content-encoding": "gzip",
        "content-length": "1024",
        "retry-after": "5",
        "cache-control": "public, max-age=60",
        "date": "Wed, 21 Oct 2026 07:28:00 GMT",
    }
    # The set-cookie / server / x-powered-by headers are not copied.
    assert "set-cookie" not in out
    assert "server" not in out
    assert "x-powered-by" not in out


def test_selective_headers_empty_response() -> None:
    response = _FakeResponse({})
    out = _selective_headers(response)  # type: ignore[arg-type]
    assert out == {}


def test_selective_headers_only_some_present() -> None:
    """Headers missing from the response are absent from the result."""
    response = _FakeResponse({"etag": "x", "content-type": "text/html"})
    out = _selective_headers(response)  # type: ignore[arg-type]
    assert out == {"etag": "x", "content-type": "text/html"}


def test_selective_headers_with_real_httpx_response() -> None:
    """Smoke test against a real ``httpx.Response`` to confirm shape compatibility."""
    response = httpx.Response(
        200,
        headers={
            "etag": 'W/"abc"',
            "content-type": "text/html",
            "x-custom": "ignored",
        },
    )
    out = _selective_headers(response)
    assert "etag" in out
    assert "content-type" in out
    assert "x-custom" not in out
