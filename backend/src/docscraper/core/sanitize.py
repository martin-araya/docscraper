"""Redaction and compression helpers for error samples (Phase 40).

Error samples (the HTML/Markdown body that triggered an error) are
persisted to ``Settings.error_samples_dir`` so an operator can
debug the scraper offline. Before they're written:

* Sensitive headers (``Authorization``, ``Cookie``, ``Set-Cookie``,
  ``X-API-Key``, ``X-Auth-Token``) are replaced with ``***``.
* Bodies are truncated to ``Settings.error_sample_max_bytes``
  *before* gzip (so a 50 MB HTML page doesn't OOM the worker).
* The output is gzipped to keep the on-disk cost low.

This module is stdlib-only and pure-Python: it can be imported
from ``core`` (no Robyn / httpx / selectolax) and from the test
suite without fixtures.
"""

from __future__ import annotations

import gzip
from typing import Final

# Header names whose values must be redacted in ``redact_headers``.
# Comparison is case-insensitive (HTTP headers are case-insensitive
# on the wire).
_SENSITIVE_HEADERS: Final[frozenset[str]] = frozenset(
    {
        "authorization",
        "cookie",
        "set-cookie",
        "x-api-key",
        "x-auth-token",
        "x-csrf-token",
        "proxy-authorization",
    }
)
_REDACTED: Final[str] = "***"


def redact_headers(headers: dict[str, str] | None) -> dict[str, str]:
    """Return a copy of ``headers`` with sensitive values replaced."""
    if not headers:
        return {}
    out: dict[str, str] = {}
    for key, value in headers.items():
        if key.lower() in _SENSITIVE_HEADERS:
            out[key] = _REDACTED
        else:
            out[key] = value
    return out


def redact_html(body: bytes | str, *, max_bytes: int) -> bytes:
    """Return ``body`` truncated to ``max_bytes`` (UTF-8 decoded safely).

    ``body`` may be ``bytes`` (raw HTML) or ``str`` (already
    decoded). The truncation is *byte-level*, not character-level
    — we don't try to keep a valid UTF-8 boundary at the cut,
    because gzip downstream will happily store any byte sequence.
    """
    if isinstance(body, str):
        body = body.encode("utf-8", errors="replace")
    if max_bytes <= 0 or len(body) <= max_bytes:
        return body
    return body[:max_bytes]


def compress_gzip(data: bytes, *, compresslevel: int = 6) -> bytes:
    """Return ``gzip.compress(data, compresslevel=...)``."""
    return gzip.compress(data, compresslevel=compresslevel)


def decompress_gzip(data: bytes) -> bytes:
    """Return ``gzip.decompress(data)``; convenience for tests."""
    return gzip.decompress(data)


__all__ = [
    "redact_headers",
    "redact_html",
    "compress_gzip",
    "decompress_gzip",
]
