"""Tests for the redaction / compression helpers (Phase 40)."""

from __future__ import annotations

import pytest

from docscraper.core.sanitize import (
    compress_gzip,
    decompress_gzip,
    redact_headers,
    redact_html,
)

# ---------------------------------------------------------------------------
# redact_headers
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "key",
    [
        "Authorization",
        "authorization",
        "AUTHORIZATION",
        "Cookie",
        "Set-Cookie",
        "X-API-Key",
        "X-Auth-Token",
        "X-CSRF-Token",
        "Proxy-Authorization",
    ],
)
def test_redact_headers_sensitive(key: str) -> None:
    out = redact_headers({key: "secret-value", "User-Agent": "ua/1.0"})
    assert out[key] == "***"
    assert out["User-Agent"] == "ua/1.0"


def test_redact_headers_empty_or_none() -> None:
    assert redact_headers(None) == {}
    assert redact_headers({}) == {}


def test_redact_headers_preserves_non_sensitive() -> None:
    headers = {"User-Agent": "ua", "Content-Type": "text/html", "ETag": "abc"}
    assert redact_headers(headers) == headers


def test_redact_headers_returns_new_dict() -> None:
    original = {"Authorization": "secret", "X-Other": "ok"}
    out = redact_headers(original)
    assert out is not original
    assert original["Authorization"] == "secret"  # original untouched


# ---------------------------------------------------------------------------
# redact_html
# ---------------------------------------------------------------------------


def test_redact_html_bytes_under_limit() -> None:
    body = b"<html><body>hello</body></html>"
    assert redact_html(body, max_bytes=1000) == body


def test_redact_html_bytes_truncates() -> None:
    body = b"x" * 10_000
    out = redact_html(body, max_bytes=100)
    assert len(out) == 100


def test_redact_html_str_under_limit() -> None:
    body = "<p>hello</p>"
    assert redact_html(body, max_bytes=100) == body.encode("utf-8")


def test_redact_html_str_truncates() -> None:
    body = "x" * 10_000
    out = redact_html(body, max_bytes=42)
    assert len(out) == 42


def test_redact_html_zero_max_bytes_returns_input() -> None:
    # ``max_bytes <= 0`` means "no limit".
    body = b"x" * 1000
    assert redact_html(body, max_bytes=0) == body


def test_redact_html_handles_unicode() -> None:
    body = "café — ñoño".encode()
    out = redact_html(body, max_bytes=100)
    assert out == body


# ---------------------------------------------------------------------------
# compress_gzip / decompress_gzip
# ---------------------------------------------------------------------------


def test_gzip_roundtrip() -> None:
    data = b"hello world " * 100
    compressed = compress_gzip(data)
    assert compressed != data  # at least non-trivially different
    assert decompress_gzip(compressed) == data


def test_gzip_empty() -> None:
    assert decompress_gzip(compress_gzip(b"")) == b""


def test_gzip_compresses_repetitive() -> None:
    data = b"a" * 10_000
    assert len(compress_gzip(data)) < len(data) // 10
