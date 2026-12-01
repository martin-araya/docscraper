"""Unit tests for file layout strategies and URL-to-target path mapping."""

from __future__ import annotations

import pytest

from docscraper.crawl.plan import build_crawl_plan
from docscraper.layout.strategy import (
    LayoutMode,
    clean_slug_segment,
    compute_page_target,
    slug_from_relative_path,
)


def test_clean_slug_segment() -> None:
    assert clean_slug_segment("simple") == "simple"
    assert clean_slug_segment("with spaces and:colons") == "with-spaces-and_colons"
    assert clean_slug_segment("<forbidden>*?") == "forbidden"
    assert clean_slug_segment("<<<>>>") == "index"


def test_slug_from_relative_path() -> None:
    assert slug_from_relative_path("") == "index"
    assert slug_from_relative_path("docs/web/api/request") == "docs-web-api-request"
    assert slug_from_relative_path("/app/getting-started/") == "app-getting-started"


def test_compute_page_target_flat() -> None:
    # Root page
    assert compute_page_target("", LayoutMode.FLAT) == "index.md"
    # Nested pages become flat files with slugified filenames
    assert compute_page_target("app/getting-started", LayoutMode.FLAT) == "app-getting-started.md"
    assert (
        compute_page_target("docs/web/api/request/headers", LayoutMode.FLAT)
        == "docs-web-api-request-headers.md"
    )
    # No subdirectories created in flat mode
    target = compute_page_target("section/sub/page", "flat")
    assert "/" not in target
    assert target == "section-sub-page.md"


def test_compute_page_target_by_section() -> None:
    # Root
    assert compute_page_target("", LayoutMode.BY_SECTION) == "index.md"
    # Single segment
    assert compute_page_target("guide", LayoutMode.BY_SECTION) == "guide.md"
    # Deeper paths only have 1 folder level: section/rest-as-slug.md
    assert (
        compute_page_target("guide/routing/dynamic", LayoutMode.BY_SECTION)
        == "guide/routing-dynamic.md"
    )
    assert (
        compute_page_target("api/core/component/props", LayoutMode.BY_SECTION)
        == "api/core-component-props.md"
    )


def test_compute_page_target_numbered() -> None:
    assert compute_page_target("", LayoutMode.NUMBERED, index=1) == "001-index.md"
    assert (
        compute_page_target("getting-started", LayoutMode.NUMBERED, index=2)
        == "002-getting-started.md"
    )
    assert (
        compute_page_target("docs/api/fetch", LayoutMode.NUMBERED, index=15)
        == "015-docs-api-fetch.md"
    )


def test_compute_page_target_nested() -> None:
    assert compute_page_target("", LayoutMode.NESTED) == "index.md"
    assert compute_page_target("guide", LayoutMode.NESTED) == "guide/index.md"
    assert compute_page_target("docs/api/request", LayoutMode.NESTED) == "docs/api/request/index.md"


def test_compute_page_target_hierarchical() -> None:
    # Leaf page
    assert (
        compute_page_target("docs/intro", LayoutMode.HIERARCHICAL, has_descendants=False)
        == "docs/intro.md"
    )
    # Branch page with descendants
    assert (
        compute_page_target("docs/intro", LayoutMode.HIERARCHICAL, has_descendants=True)
        == "docs/intro/index.md"
    )


def test_build_crawl_plan_with_flat_layout() -> None:
    seed = "https://example.com/docs"
    urls = [
        "https://example.com/docs",
        "https://example.com/docs/guide",
        "https://example.com/docs/guide/start",
        "https://example.com/docs/api/client",
    ]

    plan = build_crawl_plan(seed, urls, layout_mode="flat")
    assert plan.layout_mode == "flat"

    targets = [p.target_file for p in plan.pages]
    # In flat mode, every single file must have NO forward slash
    for t in targets:
        assert "/" not in t
        assert t.endswith(".md")

    assert "index.md" in targets
    assert "guide.md" in targets
    assert "guide-start.md" in targets
    assert "api-client.md" in targets


def test_build_crawl_plan_with_by_section_layout() -> None:
    seed = "https://example.com/docs"
    urls = [
        "https://example.com/docs",
        "https://example.com/docs/guide/start/tutorial",
        "https://example.com/docs/api/client/methods",
    ]

    plan = build_crawl_plan(seed, urls, layout_mode="by-section")
    assert plan.layout_mode == "by-section"

    mapping = {p.url: p.target_file for p in plan.pages}
    assert mapping["https://example.com/docs"] == "index.md"
    assert mapping["https://example.com/docs/guide/start/tutorial"] == "guide/start-tutorial.md"
    assert mapping["https://example.com/docs/api/client/methods"] == "api/client-methods.md"
