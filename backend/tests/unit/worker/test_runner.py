"""Tests for the WorkerRunner and the worker handlers (Phase 17)."""

from __future__ import annotations

import asyncio
import sqlite3
import time
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from docscraper.core.models import (
    EventLevel,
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
from docscraper.store.connection import Store
from docscraper.store.migrations import MigrationRunner, discover_migrations
from docscraper.worker.handlers import run_convert, run_fetch
from docscraper.worker.runner import (
    WorkerConfig,
    WorkerRunner,
)

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _seed_page(
    store: Store,
    *,
    source_url: str = "https://example.com/x/",
    tech: str = "actix",
    version: str = "1.0",
    etag: str | None = None,
    last_modified: str | None = None,
    markdown_path: str | None = None,
    file_path: str | None = None,
    content_hash: str | None = "h1",
    status: PageStatus = PageStatus.PENDING,
) -> Page:
    now = utcnow()
    page = Page(
        id=new_id(),
        tech=tech,
        version=version,
        source_url=source_url,  # type: ignore[arg-type]
        etag=etag,
        last_modified=last_modified,
        status=status,
        file_path=file_path,
        markdown_path=markdown_path,
        content_hash=content_hash,
        scraped_at=now,
        created_at=now,
        updated_at=now,
    )
    store.pages.upsert(page)
    return page


def _seed_db(tmp_path: Path) -> Path:
    """Create a fresh DB with migrations applied."""
    db = tmp_path / "store.sqlite"
    db.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db))
    try:
        runner = MigrationRunner(conn)
        runner.apply()
    finally:
        conn.close()
    return db


def _enqueue(store: Store, *, kind: JobKind, payload: dict[str, str] | None = None) -> Job:
    now = utcnow()
    job = Job(
        id=new_id(),
        run_id="run-1",
        kind=kind,
        payload=payload or {},
        status=JobStatus.QUEUED,
        max_attempts=3,
        created_at=now,
        started_at=now,
    )
    # Note: store.queue is the dispatcher (claim/complete/fail),
    # while store.jobs is the JobRepository (enqueue, list).
    store.jobs.enqueue(job)
    return job


# ---------------------------------------------------------------------------
# run_fetch
# ---------------------------------------------------------------------------


def test_run_fetch_updates_file_path_and_hash(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A 200 with no etag/last_modified headers still updates the row."""
    from docscraper.core.config import Settings
    from docscraper.http.client import FetchResult

    class _FakeHttp:
        @staticmethod
        def from_settings(settings: object) -> _FakeHttp:
            return _FakeHttp()

        def fetch_sync(self, url, headers=None):  # type: ignore[no-untyped-def]
            return FetchResult(
                status=200,
                url=url,
                final_url=url,
                body=b"<html><body><h1>X</h1></body></html>",
                etag=None,
                last_modified=None,
                content_type="text/html",
                content_encoding=None,
                duration_ms=1.0,
                from_cache=False,
                attempts=1,
                bytes_downloaded=33,
            )

    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        page = _seed_page(store, file_path=None, content_hash=None)
        settings = Settings(
            http_user_agent="test",
            db_path=db,
            output_dir=tmp_path / "out",
        )
        import docscraper.worker.handlers as handlers_mod

        monkeypatch.setattr(handlers_mod, "HttpClient", _FakeHttp)
        result = run_fetch(store, _fake_job_for(page.id), settings=settings)
        assert result == "ok"
        updated = store.pages.find_by_id(page.id)
        assert updated is not None
        assert updated.file_path is not None
        assert updated.content_hash is not None
        assert updated.status == PageStatus.SCRAPED
    finally:
        store.close()


def test_run_fetch_normalizes_last_modified_to_iso(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """RFC 1123 ``Last-Modified`` must be stored as ISO so the row rehydrates.

    Regression: the handler used to write the raw header
    (``Mon, 23 Nov 2026 17:56:29 GMT``) into ``pages.last_modified``,
    which is a ``datetime`` on the model. Any later ``find_by_id``
    raised ``DomainValidationError: failed to rehydrate Page from row``.
    """
    from docscraper.core.config import Settings
    from docscraper.http.client import FetchResult

    class _FakeHttp:
        @staticmethod
        def from_settings(settings: object) -> _FakeHttp:
            return _FakeHttp()

        def fetch_sync(self, url, headers=None):  # type: ignore[no-untyped-def]
            return FetchResult(
                status=200,
                url=url,
                final_url=url,
                body=b"<html><body><h1>X</h1></body></html>",
                etag='"abc"',
                last_modified="Mon, 23 Nov 2026 17:56:29 GMT",
                content_type="text/html",
                content_encoding=None,
                duration_ms=1.0,
                from_cache=False,
                attempts=1,
                bytes_downloaded=33,
            )

    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        page = _seed_page(store, file_path=None, content_hash=None)
        settings = Settings(
            http_user_agent="test",
            db_path=db,
            output_dir=tmp_path / "out",
        )
        import docscraper.worker.handlers as handlers_mod

        monkeypatch.setattr(handlers_mod, "HttpClient", _FakeHttp)
        assert run_fetch(store, _fake_job_for(page.id), settings=settings) == "ok"

        raw = store.fetchone("SELECT last_modified FROM pages WHERE id = ?", (page.id,))
        assert raw is not None
        assert raw["last_modified"] == "2026-11-23T17:56:29+00:00"

        updated = store.pages.find_by_id(page.id)
        assert updated is not None
        assert updated.last_modified == datetime(2026, 11, 23, 17, 56, 29, tzinfo=UTC)
    finally:
        store.close()


def _fake_job_for(page_id: str) -> Job:
    now = utcnow()
    return Job(
        id="j1",
        run_id="r1",
        kind=JobKind.FETCH_PAGE,
        payload={"page_id": page_id},
        status=JobStatus.RUNNING,
        max_attempts=3,
        created_at=now,
        started_at=now,
    )


# ---------------------------------------------------------------------------
# run_convert
# ---------------------------------------------------------------------------


def test_run_convert_skips_when_markdown_path_set(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        page = _seed_page(
            store,
            file_path=str(tmp_path / "x.html"),
            markdown_path=str(tmp_path / "x.md"),
        )
        from docscraper.core.config import Settings

        settings = Settings(
            http_user_agent="test",
            db_path=db,
            output_dir=tmp_path / "out",
        )
        result = run_convert(store, _fake_job_for(page.id), settings=settings)
        assert result == "skipped"
    finally:
        store.close()


def test_run_convert_writes_markdown(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        html = tmp_path / "x.html"
        html.write_text(
            "<html><head><title>X</title></head><body><h1>Title</h1></body></html>",
            encoding="utf-8",
        )
        page = _seed_page(
            store,
            file_path=str(html),
            markdown_path=None,
        )
        from docscraper.core.config import Settings

        settings = Settings(
            http_user_agent="test",
            db_path=db,
            output_dir=tmp_path / "out",
        )
        result = run_convert(store, _fake_job_for(page.id), settings=settings)
        assert result == "ok"
        updated = store.pages.find_by_id(page.id)
        assert updated is not None
        assert updated.markdown_path is not None
    finally:
        store.close()


# ---------------------------------------------------------------------------
# WorkerRunner
# ---------------------------------------------------------------------------


def test_worker_runner_processes_one_job(tmp_path: Path) -> None:
    """Enqueue a stub job; the runner should claim it and complete it.

    Fase 35: ``DISCOVER`` is no longer a stub. We use
    ``VALIDATE_PAGE`` against a real (seeded) page so the worker
    completes one job without needing the network.
    """
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        md = tmp_path / "x.md"
        md.write_text(
            "---\ntitle: t\n---\n# Hello\n\nThis is enough body to pass MinLength.\n"
            "Lorem ipsum dolor sit amet, consectetur adipiscing elit, "
            "sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.\n",
            encoding="utf-8",
        )
        page = _seed_page(
            store,
            file_path=str(tmp_path / "x.html"),
            markdown_path=str(md),
        )
        _enqueue(
            store,
            kind=JobKind.VALIDATE_PAGE,
            payload={"page_id": page.id, "run_id": "run-1", "tech": "actix", "version": "1.0"},
        )
    finally:
        store.close()

    config = WorkerConfig(
        db_path=db,
        worker_id="w-test",
        concurrency=1,
        lease_seconds=10,
        max_jobs=1,
        use_process_pool=False,  # avoid fork-spawn issues in tests
    )
    runner = WorkerRunner(config)
    stats = asyncio.run(runner.run())
    assert stats.jobs_processed == 1
    assert stats.jobs_failed == 0


def test_worker_runner_respects_max_jobs(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        md = tmp_path / "x.md"
        md.write_text("# H\n\nLorem ipsum dolor sit amet.\n" * 20, encoding="utf-8")
        for _ in range(3):
            page = _seed_page(
                store,
                file_path=str(tmp_path / "x.html"),
                markdown_path=str(md),
            )
            _enqueue(
                store,
                kind=JobKind.VALIDATE_PAGE,
                payload={
                    "page_id": page.id,
                    "run_id": "run-1",
                    "tech": "actix",
                    "version": "1.0",
                },
            )
    finally:
        store.close()
    config = WorkerConfig(
        db_path=db,
        worker_id="w-test",
        concurrency=1,
        lease_seconds=10,
        max_jobs=2,
        use_process_pool=False,
    )
    runner = WorkerRunner(config)
    stats = asyncio.run(runner.run())
    assert stats.jobs_processed == 2


def test_worker_runner_reaps_expired_leases(tmp_path: Path) -> None:
    """A job whose lease expired must be reclaimable by another worker."""
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        # Insert a job whose lease expired 1 minute ago.
        now = utcnow()
        expired = datetime.now(UTC) - timedelta(minutes=1)
        # Seed a real page + markdown so the handler succeeds after the lease is reaped.
        md = tmp_path / "x.md"
        md.write_text("# H\n\nLorem ipsum dolor sit amet.\n" * 20, encoding="utf-8")
        page = _seed_page(
            store,
            file_path=str(tmp_path / "x.html"),
            markdown_path=str(md),
        )
        job = Job(
            id=new_id(),
            run_id="run-1",
            kind=JobKind.VALIDATE_PAGE,
            payload={
                "page_id": page.id,
                "run_id": "run-1",
                "tech": "actix",
                "version": "1.0",
            },
            status=JobStatus.RUNNING,
            max_attempts=3,
            claimed_by="w-dead",
            lease_expires_at=expired.isoformat(),
            created_at=now,
            started_at=now,
        )
        store.jobs.enqueue(job)
    finally:
        store.close()
    config = WorkerConfig(
        db_path=db,
        worker_id="w-alive",
        concurrency=1,
        lease_seconds=10,
        max_jobs=1,
        use_process_pool=False,
    )
    runner = WorkerRunner(config)
    stats = asyncio.run(runner.run())
    assert stats.jobs_processed == 1


def test_worker_runner_handles_handler_failure(tmp_path: Path) -> None:
    """A handler that returns "failed" should mark the job failed (not crash)."""
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        now = utcnow()
        job = Job(
            id="j-broken",
            run_id="r1",
            kind=JobKind.FETCH_PAGE,
            payload={"page_id": "nonexistent"},
            status=JobStatus.QUEUED,
            max_attempts=1,
            created_at=now,
            started_at=now,
        )
        store.jobs.enqueue(job)
    finally:
        store.close()
    config = WorkerConfig(
        db_path=db,
        worker_id="w-test",
        concurrency=1,
        lease_seconds=10,
        max_jobs=1,
        use_process_pool=False,
        poll_interval_seconds=0.05,
    )
    runner = WorkerRunner(config)
    stats = asyncio.run(runner.run())
    assert stats.jobs_failed == 1
    assert stats.jobs_processed == 0
    # Regression: a handler that returns "failed" must reach dead_letter
    # (max_attempts=1), not be recorded as succeeded.
    store = Store.open(db)
    try:
        assert store.jobs.get("j-broken").status is JobStatus.DEAD_LETTER
        types = {e.type for e in store.events.list_for_run("r1")}
        assert EventType.JOB_DEAD_LETTER in types
    finally:
        store.close()


def test_worker_runner_marks_run_failed_when_handler_reports_failure(
    tmp_path: Path,
) -> None:
    """A dead-lettered job must leave the run in FAILED, not RUNNING."""
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        now = utcnow()
        run = Run(
            id=new_id(),
            tech="actix",
            version="1.0",
            stages=[RunStage.FETCH],
            status=RunStatus.QUEUED,
            created_at=now,
            updated_at=now,
        )
        store.runs.create(run)
        job = Job(
            id=new_id(),
            run_id=run.id,
            kind=JobKind.FETCH_PAGE,
            payload={"page_id": "missing"},
            status=JobStatus.QUEUED,
            max_attempts=1,
            created_at=now,
        )
        store.jobs.enqueue(job)
    finally:
        store.close()
    runner = WorkerRunner(
        WorkerConfig(
            db_path=db,
            worker_id="w-test",
            concurrency=1,
            lease_seconds=10,
            max_jobs=1,
            use_process_pool=False,
            poll_interval_seconds=0.05,
        )
    )
    stats = asyncio.run(runner.run())
    assert stats.jobs_failed == 1
    store = Store.open(db)
    try:
        assert store.jobs.get(job.id).status is JobStatus.DEAD_LETTER
        assert store.runs.get(run.id).status is RunStatus.FAILED
    finally:
        store.close()


def test_worker_runner_marks_run_succeeded_when_last_job_succeeds(
    tmp_path: Path,
) -> None:
    """Completing the last job of a run must finalize the run as SUCCEEDED."""
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        now = utcnow()
        run = Run(
            id=new_id(),
            tech="actix",
            version="1.0",
            stages=[RunStage.VALIDATE],
            status=RunStatus.QUEUED,
            created_at=now,
            updated_at=now,
        )
        store.runs.create(run)
        md = tmp_path / "x.md"
        md.write_text("# H\n\nLorem ipsum dolor sit amet.\n" * 20, encoding="utf-8")
        page = _seed_page(
            store,
            file_path=str(tmp_path / "x.html"),
            markdown_path=str(md),
        )
        job = Job(
            id=new_id(),
            run_id=run.id,
            kind=JobKind.VALIDATE_PAGE,
            payload={
                "page_id": page.id,
                "run_id": run.id,
                "tech": "actix",
                "version": "1.0",
            },
            status=JobStatus.QUEUED,
            max_attempts=1,
            created_at=now,
        )
        store.jobs.enqueue(job)
    finally:
        store.close()
    runner = WorkerRunner(
        WorkerConfig(
            db_path=db,
            worker_id="w-test",
            concurrency=1,
            lease_seconds=10,
            max_jobs=1,
            use_process_pool=False,
            poll_interval_seconds=0.05,
        )
    )
    stats = asyncio.run(runner.run())
    assert stats.jobs_processed == 1
    store = Store.open(db)
    try:
        assert store.jobs.get(job.id).status is JobStatus.SUCCEEDED
        assert store.runs.get(run.id).status is RunStatus.SUCCEEDED
    finally:
        store.close()


def test_worker_runner_stop_signal_exits(tmp_path: Path) -> None:
    """``runner.stop()`` causes the loop to exit after the current iteration."""
    db = _seed_db(tmp_path)
    config = WorkerConfig(
        db_path=db,
        worker_id="w-stop",
        concurrency=1,
        lease_seconds=10,
        use_process_pool=False,
    )
    runner = WorkerRunner(config)

    async def _stop_after() -> None:
        await asyncio.sleep(0.2)
        runner.stop()

    async def _drive() -> None:
        await asyncio.gather(runner.run(), _stop_after())

    asyncio.run(_drive())
    assert runner.stats.finished_at > 0


def test_lease_keeper_renews_job_lease(tmp_path: Path) -> None:
    """A long-running job keeps its lease alive instead of being reaped."""
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        now = utcnow()
        job = Job(
            id=new_id(),
            run_id="run-lease",
            kind=JobKind.FETCH_PAGE,
            payload={},
            status=JobStatus.RUNNING,
            claimed_by="w-lease",
            attempts=1,
            lease_expires_at=(now + timedelta(seconds=1)).isoformat(),
            created_at=now,
            started_at=now,
        )
        store.jobs.enqueue(job)
        before = store.jobs.get(job.id).lease_expires_at
    finally:
        store.close()

    from docscraper.worker.lease import LeaseKeeper

    with LeaseKeeper(db, job.id, "w-lease", 2, interval_seconds=0.05):
        time.sleep(0.2)

    store = Store.open(db)
    try:
        after = store.jobs.get(job.id).lease_expires_at
    finally:
        store.close()
    assert after is not None
    assert after != before


def test_reconcile_running_runs_finalizes_terminal_runs(tmp_path: Path) -> None:
    """A stale RUNNING run with terminal jobs must be finalized once."""
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        now = utcnow()
        run = Run(
            id=new_id(),
            tech="actix",
            version="1.0",
            stages=[RunStage.FETCH],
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
                payload={},
                status=JobStatus.DEAD_LETTER,
                max_attempts=1,
                created_at=now,
            )
        )
        from docscraper.store._dispatch import reconcile_running_runs

        assert reconcile_running_runs(store) == 1
        assert store.runs.get(run.id).status is RunStatus.FAILED
    finally:
        store.close()
