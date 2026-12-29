"""Tests for the LinkMap and anchor extraction (Phase 12)."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

import pytest

from docscraper.core.models import Page, PageStatus, new_id
from docscraper.links.link_map import (
    LinkMap,
    build_link_map,
    extract_anchors,
    extract_anchors_from_file,
)


def _page(*, source_url: str, markdown_path: str | None, tech: str = "actix") -> Page:
    now = datetime(2026, 10, 11, tzinfo=UTC)
    return Page(
        id=new_id(),
        tech=tech,
        version="1.0",
        source_url=source_url,  # type: ignore[arg-type]
        status=PageStatus.SCRAPED,
        markdown_path=markdown_path,
        scraped_at=now,
        created_at=now,
        updated_at=now,
    )


# ---------------------------------------------------------------------------
# build_link_map
# ---------------------------------------------------------------------------


def test_build_link_map_indexes_canonical_urls() -> None:
    pages = [
        _page(
            source_url="https://actix.rs/docs/intro/",
            markdown_path="/out/actix/1.0/docs/intro/index.md",
        ),
        _page(
            source_url="https://actix.rs/docs/usage/",
            markdown_path="/out/actix/1.0/docs/usage/index.md",
        ),
    ]
    m = build_link_map(pages, base_url="https://actix.rs")
    assert m.get("https://actix.rs/docs/intro/") == Path("/out/actix/1.0/docs/intro/index.md")
    assert len(m) == 2


def test_build_link_map_skips_pages_without_markdown() -> None:
    pages = [
        _page(
            source_url="https://actix.rs/docs/intro/",
            markdown_path=None,
        ),
    ]
    m = build_link_map(pages)
    assert len(m) == 0


def test_build_link_map_ignores_duplicates() -> None:
    pages = [
        _page(
            source_url="https://actix.rs/docs/intro/",
            markdown_path="/out/actix/1.0/docs/intro/index.md",
        ),
        _page(
            source_url="https://actix.rs/docs/intro/",
            markdown_path="/out/actix/1.0/docs/intro-2/index.md",
        ),
    ]
    m = build_link_map(pages)
    assert len(m) == 1


def test_build_link_map_drops_query_for_match() -> None:
    pages = [
        _page(
            source_url="https://actix.rs/docs/intro/",
            markdown_path="/out/actix/1.0/docs/intro/index.md",
        ),
    ]
    m = build_link_map(pages, base_url="https://actix.rs")
    # The query string is dropped from the stored key, so lookups with
    # ?utm=… still match.
    assert m.get("https://actix.rs/docs/intro/?utm=1") == Path("/out/actix/1.0/docs/intro/index.md")


# ---------------------------------------------------------------------------
# LinkMap.resolve
# ---------------------------------------------------------------------------


def _map_with(pages: list[tuple[str, str]], base_url: str = "https://actix.rs") -> LinkMap:
    return build_link_map(
        [_page(source_url=u, markdown_path=p) for u, p in pages],
        base_url=base_url,
    )


def test_resolve_internal_absolute_url(tmp_path: Path) -> None:
    m = _map_with(
        [
            ("https://actix.rs/docs/intro/", "/out/actix/1.0/docs/intro/index.md"),
        ]
    )
    from_md = Path("/out/actix/1.0/docs/usage/index.md")
    resolved = m.resolve("https://actix.rs/docs/intro/", from_md=from_md)
    assert resolved is not None
    assert resolved.relative_path == "../intro/index.md"


def test_resolve_external_url_returns_none(tmp_path: Path) -> None:
    m = _map_with([("https://actix.rs/docs/intro/", "/out/actix/1.0/docs/intro/index.md")])
    from_md = Path("/out/actix/1.0/docs/usage/index.md")
    assert m.resolve("https://google.com/foo", from_md=from_md) is None


def test_resolve_mailto_returns_none() -> None:
    m = _map_with([("https://actix.rs/x/", "/out/actix/1.0/x/index.md")])
    from_md = Path("/out/actix/1.0/y/index.md")
    assert m.resolve("mailto:foo@example.com", from_md=from_md) is None
    assert m.resolve("tel:+1234567890", from_md=from_md) is None
    assert m.resolve("javascript:void(0)", from_md=from_md) is None
    assert m.resolve("data:image/png;base64,AAAA", from_md=from_md) is None


def test_resolve_anchor_only_returns_empty_path() -> None:
    m = _map_with([("https://actix.rs/x/", "/out/actix/1.0/x/index.md")])
    from_md = Path("/out/actix/1.0/x/index.md")
    resolved = m.resolve("#section", from_md=from_md)
    assert resolved is not None
    assert resolved.relative_path == ""
    assert resolved.anchor == "section"


def test_resolve_internal_with_query() -> None:
    m = _map_with([("https://actix.rs/docs/intro/", "/out/actix/1.0/docs/intro/index.md")])
    from_md = Path("/out/actix/1.0/docs/usage/index.md")
    resolved = m.resolve("https://actix.rs/docs/intro/?utm=1", from_md=from_md)
    assert resolved is not None
    assert resolved.relative_path == "../intro/index.md"
    assert resolved.anchor is None


def test_resolve_unmapped_internal_returns_none() -> None:
    m = _map_with([("https://actix.rs/docs/intro/", "/out/actix/1.0/docs/intro/index.md")])
    from_md = Path("/out/actix/1.0/docs/usage/index.md")
    assert m.resolve("https://actix.rs/docs/unknown/", from_md=from_md) is None


def test_resolve_relative_path_self_link(tmp_path: Path) -> None:
    m = _map_with([("https://actix.rs/docs/intro/", "/out/actix/1.0/docs/intro/index.md")])
    from_md = Path("/out/actix/1.0/docs/intro/index.md")
    resolved = m.resolve("https://actix.rs/docs/intro/", from_md=from_md)
    assert resolved is not None
    assert resolved.relative_path == "index.md"


def test_resolve_path_under_base() -> None:
    m = _map_with([("https://actix.rs/api/foo/", "/out/actix/1.0/api/foo/index.md")])
    from_md = Path("/out/actix/1.0/index.md")
    resolved = m.resolve("https://actix.rs/api/foo/", from_md=from_md)
    assert resolved is not None
    assert resolved.relative_path == "api/foo/index.md"


def test_resolve_with_anchor_canonicalisation(tmp_path: Path) -> None:
    target_md = Path("/out/actix/1.0/docs/intro/index.md")
    pages = [_page(source_url="https://actix.rs/docs/intro/", markdown_path=str(target_md))]
    m = build_link_map(
        pages,
        base_url="https://actix.rs",
        anchor_maps={str(target_md): {"x": "x", "x-2": "x-2"}},
    )
    from_md = Path("/out/actix/1.0/docs/usage/index.md")
    resolved = m.resolve("https://actix.rs/docs/intro/#x-2", from_md=from_md)
    assert resolved is not None
    assert resolved.anchor == "x-2"
    assert resolved.relative_path == "../intro/index.md"


# ---------------------------------------------------------------------------
# extract_anchors
# ---------------------------------------------------------------------------


def test_extract_anchors_simple() -> None:
    md = '<a id="intro"></a>\n# Intro\n'
    assert extract_anchors(md) == {"intro": "intro"}


def test_extract_anchors_from_html_attribute() -> None:
    md = '<h2 id="install">Install</h2>\n'
    assert extract_anchors(md) == {"install": "install"}


def test_extract_anchors_pandoc_header() -> None:
    md = "## Install {#install}\n## Usage {#usage}\n"
    anchors = extract_anchors(md)
    assert anchors == {"install": "install", "usage": "usage"}


def test_extract_anchors_collision() -> None:
    md = '<a id="x"></a>\n## First\n\n<a id="x-2"></a>\n## Second\n\n<a id="x-3"></a>\n## Third\n'
    anchors = extract_anchors(md)
    assert anchors == {"x": "x", "x-2": "x-2", "x-3": "x-3"}


def test_extract_anchors_dedup() -> None:
    md = '<a id="x"></a>\n<a id="x"></a>\n<a id="x"></a>\n'
    # Three occurrences: the canonical id for "x" is "x" (first wins)
    # and the second/third duplicate occurrences don't generate new
    # canonical ids.
    anchors = extract_anchors(md)
    assert anchors == {"x": "x"}


def test_extract_anchors_empty() -> None:
    assert extract_anchors("") == {}


def test_extract_anchors_from_file(tmp_path: Path) -> None:
    p = tmp_path / "page.md"
    p.write_text(
        '---\ntitle: X\n---\n\n<a id="intro"></a>\n# Intro\n',
        encoding="utf-8",
    )
    anchors = extract_anchors_from_file(p)
    assert anchors == {"intro": "intro"}


def test_resolve_same_directory_uses_actual_filename(tmp_path: Path) -> None:
    """Sibling notes keep their real name (not the hard-coded ``index.md``)."""
    m = _map_with(
        [
            ("https://actix.rs/docs/a/", str(tmp_path / "a.md")),
            ("https://actix.rs/docs/b/", str(tmp_path / "b.md")),
        ],
        base_url="https://actix.rs",
    )
    resolved = m.resolve("https://actix.rs/docs/b/", from_md=tmp_path / "a.md")
    assert resolved is not None
    assert resolved.relative_path == "b.md"
