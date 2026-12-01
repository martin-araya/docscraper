"""Tests for URL normalization and scope checks."""

from __future__ import annotations

from docscraper.discover import is_in_scope, normalize_url


def test_normalize_lowercases_scheme_and_host() -> None:
    assert normalize_url("HTTPS://Example.COM/Path") == "https://example.com/Path"


def test_normalize_strips_trailing_slash() -> None:
    assert normalize_url("https://example.com/foo/") == "https://example.com/foo"
    # Root path keeps the slash.
    assert normalize_url("https://example.com/") == "https://example.com/"


def test_normalize_drops_fragment() -> None:
    assert normalize_url("https://example.com/page#section") == "https://example.com/page"


def test_normalize_resolves_against_base() -> None:
    assert normalize_url("/about", base="https://example.com/docs/") == "https://example.com/about"
    assert (
        normalize_url("../about", base="https://example.com/docs/") == "https://example.com/about"
    )


def test_normalize_keeps_query_string() -> None:
    assert (
        normalize_url("https://example.com/search?q=foo&p=2")
        == "https://example.com/search?q=foo&p=2"
    )


def test_is_in_scope_same_host() -> None:
    assert is_in_scope("https://example.com/a", "https://example.com/") is True
    assert is_in_scope("https://example.com/a/b", "https://example.com/a") is True


def test_is_in_scope_different_host() -> None:
    assert is_in_scope("https://other.com/", "https://example.com/") is False


def test_is_in_scope_different_scheme() -> None:
    assert is_in_scope("http://example.com/", "https://example.com/") is False


def test_is_in_scope_unrelated_path() -> None:
    assert is_in_scope("https://example.com/other", "https://example.com/docs/") is False
