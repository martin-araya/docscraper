"""Unit tests for run log and diagnostics API endpoints (Phase 64)."""

from __future__ import annotations

import contextlib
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
from docscraper.core.run_logger import RunLogger
from docscraper.store.connection import Store

AUTH = {"Authorization": "Bearer test-secret"}


def _create_test_run(open_db: Store, *, run_id: str | None = None) -> Run:
    run = Run(
        id=run_id or new_id(),
        tech="adhoc",
        version="latest",
        status=RunStatus.RUNNING,
        started_at=utcnow(),
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    open_db.runs.create(run)
    return run


def test_get_run_log_success(client: TestClient, open_db: Store, tmp_path: Path) -> None:
    run = _create_test_run(open_db)
    log_file = Path("out/runs") / run.id / "log.txt"
    rlog = RunLogger(run.id, log_path=log_file)
    rlog.log_discover("https://example.com/test", origin="direct")
    rlog.log_fetch("https://example.com/test", status_code=200, elapsed_ms=45.0)

    try:
        resp = client.get(f"/v1/runs/{run.id}/log", headers=AUTH)
        assert resp.status_code == 200
        content_type = resp.headers.get("content-type") or ""
        assert "text/plain" in content_type
        text = resp.text
        assert f"[{run.id}]" in text
        assert "[DISCOVER]" in text
        assert "[FETCH]" in text
    finally:
        if log_file.exists():
            log_file.unlink()
        ndjson_file = log_file.with_suffix(".ndjson")
        if ndjson_file.exists():
            ndjson_file.unlink()
        if log_file.parent.exists():
            with contextlib.suppress(Exception):
                log_file.parent.rmdir()


def test_get_run_log_not_found(client: TestClient) -> None:
    resp = client.get("/v1/runs/non-existent-run-999/log", headers=AUTH)
    assert resp.status_code == 404
    body = resp.json()
    assert body["error"] == "not_found"


def test_get_run_log_file_missing_on_disk(client: TestClient, open_db: Store) -> None:
    run = _create_test_run(open_db)
    log_file = Path("out/runs") / run.id / "log.txt"
    if log_file.exists():
        log_file.unlink()

    resp = client.get(f"/v1/runs/{run.id}/log", headers=AUTH)
    assert resp.status_code == 404
    body = resp.json()
    assert body["error"] == "not_found"


def test_get_run_diagnostics_success(client: TestClient, open_db: Store) -> None:
    run = _create_test_run(open_db)

    # Inserción de páginas en DB para diagnosticar
    p1 = Page(
        id=new_id(),
        run_id=run.id,
        tech=run.tech,
        version=run.version,
        source_url="https://example.com/ok",  # type: ignore[arg-type]
        status=PageStatus.SCRAPED,
        http_status=200,
        markdown_path=f"out/adhoc/{run.id}/ok.md",
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    p2 = Page(
        id=new_id(),
        run_id=run.id,
        tech=run.tech,
        version=run.version,
        source_url="https://example.com/missing",  # type: ignore[arg-type]
        status=PageStatus.FAILED,
        http_status=404,
        error="HTTP 404 Client Error: Not Found",
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    open_db.pages.upsert(p1)
    open_db.pages.upsert(p2)

    resp = client.get(f"/v1/runs/{run.id}/diagnostics", headers=AUTH)
    assert resp.status_code == 200
    data = resp.json()

    assert data["run_id"] == run.id
    assert data["total_links"] == 2
    assert data["processed"] == 2
    assert data["succeeded"] == 1
    assert data["suspicious"] == 0
    assert data["duplicates"] == 0
    assert data["failed"] == 1
    assert len(data["failures"]) == 1

    failure = data["failures"][0]
    assert failure["url"] == "https://example.com/missing"
    assert failure["stage"] == "FETCH"
    assert failure["error_type"] == "HTTP_404"
    assert "Recurso no encontrado" in failure["friendly_message"]


def test_get_run_diagnostics_not_found(client: TestClient) -> None:
    resp = client.get("/v1/runs/non-existent-run-999/diagnostics", headers=AUTH)
    assert resp.status_code == 404
    assert resp.json()["error"] == "not_found"
