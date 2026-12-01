"""Tests for the extract-api CLI (Phase 15)."""

from __future__ import annotations

from pathlib import Path

import pytest
from bench.fixtures.build import build_rustdoc

from docscraper.extract_api import (
    ExtractAPIResult,
    _module_dir_for_url,
    _slugify_item,
    extract_api_for_tech,
)


def test_slugify_item_lowercases_and_replaces_chars() -> None:
    assert _slugify_item("My Method") == "my_method"
    assert _slugify_item("foo()") == "foo"
    assert _slugify_item("") == "item"
    # ``---`` is the literal three-dashes string; we strip ``_`` from
    # both ends, so the result is empty and the fallback ``item`` is
    # returned.
    assert _slugify_item("___") == "item"


def test_module_dir_for_url() -> None:
    assert _module_dir_for_url("https://docs.rs/tokio/1.0/tokio/index.html") == "index"
    assert _module_dir_for_url("https://example.com/foo/bar.html") == "bar"
    assert _module_dir_for_url("https://example.com/") == "root"


def test_extract_api_for_tech_writes_items(tmp_path: Path) -> None:
    build_rustdoc(tmp_path)
    html = (tmp_path / "docs_rs" / "module.html").read_text(encoding="utf-8")
    out_root = tmp_path / "out"
    result = extract_api_for_tech(
        tech="docs_rs",
        version="1.0",
        base_url="https://docs.rs/",
        out_root=out_root,
        source_url="https://docs.rs/foo/",
        source_html=html,
        adapter_name="rustdoc",
    )
    assert result.items_total >= 20
    assert result.items_written == result.items_total
    # Files on disk: 20 items + 1 module index.
    md_files = list(out_root.rglob("index.md"))
    assert len(md_files) >= 21


def test_extract_api_for_tech_persists_in_pages_table(tmp_path: Path) -> None:
    from docscraper.store import Store

    build_rustdoc(tmp_path)
    html = (tmp_path / "docs_rs" / "module.html").read_text(encoding="utf-8")
    out_root = tmp_path / "out"
    db_path = tmp_path / "store.sqlite"
    store = Store.open(db_path)
    try:
        extract_api_for_tech(
            tech="docs_rs",
            version="1.0",
            base_url="https://docs.rs/",
            out_root=out_root,
            source_url="https://docs.rs/foo/",
            source_html=html,
            adapter_name="rustdoc",
            store=store,
        )
        rows = store.fetchall(
            "SELECT tech, COUNT(*) c FROM pages WHERE tech = ? GROUP BY tech",
            ("docs_rs",),
        )
        assert rows[0]["c"] >= 20
    finally:
        store.close()


def test_extract_api_idempotent(tmp_path: Path) -> None:
    build_rustdoc(tmp_path)
    html = (tmp_path / "docs_rs" / "module.html").read_text(encoding="utf-8")
    out_root = tmp_path / "out"
    first = extract_api_for_tech(
        tech="docs_rs",
        version="1.0",
        base_url="https://docs.rs/",
        out_root=out_root,
        source_url="https://docs.rs/foo/",
        source_html=html,
        adapter_name="rustdoc",
    )
    second = extract_api_for_tech(
        tech="docs_rs",
        version="1.0",
        base_url="https://docs.rs/",
        out_root=out_root,
        source_url="https://docs.rs/foo/",
        source_html=html,
        adapter_name="rustdoc",
    )
    assert first.items_total == second.items_total
    # The second call sees all files already exist → 0 written.
    assert second.items_written == 0


def test_extract_api_handles_empty_corpus(tmp_path: Path) -> None:
    out_root = tmp_path / "out"
    result = extract_api_for_tech(
        tech="empty",
        version="1.0",
        base_url="https://example.com/",
        out_root=out_root,
    )
    assert result.items_total == 0
    assert result.items_written == 0


def test_extract_api_unknown_adapter_raises(tmp_path: Path) -> None:
    out_root = tmp_path / "out"
    with pytest.raises(ValueError, match="unknown api adapter"):
        extract_api_for_tech(
            tech="t",
            version="1.0",
            base_url="https://example.com/",
            out_root=out_root,
            source_url="https://example.com/",
            source_html="<html></html>",
            adapter_name="nope",
        )


def test_extract_api_module_index_lists_items(tmp_path: Path) -> None:
    build_rustdoc(tmp_path)
    html = (tmp_path / "docs_rs" / "module.html").read_text(encoding="utf-8")
    out_root = tmp_path / "out"
    extract_api_for_tech(
        tech="docs_rs",
        version="1.0",
        base_url="https://docs.rs/",
        out_root=out_root,
        source_url="https://docs.rs/foo/",
        source_html=html,
        adapter_name="rustdoc",
    )
    # Every module dir gets an index.md with a "items" header.
    index_files = list(out_root.rglob("index.md"))
    module_indexes = [p for p in index_files if "items" in p.read_text(encoding="utf-8")]
    assert module_indexes, "expected at least one module index"
