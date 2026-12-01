"""Stable fingerprints for error deduplication (Phase 40 — Bloque K).

A fingerprint is a short hex string derived from the *shape* of an
error (category, stage, exception type, normalised message, adapter
and a URL pattern). Two errors with the same fingerprint are
considered "the same problem" — they get merged into one row in
``errors`` with an incremented ``count`` and a new entry in
``error_occurrences``.

The normalisation rules:

* URLs in messages are replaced with ``<url>`` (so re-runs against
  the same site collide regardless of the exact path being tried).
* Long hex strings (16+ chars, the length of our IDs) are replaced
  with ``<id>`` so a per-run ID in the message doesn't fragment the
  fingerprint.
* Numbers (e.g. attempt counts, byte sizes) are kept — they often
  carry information that distinguishes a class of errors. The
  message is treated as a category signature, not a stable log.

The module is deliberately stdlib-only so :mod:`docscraper.core.config`
can import it from a ``model_validator`` if needed.
"""

from __future__ import annotations

import hashlib
import re
from typing import Final
from urllib.parse import urlsplit

_FINGERPRINT_LEN: Final[int] = 16

_URL_RE = re.compile(r"https?://\S+")
_HEX_RE = re.compile(r"\b[a-f0-9]{16,}\b")


def normalize_url(url: str | None) -> str:
    """Return a stable ``url_pattern`` for ``url`` (or ``""`` if missing).

    Examples:

    * ``"https://actix.rs/docs/intro/abc-123"`` → ``"https://actix.rs/docs/intro/abc-123"``
      (we do not currently strip hex IDs from the path because the
      same path is usually the same problem; this may be revisited).
    * ``"https://actix.rs/docs/intro?lang=es"`` → ``"https://actix.rs/docs/intro"``
      (query and fragment are discarded).
    * ``"https://API.example.com"`` → ``"https://api.example.com"``
      (scheme + host lowercased).
    """
    if not url:
        return ""
    try:
        parts = urlsplit(url)
    except ValueError:
        return ""
    if not parts.scheme or not parts.netloc:
        return ""
    scheme = parts.scheme.lower()
    host = parts.netloc
    # ``urlsplit`` puts ``userinfo@`` in netloc; strip it.
    if "@" in host:
        host = host.rsplit("@", 1)[1]
    return f"{scheme}://{host.lower()}{parts.path}"


def normalize_message(message: str) -> str:
    """Replace URLs and hex IDs in ``message`` with placeholders."""
    if not message:
        return ""
    msg = _URL_RE.sub("<url>", message)
    msg = _HEX_RE.sub("<id>", msg)
    return msg


def fingerprint(
    *,
    category: str,
    stage: str,
    exception_type: str,
    message: str,
    adapter: str = "",
    url_pattern: str = "",
) -> str:
    """Return a 16-char hex fingerprint for the given error signature.

    The same input always returns the same fingerprint; the order
    of fields is part of the contract (changing it would re-fan
    the entire error history).
    """
    payload = "|".join(
        [
            category or "",
            stage or "",
            exception_type or "",
            normalize_message(message),
            adapter or "",
            normalize_url(url_pattern),
        ]
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:_FINGERPRINT_LEN]


__all__ = [
    "normalize_url",
    "normalize_message",
    "fingerprint",
]
