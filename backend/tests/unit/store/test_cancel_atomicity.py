"""Tests for atomic run cancellation, terminal status protection, and worker exclusion."""

from __future__ import annotations

from pathlib import Path

import pytest
from pydantic import AnyHttpUrl

from docscraper.cli import _execute_one_job
from docscraper.core.errors import ConflictError
from docscraper.core.models import (
    EventType,
    Job,
    JobKind,
    JobStatus,
    Page,
    PageStatus,
    Run,
    RunStage,
    RunStatus,
    new_id,
    utcnow,
)
from docscraper.store._dispatch import execute_job
from docscraper.store.connection import Store


@pytest.fixture
def store(tmp_path: Path) -> Store:
    db_path = tmp_path / "test_cancel.sqlite"
    s = Store.open(db_path)
    try:
        yield s
    finally:
        s.close()


def _create_run(store: Store, status: RunStatus = RunStatus.QUEUED) -> Run:
    now = utcnow()
    run = Run(
        id=new_id(),
        tech="actix",
        version="4.0",
        stages=[RunStage.FETCH, RunStage.CONVERT],
        status=status,
        created_at=now,
        updated_at=now,
    )
    return store.runs.create(run)


def test_cancel_run_atomically_cancels_jobs_and_pages(store: Store) -> None:
    run = _create_run(store, RunStatus.RUNNING)
    now = utcnow()

    # Enqueue a queued job and a running job
    job1 = Job(
        id=new_id(),
        run_id=run.id,
        kind=JobKind.FETCH_PAGE,
        status=JobStatus.QUEUED,
        created_at=now,
    )
    job2 = Job(
        id=new_id(),
        run_id=run.id,
        kind=JobKind.CONVERT_PAGE,
        status=JobStatus.RUNNING,
        claimed_by="worker-1",
        created_at=now,
    )
    store.jobs.enqueue(job1)
    store.jobs.enqueue(job2)

    # Add a pending page
    page = Page(
        id=new_id(),
        tech=run.tech,
        version=run.version,
        source_url=AnyHttpUrl("https://actix.rs/docs/whatis"),
        status=PageStatus.PENDING,
        run_id=run.id,
        created_at=now,
        updated_at=now,
    )
    store.pages.upsert(page)

    cancelled_run = store.runs.cancel(run.id)
    assert cancelled_run.status == RunStatus.CANCELLED
    assert cancelled_run.finished_at is not None

    # Check jobs are cancelled
    j1 = store.jobs.get(job1.id)
    assert j1.status == JobStatus.CANCELLED
    assert j1.finished_at is not None

    j2 = store.jobs.get(job2.id)
    assert j2.status == JobStatus.CANCELLED
    assert j2.lease_expires_at is None

    # Check page is cancelled
    p = store.pages.get(page.id)
    assert p.status == PageStatus.CANCELLED

    # Check event emitted
    events = store.events.list_for_run(run.id)
    assert any(e.type == EventType.RUN_CANCELLED for e in events)


def test_cancelled_run_cannot_be_overwritten_by_update_status(store: Store) -> None:
    run = _create_run(store, RunStatus.QUEUED)
    store.runs.cancel(run.id)

    # Late worker tries to update status to RUNNING
    updated1 = store.runs.update_status(run.id, RunStatus.RUNNING)
    assert updated1.status == RunStatus.CANCELLED

    # Late worker tries to update status to SUCCEEDED
    updated2 = store.runs.update_status(run.id, RunStatus.SUCCEEDED)
    assert updated2.status == RunStatus.CANCELLED


def test_claim_next_skips_jobs_for_cancelled_runs(store: Store) -> None:
    run = _create_run(store, RunStatus.QUEUED)
    now = utcnow()
    job = Job(
        id=new_id(),
        run_id=run.id,
        kind=JobKind.FETCH_PAGE,
        status=JobStatus.QUEUED,
        created_at=now,
    )
    store.jobs.enqueue(job)

    # Cancel the run
    store.runs.cancel(run.id)

    # Worker attempts to claim next job
    claimed = store.queue.claim_next("worker-test")
    assert claimed is None


def test_execute_job_returns_cancelled_for_cancelled_run(store: Store) -> None:
    run = _create_run(store, RunStatus.QUEUED)
    now = utcnow()
    job = Job(
        id=new_id(),
        run_id=run.id,
        kind=JobKind.FETCH_PAGE,
        status=JobStatus.RUNNING,
        claimed_by="worker-test",
        created_at=now,
    )
    store.jobs.enqueue(job)

    # Cancel the run before execute_job is called
    store.runs.cancel(run.id)

    status = execute_job(store, job)
    assert status == "cancelled"

    # Job is marked cancelled in DB
    assert store.jobs.get(job.id).status == JobStatus.CANCELLED


def test_cannot_cancel_already_terminal_run(store: Store) -> None:
    run = _create_run(store, RunStatus.QUEUED)
    store.runs.cancel(run.id)

    # Second cancel must raise ConflictError (translates to 409 in API)
    with pytest.raises(ConflictError):
        store.runs.cancel(run.id)


def test_execute_one_job_cleanly_handles_cancelled_run(store: Store, tmp_path: Path) -> None:
    run = _create_run(store, RunStatus.RUNNING)
    now = utcnow()
    job = Job(
        id=new_id(),
        run_id=run.id,
        kind=JobKind.FETCH_PAGE,
        status=JobStatus.RUNNING,
        claimed_by="worker-cli",
        created_at=now,
    )
    store.jobs.enqueue(job)

    # Cancel the run
    store.runs.cancel(run.id)

    res = _execute_one_job(str(tmp_path / "test_cancel.sqlite"), job.id, "worker-cli", 30)
    assert res == JobStatus.CANCELLED.value
    assert store.runs.get(run.id).status == RunStatus.CANCELLED
    assert store.jobs.get(job.id).status == JobStatus.CANCELLED
