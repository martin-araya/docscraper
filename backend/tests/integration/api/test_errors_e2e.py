"""End-to-end tests for the errors endpoints (Phase 41)."""

from __future__ import annotations

import gzip
import os
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path

import httpx
import pytest

from tests.integration.api._server import real_server


@pytest.fixture
def server(tmp_path: Path) -> Iterator:
    with real_server(tmp_path=tmp_path) as srv:
        yield srv


# ---------------------------------------------------------------------------
# /v1/errors/client + GET roundtrip
# ---------------------------------------------------------------------------


def test_client_error_creates_row_visible_in_list(server, tmp_path: Path) -> None:
    # POST a client error
    resp = httpx.post(
        server.base_url + "/v1/errors/client",
        json={
            "kind": "ReactError",
            "message": "Cannot read property 'foo'",
            "severity": "warning",
            "url": "https://app.example.com/x",
        },
        headers={"Authorization": "Bearer integration-secret"},
    )
    assert resp.status_code == 201
    err_id = resp.json()["id"]

    # GET the detail
    detail = httpx.get(
        server.base_url + f"/v1/errors/{err_id}",
        headers={"Authorization": "Bearer integration-secret"},
    )
    assert detail.status_code == 200
    body = detail.json()
    assert body["error"]["category"] == "client"
    assert body["error"]["exception_type"] == "ReactError"

    # PATCH the status
    patch = httpx.request(
        "PATCH",
        server.base_url + f"/v1/errors/{err_id}",
        json={"status": "resolved", "note": "fixed in 1.0.1"},
        headers={"Authorization": "Bearer integration-secret"},
    )
    assert patch.status_code == 200
    assert patch.json()["status"] == "resolved"


def test_export_ndjson_streams_jsonl(server) -> None:
    httpx.post(
        server.base_url + "/v1/errors/client",
        json={"kind": "TypeError", "message": "e1"},
        headers={"Authorization": "Bearer integration-secret"},
    )
    httpx.post(
        server.base_url + "/v1/errors/client",
        json={"kind": "TypeError", "message": "e2"},
        headers={"Authorization": "Bearer integration-secret"},
    )
    resp = httpx.get(
        server.base_url + "/v1/errors/export.ndjson",
        headers={"Authorization": "Bearer integration-secret"},
    )
    assert resp.status_code == 200
    assert resp.headers["content-type"] == "application/x-ndjson"
    lines = [line for line in resp.text.split("\n") if line]
    assert len(lines) >= 2


def test_stats_reflects_posted_errors(server) -> None:
    httpx.post(
        server.base_url + "/v1/errors/client",
        json={"kind": "A", "message": "x", "severity": "warning"},
        headers={"Authorization": "Bearer integration-secret"},
    )
    httpx.post(
        server.base_url + "/v1/errors/client",
        json={"kind": "B", "message": "y", "severity": "error"},
        headers={"Authorization": "Bearer integration-secret"},
    )
    resp = httpx.get(
        server.base_url + "/v1/errors/stats",
        headers={"Authorization": "Bearer integration-secret"},
    )
    body = resp.json()
    assert body["by_category"]["client"] >= 2
    assert body["by_severity"]["error"] >= 1
    assert body["by_severity"]["warning"] >= 1


def test_promote_fixture_writes_under_tests(server, tmp_path: Path) -> None:
    # Inject a sample + error into the real server's DB.
    from docscraper.core.config import load_settings

    settings = load_settings(
        data_dir=server.settings.data_dir,
        db_path=server.settings.db_path,
        output_dir=server.settings.output_dir,
        config_dir=server.settings.config_dir,
        error_samples_dir=server.settings.error_samples_dir,
    )
    sample_dir = settings.error_samples_dir / "fpe2e"
    sample_dir.mkdir(parents=True, exist_ok=True)
    sample_path = sample_dir / "err.html.gz"
    sample_path.write_bytes(gzip.compress(b"<html>e2e</html>"))

    from docscraper.core.models import new_id
    from docscraper.store.connection import Store

    store = Store.open(settings.db_path)
    try:
        store.errors.upsert_by_fingerprint(
            fingerprint="fpe2e",
            category="network",
            stage="fetch",
            severity="error",
            exception_type="X",
            message="e2e",
            ts=datetime.now(UTC),
            sample_path=str(sample_path),
            new_id="err-e2e",
        )
    finally:
        store.close()

    # chdir to tmp_path so the helper writes under it
    old = os.getcwd()
    os.chdir(tmp_path)
    try:
        resp = httpx.post(
            server.base_url + "/v1/errors/err-e2e/promote-fixture",
            json={"tech": "actix", "name": "e2e"},
            headers={"Authorization": "Bearer integration-secret"},
        )
    finally:
        os.chdir(old)
    assert resp.status_code == 201
    body = resp.json()
    assert Path(body["fixture_path"]).exists()
    assert Path(body["test_path"]).exists()
    # Cleanup
    Path(body["fixture_path"]).unlink()
    Path(body["test_path"]).unlink()
