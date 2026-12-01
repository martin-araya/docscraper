"""Tests for the JobRepository and the persistent Queue."""

from __future__ import annotations

from datetime import timedelta

import pytest

from docscraper.core.errors import NotFoundError
from docscraper.core.models import JobKind, JobStatus, utcnow
from docscraper.store import Queue, Store

# --- JobRepository ---------------------------------------------------------


def test_enqueue_and_get(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    job = make.job(run.id)
    store.jobs.enqueue(job)
    fetched = store.jobs.get(job.id)
    assert fetched.id == job.id
    assert fetched.kind is JobKind.DISCOVER
    assert fetched.status is JobStatus.QUEUED
    assert fetched.payload == {}


def test_bulk_enqueue(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    jobs = [make.job(run.id) for _ in range(10)]
    store.jobs.bulk_enqueue(jobs)
    assert store.jobs.pending_count() == 10
    rows = store.jobs.list_for_run(run.id)
    assert len(rows) == 10


def test_list_for_run_filters_by_status(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    a = store.jobs.enqueue(make.job(run.id))
    b = store.jobs.enqueue(make.job(run.id))
    store.queue.claim_next("w1")
    queued = store.jobs.list_for_run(run.id, status=JobStatus.QUEUED)
    running = store.jobs.list_for_run(run.id, status=JobStatus.RUNNING)
    assert {j.id for j in queued} == {b.id}
    assert {j.id for j in running} == {a.id}


def test_mark_status_with_error(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    job = store.jobs.enqueue(make.job(run.id))
    updated = store.jobs.mark_status(job.id, JobStatus.FAILED, last_error="boom", error_id="err-1")
    assert updated.status is JobStatus.FAILED
    assert updated.last_error == "boom"
    assert updated.error_id == "err-1"


# --- Queue -----------------------------------------------------------------


def test_claim_next_returns_first_queued(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    a = store.jobs.enqueue(make.job(run.id))
    b = store.jobs.enqueue(make.job(run.id))
    claimed = store.queue.claim_next("w1", lease_seconds=10)
    assert claimed is not None
    assert claimed.id == a.id
    assert claimed.status is JobStatus.RUNNING
    assert claimed.claimed_by == "w1"
    assert claimed.attempts == 1
    assert b.status is JobStatus.QUEUED


def test_claim_next_returns_none_when_empty(store, make) -> None:
    assert store.queue.claim_next("w1") is None


def test_two_workers_competing_claim_only_one_wins(tmp_store, make) -> None:
    """Two threads, each calling claim_next, only one gets the job."""
    import threading
    from pathlib import Path

    run = make.run()
    tmp_store.runs.create(run)
    tmp_store.jobs.enqueue(make.job(run.id))
    db_path_str = str(tmp_store.conn.execute("PRAGMA database_list").fetchone()["file"])
    # Fallback: use the conn's path indirectly via an attribute we control.
    # For simplicity, open a fresh file-backed store at the same path:
    db_path = Path(db_path_str)

    results: list[str] = [None, None]  # type: ignore[list-item]

    def attempt(idx: int) -> None:
        worker_store = Store.open(db_path)
        try:
            job = worker_store.queue.claim_next(f"w{idx}", lease_seconds=10)
            results[idx] = job.id if job else None
        finally:
            worker_store.close()

    t1 = threading.Thread(target=attempt, args=(0,))
    t2 = threading.Thread(target=attempt, args=(1,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()

    successes = [r for r in results if r is not None]
    assert len(successes) == 1


def test_heartbeat_extends_lease(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    job = store.jobs.enqueue(make.job(run.id))
    claimed = store.queue.claim_next("w1", lease_seconds=1)
    assert claimed is not None
    original_lease = claimed.lease_expires_at
    # Force lease into the past
    store.execute(
        "UPDATE jobs SET lease_expires_at = ? WHERE id = ?",
        ((utcnow() - timedelta(seconds=10)).isoformat(), job.id),
    )
    # Heartbeat by w1 should succeed
    assert store.queue.heartbeat(job.id, "w1", lease_seconds=30) is True
    refreshed = store.jobs.get(job.id)
    assert refreshed.lease_expires_at is not None
    assert refreshed.lease_expires_at > original_lease  # type: ignore[operator]


def test_heartbeat_by_other_worker_fails(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    store.jobs.enqueue(make.job(run.id))
    store.queue.claim_next("w1")
    assert store.queue.heartbeat("w1-job-id", "w2") is False  # wrong worker


def test_complete_requires_owner(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    store.jobs.enqueue(make.job(run.id))
    store.queue.claim_next("w1")
    assert store.queue.complete("w1-job-id", "w2") is False  # wrong worker


def test_complete_marks_succeeded(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    job = store.jobs.enqueue(make.job(run.id))
    store.queue.claim_next("w1")
    assert store.queue.complete(job.id, "w1") is True
    fetched = store.jobs.get(job.id)
    assert fetched.status is JobStatus.SUCCEEDED
    # claimed_by is preserved for audit after success
    assert fetched.claimed_by == "w1"
    assert fetched.lease_expires_at is None


def test_fail_requeues_until_max_attempts(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    job = store.jobs.enqueue(make.job(run.id, max_attempts=2))
    # Round 1: claim + fail
    store.queue.claim_next("w1")
    new = store.queue.fail(job.id, "w1", "err 1")
    assert new is JobStatus.QUEUED
    assert store.jobs.get(job.id).attempts == 1
    assert store.jobs.get(job.id).claimed_by is None
    # Round 2: claim + fail (attempts becomes 2 == max)
    store.queue.claim_next("w1")
    new = store.queue.fail(job.id, "w1", "err 2")
    assert new is JobStatus.DEAD_LETTER
    fetched = store.jobs.get(job.id)
    assert fetched.status is JobStatus.DEAD_LETTER
    assert fetched.last_error == "err 2"


def test_reap_expired_moves_running_to_queued(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    job = store.jobs.enqueue(make.job(run.id))
    store.queue.claim_next("w1", lease_seconds=1)
    # Force lease into the past
    store.execute(
        "UPDATE jobs SET lease_expires_at = ? WHERE id = ?",
        ((utcnow() - timedelta(seconds=60)).isoformat(), job.id),
    )
    reaped = store.queue.reap_expired()
    assert (job.id, run.id) in reaped
    fetched = store.jobs.get(job.id)
    assert fetched.status is JobStatus.QUEUED
    assert fetched.claimed_by is None
    retry_events = [e for e in store.events.list_for_run(run.id) if e.type.value == "job_retry"]
    assert len(retry_events) == 1


def test_reap_noop_when_no_expired(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    store.jobs.enqueue(make.job(run.id))
    assert store.queue.reap_expired() == []


def test_claim_after_reap_picks_up_orphaned_job(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    job = store.jobs.enqueue(make.job(run.id))
    store.queue.claim_next("w1", lease_seconds=1)
    store.execute(
        "UPDATE jobs SET lease_expires_at = ? WHERE id = ?",
        ((utcnow() - timedelta(seconds=60)).isoformat(), job.id),
    )
    store.queue.reap_expired()
    claimed = store.queue.claim_next("w2")
    assert claimed is not None
    assert claimed.id == job.id
    assert claimed.claimed_by == "w2"
    assert claimed.attempts == 2


def test_pending_count(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    assert store.queue.pending_count() == 0
    store.jobs.enqueue(make.job(run.id))
    store.jobs.enqueue(make.job(run.id))
    assert store.queue.pending_count() == 2


def test_fail_by_non_owner_raises(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    job = store.jobs.enqueue(make.job(run.id))
    store.queue.claim_next("w1")
    with pytest.raises(NotFoundError):
        store.queue.fail(job.id, "w2", "wrong owner")


def test_fail_does_not_resurrect_cancelled_job(store, make) -> None:
    """A job cancelled while its handler ran must not be re-queued."""
    run = make.run()
    store.runs.create(run)
    job = store.jobs.enqueue(make.job(run.id, max_attempts=3))
    store.queue.claim_next("w1")
    store.jobs.mark_status(job.id, JobStatus.CANCELLED)
    outcome = store.queue.fail(job.id, "w1", "handler failed after cancel")
    assert outcome is JobStatus.CANCELLED
    assert store.jobs.get(job.id).status is JobStatus.CANCELLED
