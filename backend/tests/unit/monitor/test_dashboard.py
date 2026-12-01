"""Unit tests for the live service and run monitoring dashboard."""

from __future__ import annotations

from pathlib import Path

from rich.console import Console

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
from docscraper.monitor.dashboard import render_dashboard_layout, run_live_monitor
from docscraper.store import Store


def test_dashboard_empty_store(tmp_path: Path) -> None:
    db_file = tmp_path / "test.sqlite"
    store = Store.open(db_file)
    try:
        layout = render_dashboard_layout(store, db_path=db_file)
        assert layout is not None
        assert layout["header"] is not None
        assert layout["body"] is not None
        assert layout["footer"] is not None
    finally:
        store.close()


def test_dashboard_with_active_run(tmp_path: Path) -> None:
    db_file = tmp_path / "test.sqlite"
    store = Store.open(db_file)
    try:
        run = Run(
            id=f"run-{new_id()[:8]}",
            tech="react",
            version="19.0.0",
            stages=[RunStage.FETCH, RunStage.CONVERT],
            status=RunStatus.RUNNING,
            started_at=utcnow(),
            created_at=utcnow(),
            updated_at=utcnow(),
        )
        store.runs.create(run)

        # Add some pages
        p1 = Page(
            id=new_id(),
            run_id=run.id,
            tech=run.tech,
            version=run.version,
            source_url="https://react.dev/reference",  # type: ignore[arg-type]
            status=PageStatus.SCRAPED,
            http_status=200,
            markdown_path="out/react/reference.md",
            created_at=utcnow(),
            updated_at=utcnow(),
        )
        p2 = Page(
            id=new_id(),
            run_id=run.id,
            tech=run.tech,
            version=run.version,
            source_url="https://react.dev/learn",  # type: ignore[arg-type]
            status=PageStatus.PENDING,
            created_at=utcnow(),
            updated_at=utcnow(),
        )
        store.pages.upsert(p1)
        store.pages.upsert(p2)

        # Add jobs
        j1 = Job(
            id=new_id(),
            run_id=run.id,
            kind=JobKind.FETCH_PAGE,
            status=JobStatus.RUNNING,
            payload={"url": "https://react.dev/learn"},
            created_at=utcnow(),
            started_at=utcnow(),
        )
        store.jobs.enqueue(j1)

        layout = render_dashboard_layout(store, run_id=run.id, db_path=db_file)
        assert layout is not None

        # Test running once with a headless Console
        cons = Console(record=True, width=120)
        run_live_monitor(db_path=db_file, run_id=run.id, once=True, console=cons)
        captured = cons.export_text()
        assert "docscraper" in captured
        assert "react" in captured
        assert "RUNNING" in captured
    finally:
        store.close()
