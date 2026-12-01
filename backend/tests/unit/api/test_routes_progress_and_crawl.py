"""Unit tests for progress polling, structured log querying, summary, and crawl API endpoints."""

from __future__ import annotations

import json
from pathlib import Path

from robyn.testing import TestClient

from docscraper.core.models import (
    Page,
    PageStatus,
    Run,
    RunStatus,
    new_id,
    utcnow,
)
from docscraper.core.progress import calculate_run_progress
from docscraper.core.run_logger import RunLogger
from docscraper.store.connection import Store

AUTH = {"Authorization": "Bearer test-secret"}


def _create_test_run(open_db: Store, *, run_id: str | None = None, tech: str = "nextjs") -> Run:
    run = Run(
        id=run_id or new_id(),
        tech=tech,
        version="latest",
        status=RunStatus.RUNNING,
        started_at=utcnow(),
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    open_db.runs.create(run)
    return run


def test_calculate_run_progress_metrics(open_db: Store) -> None:
    run = _create_test_run(open_db)

    # 3 pages: 1 scraped+markdown, 1 failed, 1 pending
    p1 = Page(
        id=new_id(),
        run_id=run.id,
        tech=run.tech,
        version=run.version,
        source_url="https://nextjs.org/docs",  # type: ignore[arg-type]
        status=PageStatus.SCRAPED,
        http_status=200,
        markdown_path="out/nextjs/index.md",
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    p2 = Page(
        id=new_id(),
        run_id=run.id,
        tech=run.tech,
        version=run.version,
        source_url="https://nextjs.org/docs/broken",  # type: ignore[arg-type]
        status=PageStatus.FAILED,
        http_status=404,
        error="Not Found",
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    p3 = Page(
        id=new_id(),
        run_id=run.id,
        tech=run.tech,
        version=run.version,
        source_url="https://nextjs.org/docs/app",  # type: ignore[arg-type]
        status=PageStatus.PENDING,
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    open_db.pages.upsert(p1)
    open_db.pages.upsert(p2)
    open_db.pages.upsert(p3)

    prog = calculate_run_progress(open_db, run.id)

    assert prog.run_id == run.id
    assert prog.progress.total_pages == 3
    assert prog.progress.processed_pages == 2
    assert prog.progress.percent == round(2 / 3 * 100, 1)
    assert prog.counts.scraped == 1
    assert prog.counts.converted == 1
    assert prog.counts.failed == 1
    assert prog.counts.pending == 1
    assert len(prog.recent_activity) == 2


def test_get_run_progress_api(client: TestClient, open_db: Store) -> None:
    run = _create_test_run(open_db)
    p = Page(
        id=new_id(),
        run_id=run.id,
        tech=run.tech,
        version=run.version,
        source_url="https://nextjs.org/docs",  # type: ignore[arg-type]
        status=PageStatus.SCRAPED,
        http_status=200,
        markdown_path="out/nextjs/index.md",
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    open_db.pages.upsert(p)

    resp = client.get(f"/v1/runs/{run.id}/progress", headers=AUTH)
    assert resp.status_code == 200
    data = resp.json()

    assert data["run_id"] == run.id
    assert data["progress"]["total_pages"] == 1
    assert data["progress"]["processed_pages"] == 1
    assert data["progress"]["percent"] == 100.0


def test_get_run_structured_log_api(client: TestClient, open_db: Store) -> None:
    run = _create_test_run(open_db)
    log_file = Path("out/runs") / run.id / "log.txt"
    rlog = RunLogger(run.id, log_path=log_file)
    rlog.log_discover("https://nextjs.org/docs", origin="seed")
    rlog.log_fetch("https://nextjs.org/docs", status_code=200, elapsed_ms=32.0, protocol="HTTP/2")
    rlog.log_extract(
        "https://nextjs.org/docs", adapter_name="nextjs", title="Next.js Docs", headings_count=5
    )

    try:
        resp = client.get(f"/v1/runs/{run.id}/log/structured", headers=AUTH)
        assert resp.status_code == 200
        data = resp.json()
        assert data["run_id"] == run.id
        assert data["total_returned"] == 3
        stages = [item["stage"] for item in data["items"]]
        assert stages == ["DISCOVER", "FETCH", "EXTRACT"]

        # Filter by stage
        resp_filtered = client.get(
            f"/v1/runs/{run.id}/log/structured",
            query_params={"stage": "fetch"},
            headers=AUTH,
        )
        assert resp_filtered.status_code == 200
        d_filtered = resp_filtered.json()
        assert d_filtered["total_returned"] == 1
        assert d_filtered["items"][0]["stage"] == "FETCH"
        assert d_filtered["items"][0]["details"]["status_code"] == 200

    finally:
        if log_file.exists():
            log_file.unlink()
        ndjson = log_file.with_suffix(".ndjson")
        if ndjson.exists():
            ndjson.unlink()
        if log_file.parent.exists():
            import contextlib

            with contextlib.suppress(Exception):
                log_file.parent.rmdir()


def test_get_run_summary_and_plan_api(client: TestClient, open_db: Store) -> None:
    run = _create_test_run(open_db, tech="nextjs")
    p1 = Page(
        id=new_id(),
        run_id=run.id,
        tech=run.tech,
        version=run.version,
        source_url="https://nextjs.org/docs",  # type: ignore[arg-type]
        status=PageStatus.SCRAPED,
        http_status=200,
        markdown_path="out/nextjs/index.md",
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    open_db.pages.upsert(p1)

    # Test summary endpoint
    resp_sum = client.get(f"/v1/runs/{run.id}/summary", headers=AUTH)
    assert resp_sum.status_code == 200
    data_sum = resp_sum.json()
    assert data_sum["run_id"] == run.id
    assert data_sum["total_planned"] == 1
    assert data_sum["successful_count"] == 1

    # Test plan endpoint
    resp_plan = client.get(f"/v1/runs/{run.id}/plan", headers=AUTH)
    assert resp_plan.status_code == 200
    data_plan = resp_plan.json()
    assert data_plan["root_folder"] == "nextjs"
    assert data_plan["total_urls"] == 1
    assert len(data_plan["pages"]) == 1


def test_preview_crawl_plan_api(client: TestClient) -> None:
    body = {
        "seed_url": "https://nextjs.org/docs",
        "concurrency": 3,
        "limit": 5,
    }
    resp = client.post("/v1/crawl/plan", json_data=body, headers=AUTH)
    assert resp.status_code == 200
    data = resp.json()
    assert data["root_folder"] == "nextjs"
    assert data["concurrency"] == 3
    assert data["total_urls"] > 0
    assert len(data["pages"]) <= 5
