"""Tests for the new worker handlers (Fase 35): discover, validate, link_check."""

from __future__ import annotations

import sqlite3
from pathlib import Path

import pytest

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
from docscraper.store import Store
from docscraper.store.migrations import MigrationRunner


def _seed_db(tmp_path: Path) -> Path:
    db = tmp_path / "store.sqlite"
    db.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db))
    try:
        MigrationRunner(conn).apply()
    finally:
        conn.close()
    return db


def _seed_run(store: Store, *, stages: list[RunStage]) -> Run:
    now = utcnow()
    run = Run(
        id=new_id(),
        tech="actix",
        version="1.0",
        stages=stages,
        force=False,
        limit=None,
        status=RunStatus.QUEUED,
        created_at=now,
        updated_at=now,
    )
    store.runs.create(run)
    return run


def _seed_page(
    store: Store,
    *,
    run_id: str,
    markdown_path: str | None = None,
    file_path: str | None = None,
    status: PageStatus = PageStatus.SCRAPED,
) -> Page:
    now = utcnow()
    page = Page(
        id=new_id(),
        tech="actix",
        version="1.0",
        source_url="https://example.com/page/",
        status=status,
        file_path=file_path,
        markdown_path=markdown_path,
        run_id=run_id,
        scraped_at=now,
        created_at=now,
        updated_at=now,
    )
    return store.pages.upsert(page)


def _job_for_run(run: Run, *, kind: JobKind, **payload: object) -> Job:
    now = utcnow()
    base = {
        "run_id": run.id,
        "tech": run.tech,
        "version": run.version,
        "stages": [s.value for s in run.stages],
    }
    base.update(payload)
    return Job(
        id=new_id(),
        run_id=run.id,
        kind=kind,
        payload=base,
        status=JobStatus.RUNNING,
        max_attempts=3,
        claimed_by="w",
        created_at=now,
        started_at=now,
    )


# ---------------------------------------------------------------------------
# run_validate
# ---------------------------------------------------------------------------


def test_run_validate_writes_quality_result(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        from docscraper.worker.handlers import run_validate

        md = tmp_path / "x.md"
        md.write_text(
            "---\ntitle: T\n---\n# Hello\n\n" + ("Lorem ipsum dolor sit amet. " * 30) + "\n",
            encoding="utf-8",
        )
        run = _seed_run(store, stages=[RunStage.VALIDATE])
        page = _seed_page(store, run_id=run.id, markdown_path=str(md))
        job = _job_for_run(run, kind=JobKind.VALIDATE_PAGE, page_id=page.id)
        result = run_validate(store, job)
        assert result == "ok"
        rows = store.fetchall("SELECT status FROM quality_results WHERE page_id = ?", (page.id,))
        assert len(rows) == 1
    finally:
        store.close()


def test_run_validate_missing_page_id(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        from docscraper.worker.handlers import run_validate

        run = _seed_run(store, stages=[RunStage.VALIDATE])
        job = _job_for_run(run, kind=JobKind.VALIDATE_PAGE)  # no page_id
        result = run_validate(store, job)
        assert result == "failed"
    finally:
        store.close()


def test_run_validate_no_markdown_path(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        from docscraper.worker.handlers import run_validate

        run = _seed_run(store, stages=[RunStage.VALIDATE])
        page = _seed_page(store, run_id=run.id, markdown_path=None)
        job = _job_for_run(run, kind=JobKind.VALIDATE_PAGE, page_id=page.id)
        result = run_validate(store, job)
        assert result == "failed"
    finally:
        store.close()


def test_run_validate_handles_short_content(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        from docscraper.worker.handlers import run_validate

        md = tmp_path / "x.md"
        md.write_text("# Hi\n", encoding="utf-8")  # too short → SUSPICIOUS
        run = _seed_run(store, stages=[RunStage.VALIDATE])
        page = _seed_page(store, run_id=run.id, markdown_path=str(md))
        job = _job_for_run(run, kind=JobKind.VALIDATE_PAGE, page_id=page.id)
        result = run_validate(store, job)
        assert result == "ok"  # handler returns ok; the row's status is "suspicious"
        rows = store.fetchall("SELECT status FROM quality_results WHERE page_id = ?", (page.id,))
        assert rows[0]["status"] == "suspicious"
    finally:
        store.close()


# ---------------------------------------------------------------------------
# run_link_check
# ---------------------------------------------------------------------------


def test_run_link_check_run_scope_writes_link_result(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    out = tmp_path / "out"
    out.mkdir()
    tech_dir = out / "actix" / "1.0" / "section"
    tech_dir.mkdir(parents=True)
    md = tech_dir / "index.md"
    md.write_text(
        "---\nsource_url: https://example.com/page/\n---\n# Hi\n\nbody\n",
        encoding="utf-8",
    )
    store = Store.open(db)
    try:
        from docscraper.worker.handlers import run_link_check

        run = _seed_run(store, stages=[RunStage.LINK_CHECK])
        job = _job_for_run(run, kind=JobKind.LINK_CHECK)
        result = run_link_check(store, job)
        assert result == "ok"
        rows = store.fetchall("SELECT tech, version FROM link_results WHERE run_id = ?", (run.id,))
        assert len(rows) == 1
        assert rows[0]["tech"] == "actix"
    finally:
        store.close()


def test_run_link_check_missing_payload(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        from docscraper.worker.handlers import run_link_check

        # Build a job without run_id/tech/version.
        job = Job(
            id=new_id(),
            run_id="r1",
            kind=JobKind.LINK_CHECK,
            payload={},
            status=JobStatus.RUNNING,
            max_attempts=1,
            claimed_by="w",
            created_at=utcnow(),
            started_at=utcnow(),
        )
        result = run_link_check(store, job)
        assert result == "failed"
    finally:
        store.close()


def test_run_link_check_per_page_mode(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    out = tmp_path / "out"
    tech_dir = out / "actix" / "1.0" / "section"
    tech_dir.mkdir(parents=True)
    md = tech_dir / "index.md"
    md.write_text(
        "---\nsource_url: https://example.com/page/\n---\n# Hi\n\nbody\n",
        encoding="utf-8",
    )
    store = Store.open(db)
    try:
        from docscraper.worker.handlers import run_link_check

        run = _seed_run(store, stages=[RunStage.LINK_CHECK])
        page = _seed_page(store, run_id=run.id, markdown_path=str(md))
        job = _job_for_run(
            run,
            kind=JobKind.LINK_CHECK,
            page_id=page.id,
        )
        result = run_link_check(store, job)
        assert result == "ok"
        rows = store.fetchall("SELECT page_id FROM link_results WHERE run_id = ?", (run.id,))
        assert len(rows) == 1
        assert rows[0]["page_id"] == page.id
    finally:
        store.close()
