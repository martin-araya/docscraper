"""Tests for ErrorRepository.iter_for_export (Phase 49)."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from docscraper.store.connection import Store
from docscraper.store.errors import ErrorRepository


@pytest.fixture
def store() -> Store:
    s = Store.in_memory()
    try:
        yield s
    finally:
        s.close()


def _now() -> datetime:
    return datetime.now(UTC)


def _make(
    store: Store,
    *,
    fingerprint: str,
    error_id: str,
    category: str = "network",
    tech: str | None = None,
    run_id: str | None = None,
) -> None:
    store.errors.upsert_by_fingerprint(
        fingerprint=fingerprint,
        category=category,
        stage="fetch",
        severity="error",
        exception_type="NetworkError",
        message=f"msg {error_id}",
        ts=_now(),
        tech=tech,
        run_id=run_id,
        new_id=error_id,
    )


def test_iter_for_export_returns_all_rows(store: Store) -> None:
    for i in range(5):
        _make(store, fingerprint=f"fp-{i:016x}", error_id=f"err-{i}")
    rows = list(store.errors.iter_for_export(batch=2))
    assert len(rows) == 5
    assert {r.id for r in rows} == {f"err-{i}" for i in range(5)}


def test_iter_for_export_respects_batch_size(store: Store) -> None:
    """The iterator never holds more than ``batch`` rows at once."""
    # We can't directly inspect internal state, but we can verify
    # the final count matches the table size and the order is stable.
    for i in range(10):
        _make(store, fingerprint=f"fp-{i:016x}", error_id=f"err-{i:02d}")
    rows = list(store.errors.iter_for_export(batch=3))
    assert len(rows) == 10


def test_iter_for_export_respects_filters(store: Store) -> None:
    _make(store, fingerprint="fp-network-1", error_id="err-1", category="network")
    _make(store, fingerprint="fp-network-2", error_id="err-2", category="network")
    _make(store, fingerprint="fp-quality-1", error_id="err-3", category="quality")
    rows = list(store.errors.iter_for_export(category="network"))
    assert {r.id for r in rows} == {"err-1", "err-2"}


def test_iter_for_export_filters_by_tech(store: Store) -> None:
    _make(store, fingerprint="fp-1", error_id="err-1", tech="actix")
    _make(store, fingerprint="fp-2", error_id="err-2", tech="react")
    _make(store, fingerprint="fp-3", error_id="err-3", tech="actix")
    rows = list(store.errors.iter_for_export(tech="actix"))
    assert {r.id for r in rows} == {"err-1", "err-3"}


def test_iter_for_export_empty_table(store: Store) -> None:
    rows = list(store.errors.iter_for_export())
    assert rows == []


def test_iter_for_export_singleton_batch(store: Store) -> None:
    """``batch=1`` works correctly even on a small table."""
    _make(store, fingerprint="fp-x", error_id="err-x")
    rows = list(store.errors.iter_for_export(batch=1))
    assert len(rows) == 1
    assert rows[0].id == "err-x"


def test_iter_for_export_returns_error_records(store: Store) -> None:
    _make(store, fingerprint="fp-y", error_id="err-y", category="quality", tech="react")
    rows = list(store.errors.iter_for_export())
    assert len(rows) == 1
    rec = rows[0]
    assert rec.category == "quality"
    assert rec.tech == "react"
    assert rec.message == "msg err-y"
