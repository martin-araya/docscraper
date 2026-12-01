"""Tests for content-duplicate detection."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from docscraper.core.models import Page, PageStatus, new_id
from docscraper.core.run_logger import RunLogger
from docscraper.crawl.runner import _apply_crawl_dedupe
from docscraper.quality.duplicates import (
    body_digest,
    count_duplicates,
    find_file_duplicates,
    find_markdown_duplicates,
)


def _page(
    *,
    url: str,
    order: int,
    markdown_path: str | None,
    status: PageStatus = PageStatus.SCRAPED,
) -> Page:
    now = datetime(2026, 11, 30, tzinfo=UTC)
    return Page(
        id=new_id(),
        tech="demo",
        version="adhoc",
        source_url=url,  # type: ignore[arg-type]
        status=status,
        order=order,
        markdown_path=markdown_path,
        created_at=now,
        updated_at=now,
    )


def _write(path: Path, body: str, *, source: str = "https://example.com") -> str:
    text = f"---\nsource_url: {source}\n---\n{body}"
    path.write_text(text, encoding="utf-8")
    return str(path)


def test_body_digest_ignores_frontmatter_and_line_endings(tmp_path: Path) -> None:
    a = tmp_path / "a.md"
    b = tmp_path / "b.md"
    a.write_text("---\nsource: a\n---\n# Title\n\nBody\n", encoding="utf-8")
    b.write_text("---\nsource: b\n---\n# Title\r\n\r\nBody\r\n", encoding="utf-8")
    assert body_digest(a.read_text(encoding="utf-8")) == body_digest(b.read_text(encoding="utf-8"))


def test_find_markdown_duplicates_keeps_first_by_order(tmp_path: Path) -> None:
    first = _page(url="https://example.com/a", order=0, markdown_path=None)
    second = _page(url="https://example.com/b", order=1, markdown_path=None)
    first_path = tmp_path / "a.md"
    second_path = tmp_path / "b.md"
    first.markdown_path = _write(first_path, "# Same\n\nBody\n", source=str(first.source_url))
    second.markdown_path = _write(second_path, "# Same\n\nBody\n", source=str(second.source_url))

    pairs = find_markdown_duplicates([second, first])
    assert len(pairs) == 1
    assert pairs[0].canonical.id == first.id
    assert pairs[0].duplicate.id == second.id
    assert count_duplicates([first, second]) == 1


def test_find_markdown_duplicates_skips_missing_and_different(tmp_path: Path) -> None:
    missing = _page(
        url="https://example.com/missing",
        order=1,
        markdown_path=str(tmp_path / "missing.md"),
    )
    first = _page(url="https://example.com/a", order=0, markdown_path=None)
    second = _page(url="https://example.com/b", order=2, markdown_path=None)
    first.markdown_path = _write(tmp_path / "a.md", "# One\n")
    second.markdown_path = _write(tmp_path / "b.md", "# Two\n")
    assert find_markdown_duplicates([missing, first, second]) == []


def test_count_duplicates_includes_already_marked(tmp_path: Path) -> None:
    marked = _page(
        url="https://example.com/alias",
        order=1,
        markdown_path=None,
        status=PageStatus.DUPLICATE,
    )
    assert count_duplicates([marked]) == 1


def test_find_file_duplicates_keeps_first_plan_entry(tmp_path: Path) -> None:
    (tmp_path / "first.md").write_text("# Same\n", encoding="utf-8")
    (tmp_path / "second.md").write_text("# Same\n", encoding="utf-8")
    (tmp_path / "other.md").write_text("# Other\n", encoding="utf-8")
    pairs = find_file_duplicates(
        tmp_path,
        [
            ("https://example.com/first", "first.md"),
            ("https://example.com/second", "second.md"),
            ("https://example.com/other", "other.md"),
        ],
    )
    assert len(pairs) == 1
    assert pairs[0].canonical_target == "first.md"
    assert pairs[0].duplicate_target == "second.md"
    assert pairs[0].canonical_url == "https://example.com/first"


def test_apply_crawl_dedupe_deletes_alias_and_logs(tmp_path: Path) -> None:
    from types import SimpleNamespace

    (tmp_path / "first.md").write_text("# Same\n", encoding="utf-8")
    (tmp_path / "second.md").write_text("# Same\n", encoding="utf-8")
    pages = [
        SimpleNamespace(url="https://example.com/first", target_file="first.md"),
        SimpleNamespace(url="https://example.com/second", target_file="second.md"),
    ]
    logger = RunLogger("crawl-demo", log_path=tmp_path / "crawl.log")
    duplicates = _apply_crawl_dedupe(tmp_path, pages, logger)  # type: ignore[arg-type]
    assert duplicates == [("https://example.com/second", "https://example.com/first")]
    assert (tmp_path / "first.md").exists()
    assert not (tmp_path / "second.md").exists()
    assert "Duplicado" in logger.read_log()
