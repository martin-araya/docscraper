"""Tests for include/exclude regex filters."""

from __future__ import annotations

from docscraper.discover.filters import apply_filters
from docscraper.discover.types import DiscoveredUrl


def _make(url: str) -> DiscoveredUrl:
    return DiscoveredUrl(url=url, sources=("test",))


def _u(*urls: str) -> dict[str, DiscoveredUrl]:
    return {u: _make(u) for u in urls}


def test_no_filters_returns_input_unchanged() -> None:
    urls = _u("https://example.com/a", "https://example.com/b")
    out = apply_filters(urls)
    assert out == urls


def test_include_only_keeps_matches() -> None:
    urls = _u(
        "https://example.com/docs/a",
        "https://example.com/docs/b",
        "https://example.com/blog/x",
    )
    out = apply_filters(urls, include=[r"^https://example\.com/docs/"])
    assert set(out.keys()) == {
        "https://example.com/docs/a",
        "https://example.com/docs/b",
    }


def test_exclude_drops_matches() -> None:
    urls = _u(
        "https://example.com/a",
        "https://example.com/blog/x",
        "https://example.com/blog/y",
    )
    out = apply_filters(urls, exclude=[r"/blog/"])
    assert set(out.keys()) == {"https://example.com/a"}


def test_include_and_exclude_combined() -> None:
    urls = _u(
        "https://example.com/docs/a",
        "https://example.com/docs/b",
        "https://example.com/blog/x",
    )
    out = apply_filters(
        urls,
        include=[r"^https://example\.com/"],
        exclude=[r"/blog/"],
    )
    assert set(out.keys()) == {
        "https://example.com/docs/a",
        "https://example.com/docs/b",
    }


def test_no_matches_returns_empty() -> None:
    urls = _u("https://example.com/a", "https://example.com/b")
    out = apply_filters(urls, include=[r"^https://other\.com/"])
    assert out == {}


def test_filter_does_not_mutate_input() -> None:
    urls = _u("https://example.com/a", "https://example.com/b")
    snapshot = dict(urls)
    apply_filters(urls, exclude=[r"a"])
    assert urls == snapshot
