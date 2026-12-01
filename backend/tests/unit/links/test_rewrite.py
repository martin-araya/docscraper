"""Tests for the Markdown link/image rewriter (Phase 12)."""

from __future__ import annotations

import sqlite3
from datetime import UTC, datetime
from pathlib import Path

import pytest

from docscraper.core.models import Page, PageStatus, new_id
from docscraper.links.link_map import LinkMap, build_link_map
from docscraper.links.rewrite import (
    BrokenLink,
    RewriteResult,
    rewrite_markdown,
)
from docscraper.store import Store


def _page(*, source_url: str, markdown_path: str) -> Page:
    now = datetime(2026, 10, 11, tzinfo=UTC)
    return Page(
        id=new_id(),
        tech="actix",
        version="1.0",
        source_url=source_url,  # type: ignore[arg-type]
        status=PageStatus.SCRAPED,
        markdown_path=markdown_path,
        scraped_at=now,
        created_at=now,
        updated_at=now,
    )


def _link_map_with(pages: list[Page]) -> LinkMap:
    return build_link_map(pages, base_url="https://actix.rs")


# ---------------------------------------------------------------------------
# Link rewriting
# ---------------------------------------------------------------------------


def test_rewrites_internal_link_to_relative_path() -> None:
    pages = [
        _page(
            source_url="https://actix.rs/docs/intro/",
            markdown_path="/out/actix/1.0/docs/intro/index.md",
        ),
    ]
    m = _link_map_with(pages)
    md = "See [the intro](https://actix.rs/docs/intro/) for details."
    from_md = Path("/out/actix/1.0/docs/usage/index.md")
    result = rewrite_markdown(
        md,
        source_url="https://actix.rs/docs/usage/",
        base_url="https://actix.rs",
        link_map=m,
        from_md=from_md,
    )
    assert result.internal_rewritten == 1
    assert "intro/index.md" in result.markdown
    assert "https://actix.rs/docs/intro/" not in result.markdown


def test_leaves_external_link_alone() -> None:
    pages = [
        _page(
            source_url="https://actix.rs/x/",
            markdown_path="/out/actix/1.0/x/index.md",
        ),
    ]
    m = _link_map_with(pages)
    md = "See [Google](https://google.com) for details."
    result = rewrite_markdown(
        md,
        source_url="https://actix.rs/x/",
        base_url="https://actix.rs",
        link_map=m,
    )
    assert result.internal_rewritten == 0
    assert "https://google.com" in result.markdown
    assert result.external_left == 1


def test_resolves_anchor_to_canonical_id() -> None:
    target_md = Path("/out/actix/1.0/docs/intro/index.md")
    pages = [
        _page(
            source_url="https://actix.rs/docs/intro/",
            markdown_path=str(target_md),
        ),
    ]
    m = build_link_map(
        pages,
        base_url="https://actix.rs",
        anchor_maps={str(target_md): {"x": "x"}},
    )
    md = "See [intro](https://actix.rs/docs/intro/#x)."
    result = rewrite_markdown(
        md,
        source_url="https://actix.rs/docs/usage/",
        base_url="https://actix.rs",
        link_map=m,
        from_md=Path("/out/actix/1.0/docs/usage/index.md"),
    )
    assert result.anchors_resolved >= 1
    assert "#x" in result.markdown


def test_records_broken_internal_link() -> None:
    m = _link_map_with(
        [_page(source_url="https://actix.rs/x/", markdown_path="/out/actix/1.0/x/index.md")]
    )
    md = "See [missing](https://actix.rs/missing/)."
    result = rewrite_markdown(
        md,
        source_url="https://actix.rs/x/",
        base_url="https://actix.rs",
        link_map=m,
        from_md=Path("/out/actix/1.0/x/index.md"),
    )
    assert any(b.reason == "not_in_link_map" for b in result.broken_internal)


def test_mailto_left_alone() -> None:
    m = _link_map_with(
        [_page(source_url="https://actix.rs/x/", markdown_path="/out/actix/1.0/x/index.md")]
    )
    md = "Contact [me](mailto:foo@example.com)."
    result = rewrite_markdown(
        md,
        source_url="https://actix.rs/x/",
        base_url="https://actix.rs",
        link_map=m,
    )
    assert "mailto:foo@example.com" in result.markdown


def test_data_url_image_left_alone() -> None:
    m = _link_map_with(
        [_page(source_url="https://actix.rs/x/", markdown_path="/out/actix/1.0/x/index.md")]
    )
    md = "![alt](data:image/png;base64,AAAA)"
    result = rewrite_markdown(
        md,
        source_url="https://actix.rs/x/",
        base_url="https://actix.rs",
        link_map=m,
    )
    assert "data:image/png;base64,AAAA" in result.markdown
    assert result.internal_rewritten == 0


def test_query_string_stripped_from_match() -> None:
    pages = [
        _page(
            source_url="https://actix.rs/docs/intro/",
            markdown_path="/out/actix/1.0/docs/intro/index.md",
        ),
    ]
    m = _link_map_with(pages)
    md = "See [intro](https://actix.rs/docs/intro/?utm=1)."
    result = rewrite_markdown(
        md,
        source_url="https://actix.rs/docs/usage/",
        base_url="https://actix.rs",
        link_map=m,
        from_md=Path("/out/actix/1.0/docs/usage/index.md"),
    )
    assert result.internal_rewritten == 1


def test_preserves_frontmatter() -> None:
    m = _link_map_with(
        [_page(source_url="https://actix.rs/x/", markdown_path="/out/actix/1.0/x/index.md")]
    )
    md = "---\ntitle: x\nsource_url: https://actix.rs/x/\n---\n\nSee [home](https://actix.rs/x/).\n"
    result = rewrite_markdown(
        md,
        source_url="https://actix.rs/x/",
        base_url="https://actix.rs",
        link_map=m,
    )
    assert result.markdown.startswith("---\n")
    assert "title: x" in result.markdown


def test_image_mode_absolute_preserves_src() -> None:
    m = _link_map_with(
        [_page(source_url="https://actix.rs/x/", markdown_path="/out/actix/1.0/x/index.md")]
    )
    md = "![logo](https://actix.rs/logo.png)"
    result = rewrite_markdown(
        md,
        source_url="https://actix.rs/x/",
        base_url="https://actix.rs",
        link_map=m,
        image_mode="absolute",
    )
    assert "https://actix.rs/logo.png" in result.markdown
    assert result.internal_rewritten == 0  # images aren't counted as link rewrites


def test_image_mode_download_raises_when_http_missing() -> None:
    m = _link_map_with(
        [_page(source_url="https://actix.rs/x/", markdown_path="/out/actix/1.0/x/index.md")]
    )
    with pytest.raises(ValueError, match="download"):
        rewrite_markdown(
            "![a](https://actix.rs/a.png)",
            source_url="https://actix.rs/x/",
            base_url="https://actix.rs",
            link_map=m,
            image_mode="download",
            asset_dir=Path("/tmp/assets"),
        )


def test_image_mode_download_uses_http_mock(tmp_path: Path) -> None:
    """When ``http`` returns 200 + bytes, the asset is written to disk
    and the src is rewritten to a relative path."""
    from docscraper.http.client import FetchResult

    class _FakeHttp:
        def fetch_sync(self, url, headers=None):  # type: ignore[no-untyped-def]
            return FetchResult(
                status=200,
                url=url,
                final_url=url,
                body=b"fake-image-bytes",
                etag=None,
                last_modified=None,
                content_type="image/png",
                content_encoding=None,
                duration_ms=1.0,
                from_cache=False,
                attempts=1,
                bytes_downloaded=len(b"fake-image-bytes"),
            )

    m = _link_map_with(
        [_page(source_url="https://actix.rs/x/", markdown_path="/out/actix/1.0/x/index.md")]
    )
    asset_dir = tmp_path / "assets"
    md = "![logo](https://actix.rs/logo.png)"
    result = rewrite_markdown(
        md,
        source_url="https://actix.rs/x/",
        base_url="https://actix.rs",
        link_map=m,
        image_mode="download",
        asset_dir=asset_dir,
        http=_FakeHttp(),  # type: ignore[arg-type]
    )
    assert len(result.downloaded_images) == 1
    # The src is rewritten to a relative path under ``_assets/``.
    assert "logo.png" not in result.markdown
    # The file was written under asset_dir.
    on_disk = list(asset_dir.iterdir())
    assert len(on_disk) == 1
    assert on_disk[0].suffix == ".png"


def test_image_mode_download_is_idempotent(tmp_path: Path) -> None:
    """A second run with the same URL finds the existing asset in the
    store and does not re-download."""
    from docscraper.http.client import FetchResult

    class _FakeHttp:
        def fetch_sync(self, url, headers=None):  # type: ignore[no-untyped-def]
            return FetchResult(
                status=200,
                url=url,
                final_url=url,
                body=b"same",
                etag=None,
                last_modified=None,
                content_type="image/png",
                content_encoding=None,
                duration_ms=1.0,
                from_cache=False,
                attempts=1,
                bytes_downloaded=4,
            )

    m = _link_map_with(
        [_page(source_url="https://actix.rs/x/", markdown_path="/out/actix/1.0/x/index.md")]
    )
    asset_dir = tmp_path / "assets"
    store = Store.open(tmp_path / "store.sqlite")
    try:
        from_md = Path("/out/actix/1.0/x/index.md")
        first = rewrite_markdown(
            "![a](https://actix.rs/a.png)",
            source_url="https://actix.rs/x/",
            base_url="https://actix.rs",
            link_map=m,
            image_mode="download",
            asset_dir=asset_dir,
            http=_FakeHttp(),  # type: ignore[arg-type]
            assets=store.assets,
            tech="actix",
            version="1.0",
            from_md=from_md,
        )
        # Second call should not re-download (the asset is in the store).
        second = rewrite_markdown(
            "![a](https://actix.rs/a.png)",
            source_url="https://actix.rs/x/",
            base_url="https://actix.rs",
            link_map=m,
            image_mode="download",
            asset_dir=asset_dir,
            http=_FakeHttp(),  # type: ignore[arg-type]
            assets=store.assets,
            tech="actix",
            version="1.0",
            from_md=from_md,
        )
        # Same content, same SHA — only one file on disk.
        on_disk = list(asset_dir.iterdir())
        assert len(on_disk) == 1
        # Both calls report 1 downloaded image (semantically the same
        # asset is "served" from the cache).
        assert len(first.downloaded_images) == 1
        assert len(second.downloaded_images) == 1
    finally:
        store.close()


def test_rewrite_image_with_title_preserves_title() -> None:
    m = _link_map_with(
        [_page(source_url="https://actix.rs/x/", markdown_path="/out/actix/1.0/x/index.md")]
    )
    md = '![logo](https://actix.rs/logo.png "the logo")'
    result = rewrite_markdown(
        md,
        source_url="https://actix.rs/x/",
        base_url="https://actix.rs",
        link_map=m,
        image_mode="absolute",
    )
    assert '"the logo"' in result.markdown
