"""Golden tests for the link rewriter (Phase 12).

Each test materialises a small HTML corpus in a temp directory,
configures the link map, runs the rewriter, and compares the result
against a snapshot under ``tests/golden/links/``.
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from docscraper.links import build_link_map, rewrite_markdown
from docscraper.links.link_map import extract_anchors_from_file
from docscraper.links.rewrite import RewriteResult

GOLDEN_DIR = Path(__file__).resolve().parents[2] / "golden" / "links"


def _iter_golden_names() -> list[str]:
    return sorted(p.stem for p in GOLDEN_DIR.rglob("*.html"))


@pytest.mark.parametrize("name", _iter_golden_names())
def test_link_rewrite_golden(name: str, tmp_path: Path) -> None:
    """Each golden HTML is rewritten against an auto-derived link map
    and the result must match the corresponding ``.expected.md``.
    """
    html_path = next(GOLDEN_DIR.rglob(f"{name}.html"))
    expected_path = html_path.with_suffix(".expected.md")
    md_input_path = html_path.with_suffix(".md")
    html = html_path.read_text(encoding="utf-8")
    md_input = md_input_path.read_text(encoding="utf-8") if md_input_path.exists() else html

    # Derive the link map from the HTML — every <a href> pointing at
    # another local page becomes an entry. For the test we just
    # build a self-referential map (one page) so the rewriter has
    # something to consult; we don't try to model the entire
    # corpus per case.
    from datetime import UTC, datetime

    from docscraper.core.models import Page, PageStatus, new_id

    now = datetime(2026, 10, 11, tzinfo=UTC)
    fake = Page(
        id=new_id(),
        tech="golden",
        version="1.0",
        source_url="https://golden.local/page/",  # type: ignore[arg-type]
        status=PageStatus.SCRAPED,
        markdown_path=str(tmp_path / "page.md"),
        scraped_at=now,
        created_at=now,
        updated_at=now,
    )
    link_map = build_link_map([fake], base_url="https://golden.local")

    # Write the input MD so the rewriter can read it via from_md.
    md_path = tmp_path / "page.md"
    md_path.write_text(md_input, encoding="utf-8")

    if os.environ.get("DOCSCRAPER_UPDATE_GOLDEN") == "1" or not expected_path.exists():
        result = rewrite_markdown(
            md_input,
            source_url="https://golden.local/page/",
            base_url="https://golden.local",
            link_map=link_map,
            from_md=md_path,
        )
        expected_path.write_text(result.markdown.rstrip() + "\n", encoding="utf-8")
        pytest.skip(f"{expected_path.name} updated")
    result = rewrite_markdown(
        md_input,
        source_url="https://golden.local/page/",
        base_url="https://golden.local",
        link_map=link_map,
        from_md=md_path,
    )
    actual = result.markdown.rstrip() + "\n"
    expected = expected_path.read_text(encoding="utf-8")
    assert actual == expected, (
        f"snapshot mismatch for {name}; rerun with DOCSCRAPER_UPDATE_GOLDEN=1"
    )
