"""Tests for the ErrorRepository (Phase 40)."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from docscraper.core.errors import InternalError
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
    fingerprint: str = "abc1234567890def",
    category: str = "network",
    stage: str = "fetch",
    severity: str = "error",
    exception_type: str = "NetworkError",
    message: str = "connection refused",
    error_id: str = "err-1",
    run_id: str | None = None,
    job_id: str | None = None,
) -> tuple[ErrorRepository, bool]:
    repo = store.errors
    record, created = repo.upsert_by_fingerprint(
        fingerprint=fingerprint,
        category=category,
        stage=stage,
        severity=severity,
        exception_type=exception_type,
        message=message,
        ts=_now(),
        run_id=run_id,
        job_id=job_id,
        new_id=error_id,
    )
    return record, created


def test_upsert_creates_new_row(store: Store) -> None:
    record, created = _make(store, error_id="err-1")
    assert created is True
    assert record.id == "err-1"
    assert record.fingerprint == "abc1234567890def"
    assert record.count == 1
    assert record.status == "open"


def test_upsert_increments_existing_count(store: Store) -> None:
    _make(store, error_id="err-1", run_id="run-a", job_id="job-1")
    record, created = _make(store, error_id="err-1", run_id="run-b", job_id="job-2")
    assert created is False
    assert record.count == 2
    # run_id / job_id are refreshed (the later capture wins)
    assert record.run_id == "run-b"
    assert record.job_id == "job-2"


def test_upsert_preserves_first_seen(store: Store) -> None:
    r1, _ = _make(store, error_id="err-1")
    first = r1.first_seen
    r2, _ = _make(store, error_id="err-1")
    assert r2.first_seen == first
    assert r2.last_seen >= first


def test_upsert_does_not_clobber_sample_path_when_none(store: Store) -> None:
    repo = store.errors
    _, _ = repo.upsert_by_fingerprint(
        fingerprint="fp1",
        category="api",
        stage="handler",
        severity="error",
        exception_type="RuntimeError",
        message="boom",
        ts=_now(),
        sample_path="/tmp/sample-1.html.gz",
        new_id="err-1",
    )
    _, _ = repo.upsert_by_fingerprint(
        fingerprint="fp1",
        category="api",
        stage="handler",
        severity="error",
        exception_type="RuntimeError",
        message="boom",
        ts=_now(),
        sample_path=None,
        new_id="err-1",
    )
    rec = repo.get("err-1")
    assert rec is not None
    assert rec.sample_path == "/tmp/sample-1.html.gz"


def test_record_occurrence_appends(store: Store) -> None:
    _make(store, error_id="err-1", run_id="run-a", job_id="job-1")
    repo = store.errors
    ts = _now()
    repo.record_occurrence(error_id="err-1", ts=ts, run_id="run-a", job_id="job-1")
    repo.record_occurrence(error_id="err-1", ts=ts, run_id="run-a", job_id="job-1")
    # Same triple = same row (INSERT OR IGNORE).
    assert repo.count_occurrences("err-1") == 1


def test_record_occurrence_different_run_appends(store: Store) -> None:
    _make(store, error_id="err-1")
    repo = store.errors
    ts = _now()
    repo.record_occurrence(error_id="err-1", ts=ts, run_id="run-a")
    repo.record_occurrence(error_id="err-1", ts=ts, run_id="run-b")
    assert repo.count_occurrences("err-1") == 2


def test_list_occurrences_orders_desc(store: Store) -> None:
    _make(store, error_id="err-1")
    repo = store.errors
    repo.record_occurrence(error_id="err-1", ts=datetime(2026, 1, 1, tzinfo=UTC), run_id="r1")
    repo.record_occurrence(error_id="err-1", ts=datetime(2026, 1, 2, tzinfo=UTC), run_id="r2")
    repo.record_occurrence(error_id="err-1", ts=datetime(2026, 1, 3, tzinfo=UTC), run_id="r3")
    occs = repo.list_occurrences("err-1")
    assert [o.run_id for o in occs] == ["r3", "r2", "r1"]


def test_mark_status_updates(store: Store) -> None:
    _make(store, error_id="err-1")
    repo = store.errors
    repo.mark_status("err-1", "ack", note="looking at it")
    rec = repo.get("err-1")
    assert rec is not None
    assert rec.status == "ack"
    assert rec.note == "looking at it"


def test_mark_status_rejects_invalid(store: Store) -> None:
    _make(store, error_id="err-1")
    with pytest.raises(InternalError):
        store.errors.mark_status("err-1", "bogus")


def test_find_by_fingerprint(store: Store) -> None:
    _make(store, error_id="err-1", fingerprint="fp-A")
    rec = store.errors.find_by_fingerprint("fp-A")
    assert rec is not None
    assert rec.id == "err-1"
    assert store.errors.find_by_fingerprint("fp-NOPE") is None


# ---------------------------------------------------------------------------
# list / stats / recent (Phase 41)
# ---------------------------------------------------------------------------


def _seed(
    store: Store,
    *,
    error_id: str = "err-1",
    fingerprint: str = "abc1234567890def",
    category: str = "network",
    stage: str = "fetch",
    severity: str = "error",
    run_id: str | None = None,
    tech: str | None = None,
    version: str | None = None,
    url: str | None = None,
    message: str = "boom",
    exception_type: str = "NetworkError",
    error_status: str = "open",
) -> tuple[str, str]:
    repo = store.errors
    record, _ = repo.upsert_by_fingerprint(
        fingerprint=fingerprint,
        category=category,
        stage=stage,
        severity=severity,
        exception_type=exception_type,
        message=message,
        ts=_now(),
        run_id=run_id,
        tech=tech,
        version=version,
        url=url,
        new_id=error_id,
    )
    if error_status != "open":
        repo.mark_status(record.id, error_status)
    return record.id, record.last_seen.isoformat()


def test_list_filters_by_category(store: Store) -> None:
    _seed(store, error_id="err-1", fingerprint="fp-1", category="network")
    _seed(store, error_id="err-2", fingerprint="fp-2", category="quality")
    rows = store.errors.list(category="network")
    assert len(rows) == 1
    assert rows[0].category == "network"


def test_list_filters_by_tech_version_run(store: Store) -> None:
    _seed(
        store,
        error_id="err-1",
        fingerprint="fp-1",
        tech="actix",
        version="1.0",
        run_id="run-a",
    )
    _seed(
        store,
        error_id="err-2",
        fingerprint="fp-2",
        tech="react",
        version="2.0",
        run_id="run-b",
    )
    rows = store.errors.list(tech="actix", version="1.0", run_id="run-a")
    assert len(rows) == 1
    assert rows[0].id == "err-1"


def test_list_filters_by_q(store: Store) -> None:
    _seed(store, error_id="err-1", fingerprint="fp-1", message="connection refused")
    _seed(store, error_id="err-2", fingerprint="fp-2", message="ssl handshake")
    rows = store.errors.list(q="conn")
    assert len(rows) == 1
    assert rows[0].id == "err-1"


def test_list_filters_by_severity_status(store: Store) -> None:
    _seed(store, error_id="err-1", fingerprint="fp-1", severity="error", error_status="ack")
    _seed(store, error_id="err-2", fingerprint="fp-2", severity="warning")
    rows = store.errors.list(severity="warning")
    assert len(rows) == 1
    assert rows[0].id == "err-2"
    rows = store.errors.list(status="ack")
    assert len(rows) == 1
    assert rows[0].id == "err-1"


def test_list_keyset_pagination(store: Store) -> None:
    _seed(store, error_id="err-a", fingerprint="fp-a")
    _seed(store, error_id="err-b", fingerprint="fp-b")
    _seed(store, error_id="err-c", fingerprint="fp-c")
    page1 = store.errors.list(limit=2)
    assert len(page1) == 2
    last = page1[-1]
    page2 = store.errors.list(
        limit=2,
        after=(last.last_seen.isoformat(), last.id),
    )
    assert len(page2) == 1
    # No overlap.
    seen = {r.id for r in page1} | {r.id for r in page2}
    assert len(seen) == 3


def test_list_filters_by_since(store: Store) -> None:
    _seed(store, error_id="err-1", fingerprint="fp-1")
    _seed(store, error_id="err-2", fingerprint="fp-2")
    rows = store.errors.list(since="2000-01-01T00:00:00+00:00")
    assert len(rows) == 2
    rows = store.errors.list(since="2999-01-01T00:00:00+00:00")
    assert len(rows) == 0


def test_recent_returns_only_after_since(store: Store) -> None:
    _seed(store, error_id="err-1", fingerprint="fp-1")
    _seed(store, error_id="err-2", fingerprint="fp-2")
    rows = store.errors.recent("2000-01-01T00:00:00+00:00")
    assert len(rows) == 2
    rows = store.errors.recent("2999-01-01T00:00:00+00:00")
    assert rows == []


def test_recent_ordered_ascending(store: Store) -> None:
    _seed(store, error_id="err-1", fingerprint="fp-1")
    _seed(store, error_id="err-2", fingerprint="fp-2")
    rows = store.errors.recent("2000-01-01T00:00:00+00:00")
    assert rows[0].id == "err-1"
    assert rows[1].id == "err-2"


def test_stats_by_category(store: Store) -> None:
    _seed(store, error_id="err-1", fingerprint="fp-1", category="network")
    _seed(store, error_id="err-2", fingerprint="fp-2", category="network")
    _seed(store, error_id="err-3", fingerprint="fp-3", category="quality")
    counts = store.errors.stats(group_by="category")
    assert counts == {"network": 2, "quality": 1}


def test_stats_invalid_group_by_raises(store: Store) -> None:
    import pytest

    with pytest.raises(ValueError):
        store.errors.stats(group_by="nope")


def test_stats_filtered_by_tech(store: Store) -> None:
    _seed(store, error_id="err-1", fingerprint="fp-1", tech="actix")
    _seed(store, error_id="err-2", fingerprint="fp-2", tech="react")
    counts = store.errors.stats(group_by="tech", tech="actix")
    assert counts == {"actix": 1}


def test_top_fingerprints(store: Store) -> None:
    _seed(store, error_id="err-1", fingerprint="fp-A", message="first")
    _seed(store, error_id="err-2", fingerprint="fp-A", message="second")
    _seed(store, error_id="err-3", fingerprint="fp-B", message="third")
    rows = store.errors.top_fingerprints(limit=10)
    assert len(rows) == 2
    by_fp = {r["fingerprint"]: r for r in rows}
    assert by_fp["fp-A"]["count"] == 2
    assert by_fp["fp-B"]["count"] == 1
    # Ordered by count desc.
    assert rows[0]["fingerprint"] == "fp-A"


def test_set_status_is_alias_of_mark_status(store: Store) -> None:
    _seed(store, error_id="err-1", fingerprint="fp-1")
    store.errors.set_status("err-1", "resolved", note="fixed in 1.0.1")
    rec = store.errors.get("err-1")
    assert rec is not None
    assert rec.status == "resolved"
    assert rec.note == "fixed in 1.0.1"
