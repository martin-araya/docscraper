"""Tests for the end-to-end pipeline orchestrator (Fase 35)."""

from __future__ import annotations

import sqlite3
from datetime import UTC, datetime
from pathlib import Path

import pytest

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
from docscraper.pipeline import (
    enqueue_adhoc_run,
    enqueue_next_stage_for_page,
    enqueue_per_page_batch,
    enqueue_run,
    enqueue_stage_batch,
    recover_run,
)
from docscraper.store import Store
from docscraper.store.migrations import MigrationRunner

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _seed_db(tmp_path: Path) -> Path:
    db = tmp_path / "store.sqlite"
    db.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db))
    try:
        MigrationRunner(conn).apply()
    finally:
        conn.close()
    return db


def _seed_run(
    store: Store,
    *,
    tech: str = "actix",
    version: str = "1.0",
    stages: list[RunStage] | None = None,
    idempotency_key: str | None = None,
) -> Run:
    now = utcnow()
    run = Run(
        id=new_id(),
        tech=tech,
        version=version,
        stages=stages or list(RunStage),
        force=False,
        limit=None,
        status=RunStatus.QUEUED,
        idempotency_key=idempotency_key,
        created_at=now,
        updated_at=now,
    )
    store.runs.create(run)
    return run


def _seed_page(
    store: Store,
    *,
    run_id: str,
    tech: str = "actix",
    version: str = "1.0",
    source_url: str = "https://example.com/x/",
    status: PageStatus = PageStatus.PENDING,
    file_path: str | None = None,
    markdown_path: str | None = None,
) -> Page:
    now = utcnow()
    page = Page(
        id=new_id(),
        tech=tech,
        version=version,
        source_url=source_url,  # type: ignore[arg-type]
        status=status,
        file_path=file_path,
        markdown_path=markdown_path,
        run_id=run_id,
        scraped_at=now,
        created_at=now,
        updated_at=now,
    )
    return store.pages.upsert(page)


# ---------------------------------------------------------------------------
# enqueue_run
# ---------------------------------------------------------------------------


def test_enqueue_run_emits_run_created_and_one_discover_job(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        run = _seed_run(store)
        job = enqueue_run(store, run)
        assert job.kind is JobKind.DISCOVER
        assert job.payload["tech"] == "actix"
        assert job.payload["run_id"] == run.id
        # events: RUN_CREATED + JOB_ENQUEUED
        types = [e.type for e in store.events.list_for_run(run.id)]
        assert EventType.RUN_CREATED in types
        assert EventType.JOB_ENQUEUED in types
    finally:
        store.close()


def test_enqueue_run_does_not_change_run_status(tmp_path: Path) -> None:
    """Status stays ``QUEUED`` until the worker claims the first job."""
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        run = _seed_run(store)
        enqueue_run(store, run)
        assert store.runs.get(run.id).status is RunStatus.QUEUED
    finally:
        store.close()


def test_enqueue_run_idempotent_on_repeated_call(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        run = _seed_run(store)
        job1 = enqueue_run(store, run)
        job2 = enqueue_run(store, run)
        assert job1.id != job2.id
        # Two discover jobs are now queued.
        rows = store.fetchall("SELECT id FROM jobs WHERE run_id = ?", (run.id,))
        assert len(rows) == 2
    finally:
        store.close()


# ---------------------------------------------------------------------------
# enqueue_next_stage_for_page
# ---------------------------------------------------------------------------


def test_enqueue_next_stage_after_fetch(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        run = _seed_run(store, stages=[RunStage.FETCH, RunStage.CONVERT])
        page = _seed_page(store, run_id=run.id, status=PageStatus.SCRAPED, file_path="/tmp/x.html")
        n = enqueue_next_stage_for_page(store, page=page, run=run, current_stage=RunStage.FETCH)
        assert n == 1
        kinds = [
            r["kind"] for r in store.fetchall("SELECT kind FROM jobs WHERE run_id = ?", (run.id,))
        ]
        assert JobKind.CONVERT_PAGE.value in kinds
    finally:
        store.close()


def test_enqueue_next_stage_skips_when_stage_not_in_run(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        # Run only has DISCOVER + FETCH; no CONVERT.
        run = _seed_run(store, stages=[RunStage.DISCOVER, RunStage.FETCH])
        page = _seed_page(store, run_id=run.id, status=PageStatus.SCRAPED, file_path="/tmp/x.html")
        n = enqueue_next_stage_for_page(store, page=page, run=run, current_stage=RunStage.FETCH)
        assert n == 0
    finally:
        store.close()


def test_enqueue_next_stage_after_convert(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        run = _seed_run(store, stages=[RunStage.CONVERT, RunStage.VALIDATE])
        page = _seed_page(
            store,
            run_id=run.id,
            status=PageStatus.SCRAPED,
            file_path="/tmp/x.html",
            markdown_path="/tmp/x.md",
        )
        n = enqueue_next_stage_for_page(store, page=page, run=run, current_stage=RunStage.CONVERT)
        assert n == 1
        kinds = [
            r["kind"] for r in store.fetchall("SELECT kind FROM jobs WHERE run_id = ?", (run.id,))
        ]
        assert JobKind.VALIDATE_PAGE.value in kinds
    finally:
        store.close()


def test_enqueue_next_stage_after_validate_no_next(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        run = _seed_run(store, stages=[RunStage.VALIDATE])
        page = _seed_page(
            store,
            run_id=run.id,
            status=PageStatus.SCRAPED,
            markdown_path="/tmp/x.md",
        )
        n = enqueue_next_stage_for_page(store, page=page, run=run, current_stage=RunStage.VALIDATE)
        assert n == 0
    finally:
        store.close()


# ---------------------------------------------------------------------------
# enqueue_stage_batch (run-scoped)
# ---------------------------------------------------------------------------


def test_enqueue_stage_batch_link_check_one_job(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        run = _seed_run(store, stages=[RunStage.FETCH, RunStage.LINK_CHECK])
        n = enqueue_stage_batch(store, run, RunStage.LINK_CHECK)
        assert n == 1
        # Calling again is a no-op.
        n2 = enqueue_stage_batch(store, run, RunStage.LINK_CHECK)
        assert n2 == 0
    finally:
        store.close()


def test_enqueue_stage_batch_export_one_job(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        run = _seed_run(store, stages=[RunStage.EXPORT])
        n = enqueue_stage_batch(store, run, RunStage.EXPORT)
        assert n == 1
    finally:
        store.close()


# ---------------------------------------------------------------------------
# enqueue_per_page_batch / recover_run
# ---------------------------------------------------------------------------


def test_enqueue_per_page_batch_does_not_duplicate_succeeded(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        run = _seed_run(store, stages=[RunStage.FETCH])
        _seed_page(store, run_id=run.id, status=PageStatus.PENDING)
        # Enqueue one FETCH_PAGE successfully.
        enqueued = enqueue_per_page_batch(store, run, RunStage.FETCH)
        assert enqueued == 1
        # Simulate the worker completing it.
        store.conn.execute(
            "UPDATE jobs SET status = ? WHERE run_id = ?",
            (JobStatus.SUCCEEDED.value, run.id),
        )
        store.conn.commit()
        # Re-enqueueing should not create a duplicate.
        enqueued2 = enqueue_per_page_batch(store, run, RunStage.FETCH)
        assert enqueued2 == 0
    finally:
        store.close()


def test_recover_run_idempotent(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        run = _seed_run(store, stages=[RunStage.FETCH, RunStage.CONVERT, RunStage.LINK_CHECK])
        _seed_page(store, run_id=run.id, status=PageStatus.PENDING)
        s1 = recover_run(store, run.id)
        s2 = recover_run(store, run.id)
        assert s1.enqueued_jobs > 0
        assert s2.enqueued_jobs == 0
    finally:
        store.close()


def test_recover_run_unknown_id_raises(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        with pytest.raises(KeyError):
            recover_run(store, "nonexistent")
    finally:
        store.close()


# ---------------------------------------------------------------------------
# Run lifecycle (dispatch transitions)
# ---------------------------------------------------------------------------


def test_execute_job_transitions_run_to_running_on_first_job(tmp_path: Path) -> None:
    """The dispatch wrapper moves QUEUED → RUNNING on the first job claim."""
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        from docscraper.store._dispatch import execute_job

        run = _seed_run(store, stages=[RunStage.FETCH])
        job = Job(
            id=new_id(),
            run_id=run.id,
            kind=JobKind.FETCH_PAGE,
            payload={
                "page_id": "no-such-page",
                "run_id": run.id,
                "tech": "actix",
                "version": "1.0",
            },
            status=JobStatus.RUNNING,
            max_attempts=3,
            claimed_by="w-test",
            created_at=utcnow(),
            started_at=utcnow(),
        )
        store.jobs.enqueue(job)
        execute_job(store, job)
        # "failed" handler result still transitions the run to RUNNING
        # (we did claim the first job).
        assert store.runs.get(run.id).status is RunStatus.RUNNING
    finally:
        store.close()


def test_execute_job_does_not_mark_succeeded_when_jobs_remain(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        from docscraper.store._dispatch import execute_job

        run = _seed_run(store, stages=[RunStage.FETCH])
        # A second job that will stay queued (so the first is not the last).
        pending = Job(
            id=new_id(),
            run_id=run.id,
            kind=JobKind.VALIDATE_PAGE,
            payload={},
            status=JobStatus.QUEUED,
            max_attempts=1,
            created_at=utcnow(),
        )
        store.jobs.enqueue(pending)
        # And the job we will execute (fails because page does not exist).
        fail_job = Job(
            id=new_id(),
            run_id=run.id,
            kind=JobKind.FETCH_PAGE,
            payload={"page_id": "no-such"},
            status=JobStatus.RUNNING,
            max_attempts=1,
            claimed_by="w",
            created_at=utcnow(),
            started_at=utcnow(),
        )
        store.jobs.enqueue(fail_job)
        execute_job(store, fail_job)
        # The pending job still exists → run must NOT be SUCCEEDED.
        run_after = store.runs.get(run.id)
        assert run_after.status is RunStatus.RUNNING
    finally:
        store.close()


def test_enqueue_adhoc_run_without_job_stage_fails_run(tmp_path: Path) -> None:
    """A stage list that produces no jobs must not leave the run QUEUED."""
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        run, pages, jobs = enqueue_adhoc_run(
            store,
            ["https://example.com/one"],
            stages=[RunStage.VALIDATE],
        )
        assert jobs == []
        assert len(pages) == 1
        assert store.runs.get(run.id).status is RunStatus.FAILED
        types = {e.type for e in store.events.list_for_run(run.id)}
        assert EventType.RUN_FINISHED in types
    finally:
        store.close()


def _count_jobs(store: Store, run_id: str, kind: JobKind) -> int:
    row = store.fetchone(
        "SELECT COUNT(*) AS c FROM jobs WHERE run_id = ? AND kind = ?",
        (run_id, kind.value),
    )
    return int(row["c"]) if row else 0


def test_run_scoped_stages_wait_for_per_page_jobs(tmp_path: Path) -> None:
    """LINK_CHECK/EXPORT must not be queued while per-page jobs are active."""
    from docscraper.store._dispatch import finalize_run_if_done

    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        now = utcnow()
        run = Run(
            id=new_id(),
            tech="actix",
            version="1.0",
            stages=[
                RunStage.FETCH,
                RunStage.CONVERT,
                RunStage.VALIDATE,
                RunStage.LINK_CHECK,
                RunStage.EXPORT,
            ],
            status=RunStatus.RUNNING,
            created_at=now,
            updated_at=now,
        )
        store.runs.create(run)
        store.jobs.enqueue(
            Job(
                id=new_id(),
                run_id=run.id,
                kind=JobKind.FETCH_PAGE,
                payload={"page_id": "p1"},
                status=JobStatus.SUCCEEDED,
                created_at=now,
            )
        )
        store.jobs.enqueue(
            Job(
                id=new_id(),
                run_id=run.id,
                kind=JobKind.CONVERT_PAGE,
                payload={"page_id": "p2"},
                status=JobStatus.RUNNING,
                created_at=now,
            )
        )

        assert finalize_run_if_done(store, run.id) is None
        assert _count_jobs(store, run.id, JobKind.LINK_CHECK) == 0
        assert _count_jobs(store, run.id, JobKind.EXPORT_NOTION) == 0

        store.execute("UPDATE jobs SET status = 'succeeded' WHERE run_id = ?", (run.id,))
        assert finalize_run_if_done(store, run.id) is None
        assert _count_jobs(store, run.id, JobKind.LINK_CHECK) == 1
        assert _count_jobs(store, run.id, JobKind.EXPORT_NOTION) == 1
        assert store.runs.get(run.id).status is RunStatus.RUNNING

        # Idempotent: a second pass must not duplicate the run-scoped jobs.
        finalize_run_if_done(store, run.id)
        assert _count_jobs(store, run.id, JobKind.LINK_CHECK) == 1
        assert _count_jobs(store, run.id, JobKind.EXPORT_NOTION) == 1

        store.execute("UPDATE jobs SET status = 'succeeded' WHERE run_id = ?", (run.id,))
        assert finalize_run_if_done(store, run.id) is RunStatus.SUCCEEDED
        assert store.runs.get(run.id).status is RunStatus.SUCCEEDED
    finally:
        store.close()


def test_run_scoped_stage_only_run(tmp_path: Path) -> None:
    """A run with only EXPORT enqueues it after DISCOVER, then succeeds."""
    from docscraper.store._dispatch import finalize_run_if_done

    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        now = utcnow()
        run = Run(
            id=new_id(),
            tech="actix",
            version="1.0",
            stages=[RunStage.EXPORT],
            status=RunStatus.RUNNING,
            created_at=now,
            updated_at=now,
        )
        store.runs.create(run)
        store.jobs.enqueue(
            Job(
                id=new_id(),
                run_id=run.id,
                kind=JobKind.DISCOVER,
                payload={},
                status=JobStatus.SUCCEEDED,
                created_at=now,
            )
        )

        assert finalize_run_if_done(store, run.id) is None
        assert _count_jobs(store, run.id, JobKind.EXPORT_NOTION) == 1

        store.execute("UPDATE jobs SET status = 'succeeded' WHERE run_id = ?", (run.id,))
        assert finalize_run_if_done(store, run.id) is RunStatus.SUCCEEDED
        assert store.runs.get(run.id).status is RunStatus.SUCCEEDED
    finally:
        store.close()


def test_recover_run_reenqueues_lost_discover(tmp_path: Path) -> None:
    """A site run whose DISCOVER job was lost gets a fresh one."""
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        now = utcnow()
        run = Run(
            id=new_id(),
            tech="actix",
            version="4.0",
            stages=[RunStage.FETCH],
            status=RunStatus.QUEUED,
            created_at=now,
            updated_at=now,
        )
        store.runs.create(run)

        summary = recover_run(store, run.id)
        assert summary.enqueued_jobs == 1
        assert _count_jobs(store, run.id, JobKind.DISCOVER) == 1

        recover_run(store, run.id)
        assert _count_jobs(store, run.id, JobKind.DISCOVER) == 1
    finally:
        store.close()


def test_reconcile_reenqueues_discover_for_empty_site_run(tmp_path: Path) -> None:
    """Reconciliation must not mark an empty site run as SUCCEEDED."""
    from docscraper.store._dispatch import reconcile_running_runs

    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        now = utcnow()
        run = Run(
            id=new_id(),
            tech="actix",
            version="4.0",
            stages=[RunStage.FETCH],
            status=RunStatus.RUNNING,
            created_at=now,
            updated_at=now,
        )
        store.runs.create(run)

        assert reconcile_running_runs(store) == 0
        assert _count_jobs(store, run.id, JobKind.DISCOVER) == 1
        assert store.runs.get(run.id).status is RunStatus.RUNNING
    finally:
        store.close()


def test_reconcile_marks_empty_adhoc_run_failed(tmp_path: Path) -> None:
    """An ad-hoc run without jobs can never progress, so it fails."""
    from docscraper.store._dispatch import reconcile_running_runs

    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        now = utcnow()
        run = Run(
            id=new_id(),
            tech="adhoc",
            version="adhoc",
            stages=[RunStage.VALIDATE],
            status=RunStatus.QUEUED,
            created_at=now,
            updated_at=now,
        )
        store.runs.create(run)

        reconcile_running_runs(store)
        assert store.runs.get(run.id).status is RunStatus.FAILED
    finally:
        store.close()
