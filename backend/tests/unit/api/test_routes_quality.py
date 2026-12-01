"""Tests for the quality endpoint (Phase 24)."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.core.config import Settings
from docscraper.store.connection import Store

AUTH = {"Authorization": "Bearer test-secret"}


def _insert_quality(
    store: Store,
    *,
    run_id: str,
    page_id: str,
    status: str,
    reason: str = "ok",
) -> str:
    import uuid

    from docscraper.store.row_mapping import dumps_json

    qid = uuid.uuid4().hex
    now = datetime.now(UTC).isoformat()
    store.execute(
        "INSERT INTO quality_results (id, page_id, run_id, status, reason, "
        "sample_path, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (qid, page_id, run_id, status, reason, None, now),
    )
    return qid


def _client(api_settings: Settings) -> TestClient:
    return TestClient(create_app(api_settings))


# ---------------------------------------------------------------------------
# /v1/quality/{run_id}
# ---------------------------------------------------------------------------


def test_quality_returns_summary_and_results(api_settings: Settings) -> None:
    run_id = "run-1"
    store = Store.open(api_settings.db_path)
    try:
        _insert_quality(store, run_id=run_id, page_id="p1", status="ok")
        _insert_quality(store, run_id=run_id, page_id="p2", status="ok")
        _insert_quality(store, run_id=run_id, page_id="p3", status="suspicious", reason="short")
        _insert_quality(
            store,
            run_id=run_id,
            page_id="p4",
            status="failed",
            reason="invalid",
        )
    finally:
        store.close()

    tc = _client(api_settings)
    r = tc.get(f"/v1/quality/{run_id}", headers=AUTH)
    assert r.status_code == 200
    body = r.json()
    assert body["run_id"] == run_id
    assert body["total"] == 4
    assert body["ok"] == 2
    assert body["suspicious"] == 1
    assert body["failed"] == 1
    assert len(body["results"]) == 4


def test_quality_filters_by_status(api_settings: Settings) -> None:
    run_id = "run-filter"
    store = Store.open(api_settings.db_path)
    try:
        _insert_quality(store, run_id=run_id, page_id="p1", status="ok")
        _insert_quality(store, run_id=run_id, page_id="p2", status="suspicious", reason="x")
        _insert_quality(store, run_id=run_id, page_id="p3", status="suspicious", reason="y")
    finally:
        store.close()

    tc = _client(api_settings)
    r = tc.get(
        f"/v1/quality/{run_id}",
        query_params={"status": "suspicious"},
        headers=AUTH,
    )
    assert r.status_code == 200
    body = r.json()
    # Summary counters are always the full run totals; only ``results``
    # is filtered.
    assert body["ok"] == 1
    assert body["suspicious"] == 2
    assert len(body["results"]) == 2
    assert all(item["status"] == "suspicious" for item in body["results"])


def test_quality_empty_run_returns_zero_counters_not_404(
    api_settings: Settings,
) -> None:
    tc = _client(api_settings)
    r = tc.get("/v1/quality/no-such-run", headers=AUTH)
    assert r.status_code == 200
    body = r.json()
    assert body["run_id"] == "no-such-run"
    assert body["total"] == 0
    assert body["ok"] == 0
    assert body["suspicious"] == 0
    assert body["failed"] == 0
    assert body["results"] == []


def test_quality_invalid_status_returns_400(api_settings: Settings) -> None:
    tc = _client(api_settings)
    r = tc.get("/v1/quality/x", query_params={"status": "nope"}, headers=AUTH)
    assert r.status_code == 400


def test_quality_pagination(api_settings: Settings) -> None:
    run_id = "run-page"
    store = Store.open(api_settings.db_path)
    try:
        for i in range(5):
            _insert_quality(store, run_id=run_id, page_id=f"p{i}", status="ok")
    finally:
        store.close()

    tc = _client(api_settings)
    r = tc.get(
        f"/v1/quality/{run_id}",
        query_params={"limit": "2"},
        headers=AUTH,
    )
    assert r.status_code == 200
    body = r.json()
    assert len(body["results"]) == 2
    assert body["next_cursor"] is not None
    assert body["total"] == 5


def test_quality_requires_auth(api_settings: Settings) -> None:
    tc = _client(api_settings)
    r = tc.get("/v1/quality/x")
    assert r.status_code == 401
