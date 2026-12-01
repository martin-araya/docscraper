"""Tests for the split-pages CLI (Phase 14)."""

from __future__ import annotations

from pathlib import Path

import pytest

from docscraper.split_pages import (
    slugify_heading,
    split_corpus,
    split_markdown,
)


def test_slugify_heading_lowercases_and_replaces_spaces() -> None:
    # The Fase 11 normalizer replaces ``?`` with ``_``; see
    # ``tests/unit/layout/test_paths.py::test_normalize_replaces_forbidden_chars``.
    assert slugify_heading("What's Next?") == "what's-next_"
    assert slugify_heading("Hello World") == "hello-world"


def test_split_markdown_returns_none_for_short_page() -> None:
    md = "# Title\n\nbody\n"
    result = split_markdown(md, slug_for=slugify_heading, base_dir=Path("/tmp"), original_slug="x")
    assert result is None


def test_split_markdown_returns_none_for_single_h2() -> None:
    md = "# Title\n\n## Only\n\nbody\n"
    result = split_markdown(md, slug_for=slugify_heading, base_dir=Path("/tmp"), original_slug="x")
    assert result is None


def test_split_markdown_writes_subpages_and_toc(tmp_path: Path) -> None:
    md = "# Title\n\nintro\n\n## First\n\nbody1\n\n## Second\n\nbody2\n\n## Third\n\nbody3\n"
    result = split_markdown(md, slug_for=slugify_heading, base_dir=tmp_path, original_slug="page")
    assert result is not None
    assert result.headings == 3
    # 3 sub-pages + 1 index.
    assert len(result.pages) == 3
    # The index.md exists.
    assert (tmp_path / "page" / "index.md").exists()
    toc = (tmp_path / "page" / "index.md").read_text(encoding="utf-8")
    assert "## Contents" in toc
    assert "[First]" in toc
    assert "[Second]" in toc
    assert "[Third]" in toc
    # The sub-pages have the section bodies.
    first = (tmp_path / "page" / "first" / "index.md").read_text(encoding="utf-8")
    assert "body1" in first
    second = (tmp_path / "page" / "second" / "index.md").read_text(encoding="utf-8")
    assert "body2" in second
    third = (tmp_path / "page" / "third" / "index.md").read_text(encoding="utf-8")
    assert "body3" in third


def test_split_corpus_skips_short_pages(tmp_path: Path) -> None:
    base = tmp_path / "micronaut" / "4.0"
    short = base / "short"
    short.mkdir(parents=True)
    (short / "index.md").write_text("# Short\n\nbody\n", encoding="utf-8")
    results = split_corpus(out_root=tmp_path, tech="micronaut", version="4.0", max_headings=4)
    assert results == []


def test_split_corpus_splits_long_page(tmp_path: Path) -> None:
    base = tmp_path / "micronaut" / "4.0"
    page_dir = base / "long-page"
    page_dir.mkdir(parents=True)
    md = "# Long\n\nintro\n\n## A\n\na\n\n## B\n\nb\n\n## C\n\nc\n\n## D\n\nd\n\n## E\n\ne\n"
    (page_dir / "index.md").write_text(md, encoding="utf-8")
    results = split_corpus(out_root=tmp_path, tech="micronaut", version="4.0", max_headings=4)
    assert len(results) == 1
    assert results[0].headings == 5
    # The 5 sub-pages + the TOC.
    assert (page_dir / "a" / "index.md").exists()
    assert (page_dir / "e" / "index.md").exists()
    # The original index.md is now a TOC.
    toc = (page_dir / "index.md").read_text(encoding="utf-8")
    assert "## Contents" in toc


def test_split_corpus_is_idempotent(tmp_path: Path) -> None:
    base = tmp_path / "t" / "1.0"
    page_dir = base / "p"
    page_dir.mkdir(parents=True)
    md = "# T\n\n## A\n\na\n\n## B\n\nb\n\n## C\n\nc\n\n## D\n\nd\n"
    (page_dir / "index.md").write_text(md, encoding="utf-8")
    first = split_corpus(out_root=tmp_path, tech="t", version="1.0", max_headings=2)
    assert len(first) == 1
    # Second run: the index.md now has "## Contents" → skip.
    second = split_corpus(out_root=tmp_path, tech="t", version="1.0", max_headings=2)
    assert second == []


def test_split_corpus_returns_empty_for_missing_tech(tmp_path: Path) -> None:
    assert split_corpus(out_root=tmp_path, tech="nope", version="1.0") == []
