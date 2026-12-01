"""Integration tests for ad-hoc link routes against a real Robyn server (Fase 63)."""

from __future__ import annotations

from pathlib import Path

from tests.integration.api._server import real_server

AUTH = {"Authorization": "Bearer integration-secret"}


def test_real_server_post_runs_links_accepted(tmp_path: Path) -> None:
    with real_server(tmp_path=tmp_path) as server:
        resp = server.post(
            "/v1/runs/links",
            json={
                "urls": [
                    "https://docsite.org/docs/page-one",
                    "https://docsite.org/docs/page-two",
                ],
                "tech": "adhoc",
                "name": "real_server_test",
            },
            headers=AUTH,
        )
        assert resp.status_code == 202
        body = resp.json()
        assert body["status"] == "accepted"
        assert body["total_links"] == 2
        assert body["valid_links"] == 2
        assert body["rejected_links"] == 0
        assert body["enqueued_jobs"] == 2
        assert body["run_id"]


def test_real_server_upload_links_accepted(tmp_path: Path) -> None:
    with real_server(tmp_path=tmp_path) as server:
        file_bytes = b"https://example.io/alpha\nhttps://example.io/beta\n"
        resp = server.post(
            "/v1/runs/upload-links",
            files={"file": ("links.txt", file_bytes, "text/plain")},
            headers=AUTH,
        )
        assert resp.status_code == 202
        body = resp.json()
        assert body["status"] == "accepted"
        assert body["valid_links"] == 2
        assert body["enqueued_jobs"] == 2


def test_real_server_empty_links_validation_422(tmp_path: Path) -> None:
    with real_server(tmp_path=tmp_path) as server:
        resp = server.post(
            "/v1/runs/links",
            json={"urls": []},
            headers=AUTH,
        )
        assert resp.status_code == 422
        body = resp.json()
        assert "detail" in body or "error" in body or body.get("status") == 422
