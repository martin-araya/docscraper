"""Tests for the run-links post-processing dedupe helper."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from docscraper.cli import _dedupe_run_markdowns
from docscraper.core.models import Page, PageStatus, new_id
from docscraper.core.run_logger import RunLogger
from docscraper.store import Store


def _page(*, url: str, order: int, markdown_path: Path, run_id: str) -> Page:
    now = datetime(2026, 11, 30, tzinfo=UTC)
    return Page(
        id=new_id(),
        tech="transbank",
        version="adhoc",
        source_url=url,  # type: ignore[arg-type]
        run_id=run_id,
        status=PageStatus.SCRAPED,
        order=order,
        markdown_path=str(markdown_path),
        created_at=now,
        updated_at=now,
    )


def test_dedupe_run_markdowns_keeps_canonical(tmp_path: Path) -> None:
    store = Store.open(tmp_path / "store.sqlite")
    out = tmp_path / "out"
    out.mkdir()
    first = out / "referencia.md"
    alias = out / "referencia-webpay.md"
    body = "# Webpay Plus\n\n" + ("Detail. " * 30) + "\n"
    first.write_text(f"---\nsource_url: https://a\n---\n{body}", encoding="utf-8")
    alias.write_text(f"---\nsource_url: https://b\n---\n{body}", encoding="utf-8")
    rlog = RunLogger("run-dup", log_path=tmp_path / "log.txt")
    try:
        store.pages.upsert(
            _page(url="https://example.com/referencia", order=0, markdown_path=first, run_id="r1")
        )
        store.pages.upsert(
            _page(
                url="https://example.com/referencia/webpay",
                order=1,
                markdown_path=alias,
                run_id="r1",
            )
        )
        removed = _dedupe_run_markdowns(store, out, "r1", rlog)
        pages = store.pages.list_for_run("r1")
    finally:
        store.close()

    assert len(removed) == 1
    assert first.exists()
    assert not alias.exists()
    assert pages[0].status is PageStatus.SCRAPED
    assert pages[1].status is PageStatus.DUPLICATE
    assert pages[1].markdown_path is None
    assert pages[1].error == f"duplicate_of:{pages[0].id}"


def test_dedupe_refuses_to_delete_outside_output_dir(tmp_path: Path) -> None:
    store = Store.open(tmp_path / "store.sqlite")
    out = tmp_path / "out"
    out.mkdir()
    outside = tmp_path / "outside.md"
    outside.write_text("# Same\n", encoding="utf-8")
    alias = out / "alias.md"
    alias.write_text("# Same\n", encoding="utf-8")
    rlog = RunLogger("run-outside", log_path=tmp_path / "log.txt")
    try:
        store.pages.upsert(
            _page(url="https://example.com/a", order=0, markdown_path=outside, run_id="r2")
        )
        store.pages.upsert(
            _page(url="https://example.com/b", order=1, markdown_path=alias, run_id="r2")
        )
        removed = _dedupe_run_markdowns(store, out, "r2", rlog)
    finally:
        store.close()
    assert removed == []
    assert outside.exists()
    assert alias.exists()
