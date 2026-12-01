"""Tests for the API-doc adapters (Phase 15)."""

from __future__ import annotations

from pathlib import Path

import pytest
from bench.fixtures.build import (
    build_javadoc,
    build_rustdoc,
    build_sphinx,
    build_typedoc,
)

from docscraper.extract.api_doc import (
    APIItem,
    JavadocAdapter,
    RustdocAdapter,
    SphinxAdapter,
    TypeDocAdapter,
    render_item_markdown,
    wrap_impls_as_details,
)


@pytest.fixture
def api_fixtures_root(tmp_path: Path) -> Path:
    build_rustdoc(tmp_path)
    build_javadoc(tmp_path)
    build_typedoc(tmp_path)
    build_sphinx(tmp_path)
    return tmp_path


# ---------------------------------------------------------------------------
# Rustdoc
# ---------------------------------------------------------------------------


def test_rustdoc_adapter_extracts_items(api_fixtures_root: Path) -> None:
    html = (api_fixtures_root / "docs_rs" / "module.html").read_text(encoding="utf-8")
    adapter = RustdocAdapter()
    items = adapter.extract_items(html, "https://docs.rs/tokio/1.0/tokio/index.html")
    assert len(items) >= 20
    first = items[0]
    assert first.name.startswith("item_")
    assert first.signature
    assert first.description
    # The fixture embeds a trait impl section per item.
    assert first.trait_impls
    assert first.module == "index.html"


def test_rustdoc_adapter_with_custom_selectors(api_fixtures_root: Path) -> None:
    html = (api_fixtures_root / "docs_rs" / "module.html").read_text(encoding="utf-8")
    adapter = RustdocAdapter(
        item_selector="section.method",
        signature_selector="pre.rust-example",
    )
    items = adapter.extract_items(html, "https://docs.rs/foo/1.0/foo/index.html")
    assert len(items) >= 1


# ---------------------------------------------------------------------------
# Javadoc
# ---------------------------------------------------------------------------


def test_javadoc_adapter_extracts_items(api_fixtures_root: Path) -> None:
    html = (api_fixtures_root / "javadoc" / "module.html").read_text(encoding="utf-8")
    adapter = JavadocAdapter()
    items = adapter.extract_items(html, "https://example.com/com/example/Class.html")
    assert len(items) >= 20
    assert items[0].kind == "method"
    assert items[0].name.startswith("item_")


# ---------------------------------------------------------------------------
# TypeDoc
# ---------------------------------------------------------------------------


def test_typedoc_adapter_extracts_items(api_fixtures_root: Path) -> None:
    html = (api_fixtures_root / "typedoc" / "module.html").read_text(encoding="utf-8")
    adapter = TypeDocAdapter()
    items = adapter.extract_items(html, "https://typedoc.org/mylib/index.html")
    assert len(items) >= 20
    assert items[0].name.startswith("item_")


# ---------------------------------------------------------------------------
# Sphinx
# ---------------------------------------------------------------------------


def test_sphinx_adapter_extracts_items(api_fixtures_root: Path) -> None:
    html = (api_fixtures_root / "sphinx" / "module.html").read_text(encoding="utf-8")
    adapter = SphinxAdapter()
    items = adapter.extract_items(html, "https://sphinx-doc.org/mymodule.html")
    assert len(items) >= 20
    assert items[0].name.startswith("item_")


# ---------------------------------------------------------------------------
# Rendering helpers
# ---------------------------------------------------------------------------


def test_wrap_impls_as_details_empty() -> None:
    assert wrap_impls_as_details([]) == ""


def test_wrap_impls_as_details_renders_list() -> None:
    out = wrap_impls_as_details(["impl Send for Foo", "impl Sync for Foo"])
    assert "<details>" in out
    assert "Send" in out
    assert "Sync" in out


def test_render_item_markdown_signature_only() -> None:
    item = APIItem(name="foo", kind="function", signature="fn foo() -> Bar")
    md = render_item_markdown(item)
    assert "```function" in md
    assert "fn foo() -> Bar" in md


def test_render_item_markdown_full() -> None:
    item = APIItem(
        name="foo",
        kind="function",
        signature="fn foo() -> Bar",
        description="Documentation.",
        trait_impls=["impl Send for foo"],
        examples=["foo();"],
    )
    md = render_item_markdown(item)
    assert "Documentation." in md
    assert "<details>" in md
    assert "Send" in md
    assert "Examples" in md
    assert "foo();" in md


def test_api_item_defaults() -> None:
    item = APIItem(name="bar")
    assert item.signature == ""
    assert item.description == ""
    assert item.examples == []
    assert item.trait_impls == []
    assert item.module == ""
    assert item.kind == "function"
