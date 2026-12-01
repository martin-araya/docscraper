"""Tests for the run-to-run diff."""

from __future__ import annotations

from docscraper.core.models import PageStatus


def test_diff_empty_runs(store, make) -> None:
    diff = store.diff_runs("a", "b")
    assert diff.added == []
    assert diff.removed == []
    assert diff.modified == []
    assert diff.unchanged_count == 0


def test_diff_added_removed_modified_unchanged(store, make) -> None:
    run_a = make.run()
    run_b = make.run()
    store.runs.create(run_a)
    store.runs.create(run_b)
    # run_a: p1 (h1), p2 (h1)
    store.pages.upsert(make.page(source_url="https://r/p1", run_id=run_a.id, content_hash="h1"))
    store.pages.upsert(make.page(source_url="https://r/p2", run_id=run_a.id, content_hash="h1"))
    # run_b: p1 (h2, modified), p3 (h1, added); p2 absent
    store.pages.upsert(make.page(source_url="https://r/p1", run_id=run_b.id, content_hash="h2"))
    store.pages.upsert(make.page(source_url="https://r/p3", run_id=run_b.id, content_hash="h1"))
    diff = store.diff_runs(run_a.id, run_b.id)
    assert {str(p.source_url) for p in diff.added} == {"https://r/p3"}
    assert {str(p.source_url) for p in diff.removed} == {"https://r/p2"}
    assert len(diff.modified) == 1
    a_page, b_page = diff.modified[0]
    assert a_page.content_hash == "h1"
    assert b_page.content_hash == "h2"
    assert diff.unchanged_count == 0


def test_diff_unchanged(store, make) -> None:
    run_a = make.run()
    run_b = make.run()
    store.runs.create(run_a)
    store.runs.create(run_b)
    store.pages.upsert(make.page(source_url="https://r/p1", run_id=run_a.id, content_hash="h1"))
    store.pages.upsert(make.page(source_url="https://r/p1", run_id=run_b.id, content_hash="h1"))
    diff = store.diff_runs(run_a.id, run_b.id)
    assert diff.added == []
    assert diff.removed == []
    assert diff.modified == []
    assert diff.unchanged_count == 1
    assert diff.changed_count == 0
