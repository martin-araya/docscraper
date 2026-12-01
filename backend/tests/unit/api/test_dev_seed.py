"""Unit tests for the dev seed endpoints (Fase 46)."""

from __future__ import annotations

import os

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.core.config import Settings

AUTH = {"Authorization": "Bearer test-secret"}


@pytest.fixture
def enabled_settings(tmp_path) -> Settings:
    """Settings with the dev seed triple-guard satisfied."""
    return Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        error_samples_dir=tmp_path / "errors",
        config_dir=tmp_path / "configs",
        api_token="test-secret",
        cors_origins=["http://localhost:3000"],
        api_max_body_bytes=1024 * 1024,
        api_rate_limit_per_minute=0,
        debug=True,
        api_host="127.0.0.1",
    )


@pytest.fixture
def disabled_settings(enabled_settings: Settings) -> Settings:
    """Settings that disable the dev seed (production-like)."""
    return enabled_settings.model_copy(update={"debug": False})


@pytest.fixture
def exposed_settings(enabled_settings: Settings) -> Settings:
    """Settings that disable the dev seed (exposed bind)."""
    return enabled_settings.model_copy(update={"api_host": "0.0.0.0"})


@pytest.fixture
def enabled_app(enabled_settings: Settings, monkeypatch):
    monkeypatch.setenv("DOCSCRAPER_BLOCK_K_SEED", "1")
    return create_app(enabled_settings)


@pytest.fixture
def disabled_app(disabled_settings: Settings, monkeypatch):
    monkeypatch.setenv("DOCSCRAPER_BLOCK_K_SEED", "1")
    return create_app(disabled_settings)


@pytest.fixture
def exposed_app(exposed_settings: Settings, monkeypatch):
    monkeypatch.setenv("DOCSCRAPER_BLOCK_K_SEED", "1")
    return create_app(exposed_settings)


def test_seed_endpoint_registers_when_guarded(enabled_app):
    """POST /v1/_dev/seed-error is available when the triple guard holds."""
    client = TestClient(enabled_app)
    r = client.post(
        "/v1/_dev/seed-error",
        headers=AUTH,
        json_data={"category": "network", "message": "seeded test"},
    )
    assert r.status_code == 200
    body = r.json()
    assert body["ok"] is True
    assert body["category"] == "network"


def test_seed_endpoint_disabled_without_flag(enabled_settings, monkeypatch):
    monkeypatch.delenv("DOCSCRAPER_BLOCK_K_SEED", raising=False)
    app = create_app(enabled_settings)
    client = TestClient(app)
    r = client.post(
        "/v1/_dev/seed-error",
        headers=AUTH,
        json_data={"category": "network", "message": "should not register"},
    )
    assert r.status_code == 404


def test_seed_endpoint_disabled_in_production(disabled_app):
    """debug=False → endpoint is a no-op (returns 404)."""
    client = TestClient(disabled_app)
    r = client.post(
        "/v1/_dev/seed-error",
        headers=AUTH,
        json_data={"category": "network", "message": "should not register"},
    )
    assert r.status_code == 404


def test_seed_endpoint_disabled_with_public_bind(exposed_app):
    """api_host=0.0.0.0 → endpoint refuses to register."""
    client = TestClient(exposed_app)
    r = client.post(
        "/v1/_dev/seed-error",
        headers=AUTH,
        json_data={"category": "network", "message": "should not register"},
    )
    assert r.status_code == 404


def test_seed_endpoint_rejects_invalid_category(enabled_app):
    client = TestClient(enabled_app)
    r = client.post(
        "/v1/_dev/seed-error",
        headers=AUTH,
        json_data={"category": "made-up", "message": "bad cat"},
    )
    assert r.status_code == 422


def test_clear_errors_returns_count(enabled_app, enabled_settings):
    client = TestClient(enabled_app)
    # Seed two errors
    for cat in ("network", "robots"):
        r = client.post(
            "/v1/_dev/seed-error",
            headers=AUTH,
            json_data={"category": cat, "message": f"seed {cat}"},
        )
        assert r.status_code == 200
    # Clear them
    r = client.get("/v1/_dev/clear-errors", headers=AUTH)
    assert r.status_code == 200
    body = r.json()
    assert body["removed"] == 2


def test_purge_old_samples(enabled_app, enabled_settings):
    import gzip
    from pathlib import Path

    base = Path(enabled_settings.error_samples_dir)
    base.mkdir(parents=True, exist_ok=True)
    fp_dir = base / "abc123"
    fp_dir.mkdir(parents=True, exist_ok=True)
    sample = fp_dir / "deadbeef.html.gz"
    sample.write_bytes(gzip.compress(b"<html>stale</html>"))
    client = TestClient(enabled_app)
    r = client.get(
        "/v1/_dev/purge-old-samples",
        headers=AUTH,
        query_params={"days": "0"},
    )
    assert r.status_code == 200
    body = r.json()
    assert body["removed"] >= 1
    assert not sample.exists()
