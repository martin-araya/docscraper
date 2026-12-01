"""Integration tests for worker interaction with cancelled runs (Fase 3 / audit §3.7)."""

from __future__ import annotations

from pathlib import Path

from pydantic import AnyHttpUrl

from docscraper.cli import _execute_one_job, _worker_loop
from docscraper.core.models import (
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
from docscraper.store.connection import Store


def _create_adhoc_run_with_jobs(store: Store) -> tuple[Run, list[Job], list[Page]]:
    now = utcnow()
    run = Run(
        id=new_id(),
        tech="actix",
        version="adhoc",
        stages=[RunStage.FETCH, RunStage.CONVERT],
        status=RunStatus.RUNNING,
        created_at=now,
        updated_at=now,
    )
    store.runs.create(run)

    pages = []
    jobs = []
    for idx in range(3):
        url = f"https://example.com/page-{idx}"
        p = Page(
            id=new_id(),
            tech=run.tech,
            version=run.version,
            source_url=AnyHttpUrl(url),
            status=PageStatus.PENDING,
            run_id=run.id,
            order=idx,
            created_at=now,
            updated_at=now,
        )
        store.pages.upsert(p)
        pages.append(p)

        j = Job(
            id=new_id(),
            run_id=run.id,
            kind=JobKind.FETCH_PAGE,
            payload={"run_id": run.id, "page_id": p.id},
            status=JobStatus.QUEUED,
            created_at=now,
        )
        store.jobs.enqueue(j)
        jobs.append(j)

    return run, jobs, pages


def test_worker_loop_does_not_process_cancelled_run(tmp_path: Path) -> None:
    db_path = tmp_path / "worker_cancel.sqlite"
    store = Store.open(db_path)
    try:
        run, jobs, pages = _create_adhoc_run_with_jobs(store)

        # Cancel the run while jobs are queued
        cancelled_run = store.runs.cancel(run.id)
        assert cancelled_run.status == RunStatus.CANCELLED
    finally:
        store.close()

    # Start worker with max_jobs=3
    # It must NOT process any jobs of the cancelled run
    processed = _worker_loop(
        str(db_path),
        worker_id="worker-test-cancel",
        concurrency=1,
        lease_seconds=30,
        max_jobs=3,
        exit_on_empty=True,
    )
    assert processed == 0

    # Re-open store to verify state
    store = Store.open(db_path)
    try:
        r = store.runs.get(run.id)
        assert r.status == RunStatus.CANCELLED, (
            "Run status must remain CANCELLED, never flip to SUCCEEDED"
        )

        for j in jobs:
            db_j = store.jobs.get(j.id)
            assert db_j.status == JobStatus.CANCELLED

        for p in pages:
            db_p = store.pages.get(p.id)
            assert db_p.status == PageStatus.CANCELLED
    finally:
        store.close()


def test_worker_executes_claimed_job_after_cancel_cleanly(tmp_path: Path) -> None:
    db_path = tmp_path / "worker_claimed_cancel.sqlite"
    store = Store.open(db_path)
    try:
        run, jobs, _ = _create_adhoc_run_with_jobs(store)

        # Worker claims a job
        claimed = store.queue.claim_next("worker-race")
        assert claimed is not None
        assert claimed.id in [j.id for j in jobs]
        claimed_id = claimed.id

        # Right after claiming, cancel the run
        store.runs.cancel(run.id)
    finally:
        store.close()

    # Now execute the claimed job as worker
    result_status = _execute_one_job(str(db_path), claimed_id, "worker-race", 30)
    assert result_status == JobStatus.CANCELLED.value

    # Verify run remains cancelled
    store = Store.open(db_path)
    try:
        r = store.runs.get(run.id)
        assert r.status == RunStatus.CANCELLED
        assert store.jobs.get(claimed_id).status == JobStatus.CANCELLED
    finally:
        store.close()
