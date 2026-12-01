"""Tests for the frontmatter renderer (Phase 11)."""

from __future__ import annotations

from datetime import UTC, datetime

import yaml

from docscraper.convert import ConvertResult
from docscraper.frontmatter.model import Frontmatter
from docscraper.frontmatter.render import prepend, prepend_convert_result, render_frontmatter


def _fm(**overrides: object) -> Frontmatter:
    base: dict[str, object] = {
        "title": "Intro",
        "source_url": "https://actix.rs/docs/intro/",
        "tech": "actix",
        "version": "1.0",
        "scraped_at": datetime(2026, 10, 11, 12, 30, 45, tzinfo=UTC),
        "content_hash": "abc123",
        "breadcrumbs": ["Docs"],
        "parent": "docs/index.md",
        "order": 2,
        "license": "MIT",
    }
    base.update(overrides)
    return Frontmatter(**base)  # type: ignore[arg-type]


def test_envelope_is_yaml_between_fences() -> None:
    block = render_frontmatter(_fm())
    assert block.startswith("---\n")
    assert block.endswith("---\n")
    # The body between the fences parses as YAML.
    body = block.split("---\n", 2)[1]
    parsed = yaml.safe_load(body)
    assert isinstance(parsed, dict)
    assert parsed["title"] == "Intro"
    assert parsed["tech"] == "actix"


def test_yaml_is_loadable() -> None:
    block = render_frontmatter(_fm())
    body = block.split("---\n", 2)[1]
    parsed = yaml.safe_load(body)
    assert parsed["title"] == "Intro"
    assert parsed["source_url"] == "https://actix.rs/docs/intro/"
    assert parsed["license"] == "MIT"
    assert parsed["breadcrumbs"] == ["Docs"]
    assert parsed["order"] == 2


def test_datetime_serialised_iso8601() -> None:
    block = render_frontmatter(_fm())
    body = block.split("---\n", 2)[1]
    parsed = yaml.safe_load(body)
    scraped = parsed["scraped_at"]
    # The renderer may emit either "+00:00" or "Z"; accept both.
    assert scraped.startswith("2026-10-11T12:30:45")
    assert scraped.endswith(("+00:00", "Z"))


def test_keys_preserve_declaration_order() -> None:
    block = render_frontmatter(_fm())
    body = block.split("---\n", 2)[1]
    keys = [line.split(":", 1)[0] for line in body.splitlines() if ":" in line]
    assert keys[0] == "title"
    assert "source_url" in keys
    assert "tech" in keys


def test_extra_keys_merged_at_root() -> None:
    fm = _fm(extra={"phase": 11, "reviewed": True})
    block = render_frontmatter(fm)
    body = block.split("---\n", 2)[1]
    parsed = yaml.safe_load(body)
    assert parsed["phase"] == 11
    assert parsed["reviewed"] is True


def test_unicode_passes_through() -> None:
    fm = _fm(title="Müller — Introducción")
    block = render_frontmatter(fm)
    assert "Müller" in block


def test_prepend_combines_block_and_markdown() -> None:
    fm = _fm()
    md = "# Hello\n\nWorld\n"
    out = prepend(md, fm)
    assert out.startswith("---\n")
    assert "# Hello" in out
    # The block and the body are separated by exactly one blank line.
    assert "\n---\n\n# Hello" in out


def test_prepend_strips_leading_blank_lines_from_body() -> None:
    fm = _fm()
    md = "\n\n# Hello\n"
    out = prepend(md, fm)
    body_start = out.find("\n# Hello")
    assert body_start != -1
    # No triple blank line between block and body.
    assert "\n\n\n" not in out


def test_prepend_handles_empty_body() -> None:
    fm = _fm()
    out = prepend("", fm)
    assert out.startswith("---\n")
    assert out.rstrip().endswith("---")


def test_prepend_handles_body_starting_with_heading() -> None:
    fm = _fm()
    md = "# Heading\ntext\n"
    out = prepend(md, fm)
    # The block ends with a newline; the body should follow on the next
    # line, NOT after a blank line.
    assert out.endswith("# Heading\ntext\n")


def test_prepend_convert_result_uses_markdown_attr() -> None:
    from docscraper.convert import ConvertStats

    fm = _fm()
    result = ConvertResult(markdown="# Hi\n", stats=ConvertStats())
    out = prepend_convert_result(result, fm)
    assert out.startswith("---\n")
    assert "# Hi" in out
