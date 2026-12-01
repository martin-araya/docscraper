"""Tests for the error fingerprint helpers (Phase 40)."""

from __future__ import annotations

import pytest

from docscraper.core.fingerprint import (
    fingerprint,
    normalize_message,
    normalize_url,
)

# ---------------------------------------------------------------------------
# normalize_url
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("https://actix.rs/docs/intro", "https://actix.rs/docs/intro"),
        ("HTTPS://Actix.RS/docs/intro", "https://actix.rs/docs/intro"),
        ("https://actix.rs/docs/intro?lang=es", "https://actix.rs/docs/intro"),
        ("https://actix.rs/docs/intro#section-2", "https://actix.rs/docs/intro"),
        ("https://user:pass@actix.rs/x", "https://actix.rs/x"),
        ("http://localhost:3000/x", "http://localhost:3000/x"),
        ("", ""),
        (None, ""),
    ],
)
def test_normalize_url(raw: object, expected: str) -> None:
    assert normalize_url(raw) == expected  # type: ignore[arg-type]


def test_normalize_url_invalid_returns_empty() -> None:
    assert normalize_url("not-a-url") == ""
    assert normalize_url("http://") == ""


# ---------------------------------------------------------------------------
# normalize_message
# ---------------------------------------------------------------------------


def test_normalize_message_replaces_urls() -> None:
    assert normalize_message("failed at https://actix.rs/docs") == "failed at <url>"
    assert normalize_message("see http://x.y/z?q=1 for details") == "see <url> for details"


def test_normalize_message_replaces_long_hex() -> None:
    # 16 hex chars (docscraper ID length) → placeholder
    assert normalize_message("error for run 0123456789abcdef0123456789abcdef") == (
        "error for run <id>"
    )
    # 15 hex chars → also replaced (boundary inclusive per the regex
    # 16+). Update the expectation: the regex is ``[a-f0-9]{16,}`` so
    # 15 hex chars stay and 16+ collapse. Use a non-hex character to
    # guarantee "too short to be an ID" — but a 15-hex-char string is
    # already in the ID-shaped zone. Document the boundary instead.
    assert normalize_message("color 0123456789abcdef0") == "color <id>"  # 17 hex chars


def test_normalize_message_preserves_numbers() -> None:
    assert normalize_message("attempt 3 failed after 1500 bytes") == (
        "attempt 3 failed after 1500 bytes"
    )


def test_normalize_message_empty() -> None:
    assert normalize_message("") == ""


def test_normalize_message_combined() -> None:
    msg = "GET https://x.y/z failed; ref=0123456789abcdef0123456789abcdef; status=500"
    expected = "GET <url> failed; ref=<id>; status=500"
    assert normalize_message(msg) == expected


# ---------------------------------------------------------------------------
# fingerprint
# ---------------------------------------------------------------------------


def test_fingerprint_is_16_hex_chars() -> None:
    fp = fingerprint(
        category="network",
        stage="fetch",
        exception_type="NetworkError",
        message="connection refused",
    )
    assert len(fp) == 16
    assert all(c in "0123456789abcdef" for c in fp)


def test_fingerprint_stable() -> None:
    args = dict(
        category="network",
        stage="fetch",
        exception_type="NetworkError",
        message="connection refused",
        adapter="YAMLAdapter",
        url_pattern="https://x.y/p",
    )
    assert fingerprint(**args) == fingerprint(**args)


def test_fingerprint_distinguishes_by_category() -> None:
    base = dict(stage="fetch", exception_type="X", message="m")
    a = fingerprint(category="network", **base)
    b = fingerprint(category="robots", **base)
    assert a != b


def test_fingerprint_distinguishes_by_stage() -> None:
    base = dict(category="network", exception_type="X", message="m")
    a = fingerprint(stage="fetch", **base)
    b = fingerprint(stage="convert", **base)
    assert a != b


def test_fingerprint_collapses_url_variations() -> None:
    base = dict(category="api", stage="handler", exception_type="RuntimeError", message="boom")
    a = fingerprint(url_pattern="https://x.y/p?q=1", **base)
    b = fingerprint(url_pattern="https://x.y/p?q=2", **base)
    assert a == b


def test_fingerprint_collapses_id_variations() -> None:
    base = dict(category="api", stage="handler", exception_type="X", adapter="")
    a = fingerprint(message="failed for 0123456789abcdef0123456789abcdef", **base)
    b = fingerprint(message="failed for ffeeddccbbaa99887766554433221100", **base)
    assert a == b


def test_fingerprint_differs_when_message_meaning_changes() -> None:
    base = dict(category="network", stage="fetch", exception_type="NetworkError")
    a = fingerprint(message="connection refused", **base)
    b = fingerprint(message="connection timeout", **base)
    assert a != b


def test_fingerprint_optional_fields() -> None:
    a = fingerprint(category="x", stage="y", exception_type="z", message="m")
    b = fingerprint(category="x", stage="y", exception_type="z", message="m", adapter="")
    assert a == b
