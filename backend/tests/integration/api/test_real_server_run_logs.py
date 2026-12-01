"""Integration tests for run log, stream, and diagnostics against real Robyn server (Phase 64)."""

from __future__ import annotations

import shutil
from pathlib import Path

import httpx

from docscraper.core.run_logger import RunLogger
from tests.integration.api._server import real_server

AUTH = {"Authorization": "Bearer integration-secret"}


def test_real_server_get_log_and_diagnostics(tmp_path: Path) -> None:
    with real_server(tmp_path=tmp_path) as server:
        # Create a run via API
        resp = server.post(
            "/v1/runs/links",
            json={
                "urls": ["https://example.org/doc1", "https://example.org/doc2"],
                "tech": "adhoc",
            },
            headers=AUTH,
        )
        assert resp.status_code == 202
        run_id = resp.json()["run_id"]

        # Write log entries with RunLogger
        log_file = tmp_path / "out" / "runs" / run_id / "log.txt"
        rlog = RunLogger(run_id, log_path=log_file)
        rlog.log_discover("https://example.org/doc1", origin="api")
        rlog.log_fetch("https://example.org/doc1", status_code=200, elapsed_ms=50.0)
        rlog.log_summary()

        try:
            # 1. GET /v1/runs/:id/log
            log_resp = server.get(f"/v1/runs/{run_id}/log", headers=AUTH)
            assert log_resp.status_code == 200
            content_type = log_resp.headers.get("content-type") or ""
            assert "text/plain" in content_type
            assert f"[{run_id}]" in log_resp.text
            assert "[DISCOVER]" in log_resp.text
            assert "[RESUMEN FINAL]" in log_resp.text

            # 2. GET /v1/runs/:id/diagnostics
            diag_resp = server.get(f"/v1/runs/{run_id}/diagnostics", headers=AUTH)
            assert diag_resp.status_code == 200
            data = diag_resp.json()
            assert data["run_id"] == run_id
            assert "total_links" in data
            assert "failures" in data
        finally:
            shutil.rmtree(log_file.parent, ignore_errors=True)


def test_real_server_stream_log(tmp_path: Path) -> None:
    with real_server(tmp_path=tmp_path) as server:
        resp = server.post(
            "/v1/runs/links",
            json={"urls": ["https://example.org/stream-test"]},
            headers=AUTH,
        )
        assert resp.status_code == 202
        run_id = resp.json()["run_id"]

        log_file = tmp_path / "out" / "runs" / run_id / "log.txt"
        rlog = RunLogger(run_id, log_path=log_file)
        rlog.log_discover("https://example.org/stream-test", origin="api")
        rlog.log_fetch("https://example.org/stream-test", status_code=200, elapsed_ms=30.0)
        # Finalize summary to signal stream completion
        rlog.log_summary()

        try:
            with httpx.stream(
                "GET",
                f"{server.base_url}/v1/runs/{run_id}/log/stream",
                headers=AUTH,
                timeout=10.0,
            ) as stream_resp:
                assert stream_resp.status_code == 200
                chunks = list(stream_resp.iter_text())
                text = "".join(chunks)
                assert "[DISCOVER]" in text
                assert "[FETCH]" in text
                assert "[RESUMEN FINAL]" in text
        finally:
            shutil.rmtree(log_file.parent, ignore_errors=True)
