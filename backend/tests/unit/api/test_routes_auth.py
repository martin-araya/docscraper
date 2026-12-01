"""Endpoint tests for ``POST /v1/auth/stream-token`` (Fase 48).

Covers the body validation (``scope`` vs. ``run_id`` shortcut,
exactly-one rule), the resource existence check for run-bound
scopes, the new ``scope`` field in the response, and the
Fase 38 ``run_id`` shortcut path (still accepted).
"""

from __future__ import annotations

import time
from pathlib import Path

from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.api.auth_stream import (
    STREAM_TOKEN_PREFIX,
    get_stream_signer,
    reset_stream_signer_cache,
)
from docscraper.core.config import Settings
from docscraper.core.models import Run, RunStatus, new_id, utcnow
from docscraper.store.connection import Store


def _seed_run(db_path: Path, *, tech: str = "actix") -> Run:
    run = Run(
        id=new_id(),
        tech=tech,
        version="1.0",
        stages=[],
        status=RunStatus.RUNNING,
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    s = Store.open(db_path)
    try:
        s.runs.create(run)
    finally:
        s.close()
    return run


def _client(tmp_path: Path, *, api_token: str = "test-secret") -> TestClient:
    s = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        config_dir=tmp_path / "configs" / "sites",
        error_samples_dir=tmp_path / "errors",
        api_token=api_token,
    )
    (s.config_dir).mkdir(parents=True, exist_ok=True)
    (s.config_dir / "actix.yaml").write_text(
        "tech: actix\nname: Actix\nbase_url: https://actix.rs/\n",
        encoding="utf-8",
    )
    return TestClient(create_app(s))


# ---------------------------------------------------------------------------
# run_id shortcut (Fase 38 backwards-compat)
# ---------------------------------------------------------------------------


def test_run_id_shortcut_returns_run_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    reset_stream_signer_cache()
    client = _client(tmp_path)
    resp = client.post(
        "/v1/auth/stream-token",
        json_data={"run_id": run.id},
        headers={"Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 200, resp.text
    body = resp.json()
    assert body["scope"] == f"run:{run.id}"
    assert body["token"].startswith(STREAM_TOKEN_PREFIX)
    assert body["ttl_seconds"] == 60
    assert body["expires_at"] > int(time.time())


def test_run_id_shortcut_404_when_run_missing(tmp_path: Path) -> None:
    client = _client(tmp_path)
    resp = client.post(
        "/v1/auth/stream-token",
        json_data={"run_id": "no-such-run"},
        headers={"Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 404


# ---------------------------------------------------------------------------
# scope field (Fase 48)
# ---------------------------------------------------------------------------


def test_scope_run_returns_run_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    reset_stream_signer_cache()
    client = _client(tmp_path)
    resp = client.post(
        "/v1/auth/stream-token",
        json_data={"scope": f"run:{run.id}"},
        headers={"Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 200, resp.text
    body = resp.json()
    assert body["scope"] == f"run:{run.id}"


def test_scope_export_404_when_run_missing(tmp_path: Path) -> None:
    client = _client(tmp_path)
    resp = client.post(
        "/v1/auth/stream-token",
        json_data={"scope": "export:no-such-run"},
        headers={"Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 404


def test_scope_audit_404_when_run_missing(tmp_path: Path) -> None:
    client = _client(tmp_path)
    resp = client.post(
        "/v1/auth/stream-token",
        json_data={"scope": "audit:no-such-run"},
        headers={"Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 404


def test_scope_errors_201_no_resource(tmp_path: Path) -> None:
    client = _client(tmp_path)
    resp = client.post(
        "/v1/auth/stream-token",
        json_data={"scope": "errors"},
        headers={"Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 200, resp.text
    body = resp.json()
    assert body["scope"] == "errors"
    assert body["token"].startswith(STREAM_TOKEN_PREFIX)


def test_scope_unknown_kind_400(tmp_path: Path) -> None:
    client = _client(tmp_path)
    resp = client.post(
        "/v1/auth/stream-token",
        json_data={"scope": "nope:abc"},
        headers={"Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 400


def test_scope_empty_resource_400(tmp_path: Path) -> None:
    client = _client(tmp_path)
    resp = client.post(
        "/v1/auth/stream-token",
        json_data={"scope": "run:"},
        headers={"Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 400


# ---------------------------------------------------------------------------
# Body validation: exactly one of scope / run_id
# ---------------------------------------------------------------------------


def test_body_rejects_both_scope_and_run_id(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    resp = client.post(
        "/v1/auth/stream-token",
        json_data={"scope": "errors", "run_id": run.id},
        headers={"Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 422


def test_body_rejects_neither_scope_nor_run_id(tmp_path: Path) -> None:
    client = _client(tmp_path)
    resp = client.post(
        "/v1/auth/stream-token",
        json_data={},
        headers={"Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 422


# ---------------------------------------------------------------------------
# Auth: the endpoint itself is behind the regular middleware
# ---------------------------------------------------------------------------


def test_endpoint_requires_bearer(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    resp = client.post("/v1/auth/stream-token", json_data={"run_id": run.id})
    assert resp.status_code == 401
