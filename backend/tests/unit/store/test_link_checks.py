"""Tests for the LinkCheckRepository (Phase 42)."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from docscraper.store.connection import Store
from docscraper.store.link_checks import LinkCheckRepository


@pytest.fixture
def store() -> Store:
    s = Store.in_memory()
    try:
        yield s
    finally:
        s.close()


def _row(
    run_id: str = "run-1",
    source_url: str = "https://e/1",
    target_url: str = "https://example.com/p",
    status_code: int | None = 200,
    ok: int = 1,
    method: str = "HEAD",
    error: str | None = None,
    duration_ms: int | None = 50,
    checked_at: datetime | None = None,
) -> dict:
    return {
        "run_id": run_id,
        "source_url": source_url,
        "target_url": target_url,
        "status_code": status_code,
        "ok": ok,
        "method": method,
        "error": error,
        "duration_ms": duration_ms,
        "checked_at": checked_at or datetime.now(UTC),
    }


def test_bulk_insert_persists_rows(store: Store) -> None:
    repo: LinkCheckRepository = store.link_checks
    rows = [
        _row(target_url="https://a.example/1"),
        _row(target_url="https://a.example/2", ok=0, status_code=404, error="not found"),
        _row(target_url="https://a.example/3", method="GET", status_code=200, ok=1),
    ]
    inserted = repo.bulk_insert(rows)
    assert inserted == 3
    listed = repo.list_for_run("run-1")
    assert len(listed) == 3
    by_url = {r.target_url: r for r in listed}
    assert by_url["https://a.example/2"].ok == 0
    assert by_url["https://a.example/2"].error == "not found"
    assert by_url["https://a.example/3"].method == "GET"


def test_bulk_insert_empty_is_noop(store: Store) -> None:
    repo: LinkCheckRepository = store.link_checks
    assert repo.bulk_insert([]) == 0
    assert repo.list_for_run("run-1") == []


def test_list_for_run_only_failed(store: Store) -> None:
    repo: LinkCheckRepository = store.link_checks
    repo.bulk_insert(
        [
            _row(target_url="https://a/ok", ok=1, status_code=200),
            _row(target_url="https://a/fail1", ok=0, status_code=404, error="nope"),
            _row(target_url="https://a/fail2", ok=0, status_code=500, error="oops"),
        ]
    )
    failed = repo.list_for_run("run-1", only_failed=True)
    assert len(failed) == 2
    assert {r.target_url for r in failed} == {
        "https://a/fail1",
        "https://a/fail2",
    }


def test_list_for_run_pagination(store: Store) -> None:
    repo: LinkCheckRepository = store.link_checks
    rows = [_row(target_url=f"https://a/{i}") for i in range(5)]
    repo.bulk_insert(rows)
    page1 = repo.list_for_run("run-1", limit=2)
    assert len(page1) == 2
    page2 = repo.list_for_run("run-1", limit=2, after=page1[-1].id)
    assert len(page2) == 2
    page3 = repo.list_for_run("run-1", limit=2, after=page2[-1].id)
    assert len(page3) == 1
    # No overlap between pages
    seen = {r.id for r in page1} | {r.id for r in page2} | {r.id for r in page3}
    assert len(seen) == 5


def test_count_for_run(store: Store) -> None:
    repo: LinkCheckRepository = store.link_checks
    repo.bulk_insert(
        [
            _row(target_url="https://a/ok", ok=1),
            _row(target_url="https://a/fail", ok=0, status_code=500, error="x"),
        ]
    )
    assert repo.count_for_run("run-1") == 2
    assert repo.count_for_run("run-1", only_failed=True) == 1
    assert repo.count_for_run("other") == 0


def test_bulk_insert_iso_string_checked_at(store: Store) -> None:
    repo: LinkCheckRepository = store.link_checks
    iso = datetime(2026, 10, 11, 12, 0, 0, tzinfo=UTC).isoformat()
    repo.bulk_insert([_row(target_url="https://a/x", checked_at=iso)])  # type: ignore[arg-type]
    listed = repo.list_for_run("run-1")
    assert len(listed) == 1
    assert listed[0].checked_at == datetime(2026, 10, 11, 12, 0, 0, tzinfo=UTC)
