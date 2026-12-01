"""Tests for the ``runs`` and ``sites`` routes (Phase 21-22)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from robyn.testing import TestClient

from docscraper.core.models import Run, RunStage, RunStatus, new_id
from docscraper.store.connection import Store

AUTH = {"Authorization": "Bearer test-secret"}


# ---------------------------------------------------------------------------
# /v1/runs
# ---------------------------------------------------------------------------


def test_post_runs_returns_202_with_run_id(client: TestClient) -> None:
    resp = client.post(
        "/v1/runs",
        json_data={"tech": "actix", "version": "1.0"},
        headers=AUTH,
    )
    assert resp.status_code == 202
    body = resp.json()
    assert "run" in body
    run = body["run"]
    assert run["tech"] == "actix"
    assert run["version"] == "1.0"
    assert run["status"] == "queued"
    assert run["id"]
    assert set(run["stages"]) == {s.value for s in RunStage}


def test_post_runs_persists_to_store(client: TestClient, open_db: Store) -> None:
    resp = client.post(
        "/v1/runs",
        json_data={"tech": "actix", "version": "1.0"},
        headers=AUTH,
    )
    run_id = resp.json()["run"]["id"]
    row = open_db.fetchone("SELECT id, tech, version FROM runs WHERE id = ?", (run_id,))
    assert row is not None
    assert row["tech"] == "actix"
    assert row["version"] == "1.0"


def test_post_runs_enqueues_one_discover_job(client: TestClient, open_db: Store) -> None:
    """Fase 35: a run kicks off with a single DISCOVER job; the rest
    of the pipeline is chained by the worker handlers."""
    resp = client.post(
        "/v1/runs",
        json_data={"tech": "actix", "version": "1.0", "stages": ["fetch", "convert"]},
        headers=AUTH,
    )
    run_id = resp.json()["run"]["id"]
    rows = open_db.fetchall("SELECT kind FROM jobs WHERE run_id = ? ORDER BY created_at", (run_id,))
    kinds = [r["kind"] for r in rows]
    assert kinds == ["discover"]


def test_post_runs_idempotency_key_returns_same_run(client: TestClient) -> None:
    headers = {**AUTH, "Idempotency-Key": "abc-123"}
    r1 = client.post("/v1/runs", json_data={"tech": "actix", "version": "1.0"}, headers=headers)
    r2 = client.post("/v1/runs", json_data={"tech": "actix", "version": "1.0"}, headers=headers)
    assert r1.status_code == 202
    assert r2.status_code == 200
    assert r1.json()["run"]["id"] == r2.json()["run"]["id"]


def test_post_runs_missing_token_returns_401(client: TestClient) -> None:
    resp = client.post("/v1/runs", json_data={"tech": "actix"})
    assert resp.status_code == 401


def test_post_runs_validation_error_returns_422(client: TestClient) -> None:
    resp = client.post(
        "/v1/runs",
        json_data={"tech": ""},  # min_length 1 violated
        headers=AUTH,
    )
    assert resp.status_code == 422
    body = resp.json()
    assert body["error"] == "Validation Error"
    assert any(err["loc"] == ["tech"] for err in body["detail"])


def test_get_runs_lists_with_pagination(client: TestClient) -> None:
    for _ in range(3):
        client.post("/v1/runs", json_data={"tech": "actix", "version": "1.0"}, headers=AUTH)
    resp = client.get("/v1/runs", query_params={"limit": "2"}, headers=AUTH)
    assert resp.status_code == 200
    body = resp.json()
    assert len(body["items"]) == 2
    assert body["next_cursor"] is not None


def test_get_run_by_id_returns_run(client: TestClient) -> None:
    create = client.post("/v1/runs", json_data={"tech": "actix", "version": "1.0"}, headers=AUTH)
    run_id = create.json()["run"]["id"]
    resp = client.get(f"/v1/runs/{run_id}", headers=AUTH)
    assert resp.status_code == 200
    assert resp.json()["run"]["id"] == run_id


def test_get_run_by_id_404(client: TestClient) -> None:
    resp = client.get("/v1/runs/does-not-exist", headers=AUTH)
    assert resp.status_code == 404


def test_cancel_run_marks_cancelled(client: TestClient) -> None:
    create = client.post("/v1/runs", json_data={"tech": "actix", "version": "1.0"}, headers=AUTH)
    run_id = create.json()["run"]["id"]
    resp = client.post(f"/v1/runs/{run_id}/cancel", headers=AUTH)
    assert resp.status_code == 200
    assert resp.json()["run"]["status"] == "cancelled"
    # Re-cancelling a finished run is 409.
    resp2 = client.post(f"/v1/runs/{run_id}/cancel", headers=AUTH)
    assert resp2.status_code == 409
    assert "already_finished" in resp2.json()["error"]


def test_cancel_unknown_run_404(client: TestClient) -> None:
    resp = client.post("/v1/runs/does-not-exist/cancel", headers=AUTH)
    assert resp.status_code == 404


# ---------------------------------------------------------------------------
# /v1/sites
# ---------------------------------------------------------------------------


def test_list_sites_returns_seeded_techs(client: TestClient) -> None:
    resp = client.get("/v1/sites", headers=AUTH)
    assert resp.status_code == 200
    body = resp.json()
    techs = sorted(item["tech"] for item in body["items"])
    assert "actix" in techs
    assert "react" in techs


def test_get_site_returns_full_config(client: TestClient) -> None:
    resp = client.get("/v1/sites/actix", headers=AUTH)
    assert resp.status_code == 200
    body = resp.json()
    assert body["site"]["tech"] == "actix"
    assert body["site"]["name"] == "Actix"
    assert body["site"]["base_url"] == "https://actix.rs/"


def test_get_site_404(client: TestClient) -> None:
    resp = client.get("/v1/sites/nonexistent", headers=AUTH)
    assert resp.status_code == 404


def test_list_sites_with_nested_sites_subdir(tmp_path: Path) -> None:
    """Audit 5.17 / D-11: Settings.config_dir points to base ./configs with sites/ subdirectory."""
    from docscraper.api import create_app
    from docscraper.core.config import Settings

    base_config = tmp_path / "base_configs"
    sites_dir = base_config / "sites"
    sites_dir.mkdir(parents=True)
    (sites_dir / "robyn.yaml").write_text(
        "tech: robyn\nname: Robyn\nbase_url: https://robyn.io/\n",
        encoding="utf-8",
    )
    s = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        config_dir=base_config,  # points to base dir, not base_dir/sites
        api_token="test-secret",
    )
    app = create_app(s)
    tc = TestClient(app)

    # list sites
    resp = tc.get("/v1/sites", headers={"Authorization": "Bearer test-secret"})
    assert resp.status_code == 200
    techs = [item["tech"] for item in resp.json()["items"]]
    assert "robyn" in techs

    # get site
    resp_site = tc.get("/v1/sites/robyn", headers={"Authorization": "Bearer test-secret"})
    assert resp_site.status_code == 200
    assert resp_site.json()["site"]["name"] == "Robyn"
