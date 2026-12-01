"""Tests for the app skeleton (Phase 20).

Note: Robyn 0.88's ``TestClient`` skips the ``after_request`` middleware
for handlers that return ``dict`` (the dict-to-``Response``
conversion short-circuits the middleware pipeline). Tests for the
request-id header live in the integration suite (Bloque K Fase 26) —
here we cover the routes themselves.
"""

from __future__ import annotations

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.core.config import Settings


def test_health_returns_ok(client: TestClient) -> None:
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["ok"] is True
    assert resp.json()["service"] == "docscraper"


def test_ready_returns_store_counts(client: TestClient) -> None:
    resp = client.get("/ready")
    assert resp.status_code == 200
    body = resp.json()
    assert body["ok"] is True
    assert "pages" in body
    assert "running_jobs" in body
    assert "queued_jobs" in body


def test_create_app_returns_fresh_robin(api_settings: Settings) -> None:
    a = create_app(api_settings)
    b = create_app(api_settings)
    assert a is not b  # Phase 20: no module-level state


def test_health_exempt_from_auth(api_settings: Settings) -> None:
    """Even with an api_token set, /health is public."""
    assert api_settings.api_token is not None
    client = TestClient(create_app(api_settings))
    resp = client.get("/health")  # no Authorization header
    assert resp.status_code == 200


def test_ready_exempt_from_auth(client: TestClient) -> None:
    resp = client.get("/ready")
    assert resp.status_code == 200


def test_service_load_returns_aggregated_metrics(client: TestClient) -> None:
    resp = client.get("/v1/service/load")
    assert resp.status_code == 200
    body = resp.json()
    assert body["ok"] is True
    assert body["service"] == "docscraper"
    assert "runs" in body
    assert "jobs" in body
    assert "pages" in body
    assert "queued" in body["jobs"]
    assert "running" in body["jobs"]
    assert "total" in body["pages"]
