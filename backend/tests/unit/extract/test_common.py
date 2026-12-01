"""Tests for the default cruft-removal selectors."""

from __future__ import annotations

from docscraper.extract.common import (
    BREADCRUMB_SELECTORS,
    DEFAULT_CONTENT_SELECTOR,
    DEFAULT_REMOVE_SELECTORS,
)


def test_remove_selectors_includes_common_cruft() -> None:
    assert "nav" in DEFAULT_REMOVE_SELECTORS
    assert "footer" in DEFAULT_REMOVE_SELECTORS
    assert "aside" in DEFAULT_REMOVE_SELECTORS
    # Cookie / consent banners
    assert any("cookie" in s for s in DEFAULT_REMOVE_SELECTORS)
    # Edit-this-page links
    assert any("edit" in s for s in DEFAULT_REMOVE_SELECTORS)


def test_content_selector_is_comma_separated() -> None:
    parts = [p.strip() for p in DEFAULT_CONTENT_SELECTOR.split(",")]
    assert "main" in parts
    assert "article" in parts
    assert "[role=main]" in parts


def test_breadcrumb_selectors_have_aria_fallback() -> None:
    assert any("aria-label" in s for s in BREADCRUMB_SELECTORS)
    assert any("BreadcrumbList" in s for s in BREADCRUMB_SELECTORS)
    assert any(".breadcrumb" in s for s in BREADCRUMB_SELECTORS)
