"""Tests for the frontmatter parser (Phase 24)."""

from __future__ import annotations

from docscraper.frontmatter import parse_frontmatter


def test_parse_frontmatter_returns_dict_and_body() -> None:
    text = "---\ntitle: Hello\ntech: actix\n---\n# Body\n"
    fm, body = parse_frontmatter(text)
    assert fm == {"title": "Hello", "tech": "actix"}
    assert body == "# Body\n"


def test_parse_frontmatter_no_block_returns_empty() -> None:
    text = "# Just markdown\n\nNo block.\n"
    fm, body = parse_frontmatter(text)
    assert fm == {}
    assert body == text


def test_parse_frontmatter_malformed_returns_empty() -> None:
    text = "---\n: invalid yaml [\n---\nbody"
    fm, body = parse_frontmatter(text)
    assert fm == {}
    # Body still contains the original text (safe fallback).
    assert body == text


def test_parse_frontmatter_non_dict_yaml_returns_empty() -> None:
    text = "---\n- a\n- b\n---\nbody"
    fm, body = parse_frontmatter(text)
    assert fm == {}
    assert body == text


def test_parse_frontmatter_empty_block() -> None:
    text = "---\n\n---\nbody"
    fm, body = parse_frontmatter(text)
    assert fm == {}
    assert body == "body"


def test_parse_frontmatter_unicode_content() -> None:
    text = "---\ntitle: ¡Hola!\n---\n# Hola\n"
    fm, body = parse_frontmatter(text)
    assert fm == {"title": "¡Hola!"}
    assert body == "# Hola\n"
