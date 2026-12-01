"""Parametrized error-branch tests for the docscraper API (Fase 26).

Each test exercises a single error path documented in the roadmap:
401 (no token), 400 (bad query), 404 (missing resource), 409
(cancel-twice), 422 (Pydantic validation), 413 (body limit),
429 (rate limit). The matrix is exhaustive over the error
codes the API is expected to produce.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.core.config import Settings
from docscraper.core.models import (
    Page,
    PageStatus,
    Run,
    RunStatus,
    new_id,
    utcnow,
)
from docscraper.store.connection import Store

VALID_AUTH = {"Authorization": "Bearer test-secret"}


# ---------------------------------------------------------------------------
# 401 — unauthorized (no token / wrong token)
# ---------------------------------------------------------------------------


def test_no_token_returns_401(client):
    r = client.get("/v1/runs")
    assert r.status_code == 401
    body = r.json()
    assert "type" in body
    assert "unauthorized" in body["type"]


def test_wrong_token_returns_401(client):
    r = client.get("/v1/runs", headers={"Authorization": "Bearer wrong"})
    assert r.status_code == 401


# ---------------------------------------------------------------------------
# 400 — bad query parameters
# ---------------------------------------------------------------------------


def test_pages_invalid_status_returns_400(client):
    r = client.get("/v1/pages", query_params={"status": "nope"}, headers=VALID_AUTH)
    assert r.status_code == 400
    assert r.json()["error"] == "bad_request"


def test_quality_invalid_status_returns_400(client):
    r = client.get("/v1/quality/r1", query_params={"status": "nope"}, headers=VALID_AUTH)
    assert r.status_code == 400


def test_diff_missing_params_returns_400(client):
    r = client.get("/v1/diff", headers=VALID_AUTH)
    assert r.status_code == 400


# ---------------------------------------------------------------------------
# 404 — missing resource
# ---------------------------------------------------------------------------


def test_get_run_missing_returns_404(client):
    r = client.get("/v1/runs/does-not-exist", headers=VALID_AUTH)
    assert r.status_code == 404


def test_get_page_missing_returns_404(client):
    r = client.get("/v1/pages/does-not-exist", headers=VALID_AUTH)
    assert r.status_code == 404


def test_get_site_missing_returns_404(client):
    r = client.get("/v1/sites/ghost", headers=VALID_AUTH)
    assert r.status_code == 404


def test_corpus_no_pages_returns_404(client, tmp_path):
    r = client.get("/v1/corpus/ghost/1.0.zip", headers=VALID_AUTH)
    assert r.status_code == 404


# ---------------------------------------------------------------------------
# 409 — cancel a finished run
# ---------------------------------------------------------------------------


def test_cancel_already_finished_run_returns_409(client, open_db):
    run = Run(
        id=new_id(),
        tech="actix",
        version="1.0",
        stages=[],
        status=RunStatus.SUCCEEDED,
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    open_db.runs.create(run)
    r = client.post(f"/v1/runs/{run.id}/cancel", headers=VALID_AUTH)
    assert r.status_code == 409
    assert r.json()["error"] == "already_finished"


# ---------------------------------------------------------------------------
# 422 — Pydantic validation
# ---------------------------------------------------------------------------


def test_create_run_empty_tech_returns_422(client):
    r = client.post(
        "/v1/runs",
        body=json.dumps({"tech": "", "version": "1.0"}),
        headers={**VALID_AUTH, "Content-Type": "application/json"},
    )
    assert r.status_code == 422


# ---------------------------------------------------------------------------
# 413 — body limit
# ---------------------------------------------------------------------------


def test_create_run_body_too_large_returns_413(tmp_path):
    # Tiny 1 KiB limit so the test is fast.
    s = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        config_dir=tmp_path / "configs" / "sites",
        error_samples_dir=tmp_path / "errors",
        api_token="test-secret",
        api_max_body_bytes=1024,
    )
    (s.config_dir).mkdir(parents=True, exist_ok=True)
    (s.config_dir / "actix.yaml").write_text(
        "tech: actix\nname: Actix\nbase_url: https://actix.rs/\n"
    )
    app = create_app(s)
    client = TestClient(app)
    big = b"x" * 2048
    r = client.post(
        "/v1/runs",
        body=big,
        headers={**VALID_AUTH, "Content-Type": "application/json"},
    )
    assert r.status_code == 413
    body = r.json()
    assert "payload_too_large" in body["type"]


# ---------------------------------------------------------------------------
# 429 — rate limit
# ---------------------------------------------------------------------------


def test_rate_limit_returns_429_after_threshold(tmp_path):
    s = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        config_dir=tmp_path / "configs" / "sites",
        error_samples_dir=tmp_path / "errors",
        api_token="test-secret",
        api_rate_limit_per_minute=3,
    )
    (s.config_dir).mkdir(parents=True, exist_ok=True)
    (s.config_dir / "actix.yaml").write_text(
        "tech: actix\nname: Actix\nbase_url: https://actix.rs/\n"
    )
    app = create_app(s)
    client = TestClient(app)
    # 3 requests OK; 4th is 429.
    for _ in range(3):
        r = client.get("/v1/sites", headers=VALID_AUTH)
        assert r.status_code != 429
    r = client.get("/v1/sites", headers=VALID_AUTH)
    assert r.status_code == 429
    body = r.json()
    assert "rate_limited" in body["type"]


# ---------------------------------------------------------------------------
# parametrized matrix (for grep-ability in CI logs)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "method,path,expected",
    [
        ("get", "/v1/runs/missing", 404),
        ("get", "/v1/pages/missing", 404),
        ("get", "/v1/sites/ghost", 404),
        ("get", "/v1/runs", 401),
        ("get", "/v1/diff", 400),
    ],
)
def test_error_matrix(client, method, path, expected):
    """The canonical error matrix: one row per error code we promise
    to emit, exercised through the public API."""
    if expected == 401:
        r = getattr(client, method)(path)
    else:
        r = getattr(client, method)(path, headers=VALID_AUTH)
    assert r.status_code == expected
