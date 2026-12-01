"""End-to-end tests against a real Robyn server (subprocess).

These tests complement the in-process ``TestClient`` suite with the
real HTTP path: actual sockets, real subprocess, real CLI wiring.
The TestClient skips ``after_request`` middleware (a documented
Fase 20 limitation), so these tests cover the full middleware
chain end-to-end.

Each test launches a fresh server via :func:`real_server`, which
uses a temporary DB and config dir.
"""

from __future__ import annotations

import json
import time

import httpx
import pytest

from ._server import real_server

AUTH = {"Authorization": "Bearer integration-secret"}


# ---------------------------------------------------------------------------
# /health, /ready
# ---------------------------------------------------------------------------


def test_health_returns_200(tmp_path):
    with real_server(tmp_path=tmp_path) as server:
        r = server.get("/health")
        assert r.status_code == 200
        body = r.json()
        assert body["ok"] is True
        assert body["service"] == "docscraper"


def test_ready_returns_200_with_db_counts(tmp_path):
    with real_server(tmp_path=tmp_path) as server:
        r = server.get("/ready")
        assert r.status_code == 200
        body = r.json()
        assert body["ok"] is True
        assert body["pages"] == 0
        assert body["running_jobs"] == 0


# ---------------------------------------------------------------------------
# auth
# ---------------------------------------------------------------------------


def test_runs_requires_token(tmp_path):
    with real_server(tmp_path=tmp_path) as server:
        r = server.get("/v1/runs")
        assert r.status_code == 401
        assert "unauthorized" in r.json()["type"]


def test_runs_wrong_token_is_401(tmp_path):
    with real_server(tmp_path=tmp_path) as server:
        r = server.get("/v1/runs", headers={"Authorization": "Bearer wrong"})
        assert r.status_code == 401


def test_runs_correct_token_is_accepted(tmp_path):
    with real_server(tmp_path=tmp_path) as server:
        r = server.get("/v1/runs", headers=AUTH)
        assert r.status_code == 200
        assert "items" in r.json()


# ---------------------------------------------------------------------------
# POST /v1/runs + idempotency
# ---------------------------------------------------------------------------


def test_post_runs_returns_202_with_id(tmp_path):
    with real_server(tmp_path=tmp_path) as server:
        r = server.post(
            "/v1/runs",
            json={"tech": "actix", "version": "1.0"},
            headers=AUTH,
        )
        assert r.status_code == 202
        run_id = r.json()["run"]["id"]
        assert run_id


def test_idempotency_key_returns_same_run(tmp_path):
    with real_server(tmp_path=tmp_path) as server:
        key = f"k-{tmp_path.name}-idem"
        headers = {**AUTH, "Idempotency-Key": key}
        r1 = server.post(
            "/v1/runs",
            json={"tech": "actix", "version": "1.0"},
            headers=headers,
        )
        r2 = server.post(
            "/v1/runs",
            json={"tech": "actix", "version": "1.0"},
            headers=headers,
        )
        assert r1.status_code == 202
        assert r2.status_code == 200
        assert r1.json()["run"]["id"] == r2.json()["run"]["id"]


def test_validation_error_returns_422(tmp_path):
    with real_server(tmp_path=tmp_path) as server:
        r = server.post("/v1/runs", json={"tech": ""}, headers=AUTH)
        assert r.status_code == 422


# ---------------------------------------------------------------------------
# cancel
# ---------------------------------------------------------------------------


def test_cancel_then_recancel_returns_409(tmp_path):
    with real_server(tmp_path=tmp_path) as server:
        create = server.post(
            "/v1/runs",
            json={"tech": "actix", "version": "1.0"},
            headers=AUTH,
        )
        run_id = create.json()["run"]["id"]
        c1 = server.post(f"/v1/runs/{run_id}/cancel", headers=AUTH)
        assert c1.status_code == 200
        c2 = server.post(f"/v1/runs/{run_id}/cancel", headers=AUTH)
        assert c2.status_code == 409
        assert "already_finished" in c2.json()["error"]


# ---------------------------------------------------------------------------
# body limit
# ---------------------------------------------------------------------------


def test_body_limit_returns_413(tmp_path):
    with real_server(tmp_path=tmp_path) as server:
        # 1 MiB + 1 byte body; default api_max_body_bytes is 1 MiB.
        big = b"x" * (1024 * 1024 + 1)
        r = server.post(
            "/v1/runs",
            content=big,
            headers={**AUTH, "Content-Type": "application/json"},
        )
        assert r.status_code == 413
        assert "payload_too_large" in r.json()["type"]


# ---------------------------------------------------------------------------
# shared-nothing verification (Fase 27)
# ---------------------------------------------------------------------------


def test_two_apis_share_state_through_sqlite(tmp_path):
    """Two Robyn subprocesses against the same db_path see the
    same data — proves the shared-nothing model empirically.
    """
    # Launch server A, write a run, shut it down.
    with real_server(tmp_path=tmp_path) as server_a:
        r = server_a.post(
            "/v1/runs",
            json={"tech": "actix", "version": "1.0"},
            headers=AUTH,
        )
        assert r.status_code == 202
        run_id_a = r.json()["run"]["id"]
    # Server A is down. Launch server B against the same db_path.
    with real_server(tmp_path=tmp_path) as server_b:
        r = server_b.get(f"/v1/runs/{run_id_a}", headers=AUTH)
        assert r.status_code == 200
        assert r.json()["run"]["id"] == run_id_a
