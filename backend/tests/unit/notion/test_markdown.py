"""Unit tests for the Markdown preparation helpers (Fase 33)."""

from __future__ import annotations

import pytest

from docscraper.notion.markdown import (
    chunk_markdown_for_notion,
    chunk_rich_text,
    prepare_markdown,
    strip_frontmatter,
)


def test_strip_frontmatter_returns_dict_and_body() -> None:
    text = "---\ntitle: Hi\ntech: react\n---\n# Body\n"
    fm, body = strip_frontmatter(text)
    assert fm == {"title": "Hi", "tech": "react"}
    assert body == "# Body\n"


def test_strip_frontmatter_passthrough_when_missing() -> None:
    text = "# No frontmatter\n"
    fm, body = strip_frontmatter(text)
    assert fm == {}
    assert body == text


def test_strip_frontmatter_handles_malformed_yaml() -> None:
    text = "---\n: not yaml\n---\nbody\n"
    fm, body = strip_frontmatter(text)
    # Malformed YAML -> empty dict, body keeps the original text
    # (the parser is defensive and never raises).
    assert fm == {}
    assert body == text


def test_prepare_markdown_strips_frontmatter() -> None:
    text = "---\ntitle: Hi\n---\n# Body\n"
    out = prepare_markdown(text)
    assert not out.startswith("---")
    assert "title" not in out
    assert out.strip() == "# Body"


def test_prepare_markdown_normalises_line_endings() -> None:
    text = "line1\r\nline2\r\n"
    out = prepare_markdown(text)
    assert "\r" not in out
    assert out.endswith("line2\n")


def test_prepare_markdown_strips_trailing_whitespace() -> None:
    text = "line1   \nline2\t\n"
    out = prepare_markdown(text)
    assert out == "line1\nline2\n"


def test_chunk_rich_text_no_split_when_short() -> None:
    assert chunk_rich_text("hello", max_len=100) == ["hello"]


def test_chunk_rich_text_empty() -> None:
    assert chunk_rich_text("", max_len=100) == []


def test_chunk_rich_text_paragraph_boundary() -> None:
    text = "para1\n\npara2\n\npara3" + ("x" * 2000)
    chunks = chunk_rich_text(text, max_len=100)
    assert len(chunks) >= 2
    assert all(len(c) <= 100 for c in chunks)


def test_chunk_rich_text_hard_split_when_no_boundary() -> None:
    text = "a" * 250
    chunks = chunk_rich_text(text, max_len=100)
    assert len(chunks) == 3
    assert chunks == ["a" * 100, "a" * 100, "a" * 50]


def test_chunk_markdown_short_returns_single_chunk() -> None:
    text = "# Title\n\nHello"
    assert chunk_markdown_for_notion(text) == [text]


def test_chunk_markdown_splits_large_paragraphs() -> None:
    # Single huge paragraph: char_cap = 100 * 100 = 10_000, so a 50k
    # block must be split.
    text = "word " * 10_000
    chunks = chunk_markdown_for_notion(text, max_blocks=10, max_rich_text=100)
    assert len(chunks) > 1


def test_chunk_markdown_splits_many_paragraphs() -> None:
    # char_cap = max_blocks * max_rich_text. With max_blocks=5 and
    # max_rich_text=200, char_cap = 1000. 50 paragraphs at 20 chars
    # each = ~1000 chars (counting separators), right at the cap,
    # so we add a few more to force a split.
    paragraphs = [f"# Heading {i}\n\nBody {i}\n" for i in range(60)]
    text = "\n\n".join(paragraphs)
    chunks = chunk_markdown_for_notion(text, max_blocks=5, max_rich_text=200)
    assert len(chunks) > 1
    # Each chunk must respect the block cap (no chunk has more than
    # ``max_blocks`` paragraphs when paragraphs are short).
    for chunk in chunks:
        n_paragraphs = len([p for p in chunk.split("\n\n") if p.strip()])
        assert n_paragraphs <= 5


if __name__ == "__main__":  # pragma: no cover
    pytest.main([__file__, "-q"])
