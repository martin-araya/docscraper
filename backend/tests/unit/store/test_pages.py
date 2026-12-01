"""Tests for the PageRepository."""

from __future__ import annotations

import pytest

from docscraper.core.errors import NotFoundError
from docscraper.core.models import PageStatus


def test_upsert_inserts_new_page(store, make) -> None:
    page = make.page()
    stored = store.pages.upsert(page)
    assert stored.id == page.id
    assert stored.status is PageStatus.SCRAPED
    assert stored.breadcrumbs == []


def test_upsert_updates_existing_page(store, make) -> None:
    page = make.page(run_id="run-1", content_hash="h1")
    store.pages.upsert(page)
    updated = page.model_copy(update={"content_hash": "h2", "title": "Learn React"})
    stored = store.pages.upsert(updated)
    assert stored.id == page.id
    assert stored.content_hash == "h2"
    assert stored.title == "Learn React"


def test_upsert_preserves_id_on_conflict(store, make) -> None:
    p1 = make.page(source_url="https://react.dev/x", run_id="run-1")
    store.pages.upsert(p1)
    p2 = make.page(source_url="https://react.dev/x", run_id="run-1", content_hash="h2")
    assert p1.id != p2.id  # different uuid
    stored = store.pages.upsert(p2)
    assert stored.id == p1.id  # but only one row, with the first id


def test_upsert_distinct_runs_create_distinct_rows(store, make) -> None:
    p1 = make.page(source_url="https://react.dev/x", run_id="run-1")
    p2 = make.page(source_url="https://react.dev/x", run_id="run-2")
    store.pages.upsert(p1)
    stored = store.pages.upsert(p2)
    assert stored.id == p2.id
    rows = store.fetchall(
        "SELECT id, run_id FROM pages WHERE source_url = ?", ("https://react.dev/x",)
    )
    assert {r["run_id"] for r in rows} == {"run-1", "run-2"}


def test_bulk_upsert(store, make) -> None:
    pages = [make.page(source_url=f"https://react.dev/p{i}") for i in range(5)]
    affected = store.pages.bulk_upsert(pages)
    assert affected >= 0  # SQLite rowcount semantics for upsert are version-specific
    for p in pages:
        assert store.pages.find_by_natural_key("react", "19.0", p.source_url) is not None


def test_list_for_run(store, make) -> None:
    p1 = make.page(source_url="https://react.dev/p1", run_id="run-1", order=0)
    p2 = make.page(source_url="https://react.dev/p2", run_id="run-1", order=1)
    p3 = make.page(source_url="https://react.dev/p3", run_id="run-2", order=0)
    store.pages.upsert(p1)
    store.pages.upsert(p2)
    store.pages.upsert(p3)
    rows = store.pages.list_for_run("run-1")
    assert {r.source_url for r in rows} == {p1.source_url, p2.source_url}
    only_failed = store.pages.list_for_run("run-1", status=PageStatus.FAILED)
    assert only_failed == []


def test_mark_status(store, make) -> None:
    p = make.page()
    store.pages.upsert(p)
    updated = store.pages.mark_status(p.id, PageStatus.FAILED, error="could not parse")
    assert updated.status is PageStatus.FAILED
    assert updated.error == "could not parse"


def test_get_missing_raises(store, make) -> None:
    with pytest.raises(NotFoundError):
        store.pages.get("missing")
