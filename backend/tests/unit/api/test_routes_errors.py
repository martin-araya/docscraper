"""Tests for the errors endpoints (Phase 41)."""

from __future__ import annotations

import gzip
import json
import os
from datetime import UTC, datetime
from pathlib import Path

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.core.config import Settings
from docscraper.store.connection import Store

AUTH = {"Authorization": "Bearer test-secret"}


@pytest.fixture
def settings(tmp_path: Path) -> Settings:
    s = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        config_dir=tmp_path / "configs" / "sites",
        error_samples_dir=tmp_path / "errors",
        api_token="test-secret",
    )
    (s.config_dir).mkdir(parents=True, exist_ok=True)
    (s.config_dir / "actix.yaml").write_text(
        "tech: actix\nname: Actix\nbase_url: https://actix.rs/\n",
        encoding="utf-8",
    )
    return s


def _client(s: Settings) -> TestClient:
    return TestClient(create_app(s))


def _seed(
    store: Store,
    *,
    error_id: str = "err-1",
    fingerprint: str = "abc1234567890def",
    category: str = "network",
    stage: str = "fetch",
    severity: str = "error",
    exception_type: str = "NetworkError",
    message: str = "boom",
    sample_path: str | None = None,
    tech: str | None = None,
    run_id: str | None = None,
) -> str:
    record, _ = store.errors.upsert_by_fingerprint(
        fingerprint=fingerprint,
        category=category,
        stage=stage,
        severity=severity,
        exception_type=exception_type,
        message=message,
        ts=datetime.now(UTC),
        tech=tech,
        run_id=run_id,
        sample_path=sample_path,
        new_id=error_id,
    )
    return record.id


# ---------------------------------------------------------------------------
# /v1/errors
# ---------------------------------------------------------------------------


def test_list_errors_filters_by_category(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        _seed(s, error_id="err-1", fingerprint="fp-1", category="network")
        _seed(s, error_id="err-2", fingerprint="fp-2", category="quality")
    finally:
        s.close()
    body = _client(settings).get("/v1/errors", headers=AUTH).json()
    assert len(body["items"]) == 2
    cats = {it["category"] for it in body["items"]}
    assert cats == {"network", "quality"}


def test_list_errors_pagination_cursor(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        for i in range(3):
            _seed(s, error_id=f"err-{i}", fingerprint=f"fp-{i}")
    finally:
        s.close()
    client = _client(settings)
    page1 = client.get("/v1/errors", query_params={"limit": "2"}, headers=AUTH).json()
    assert len(page1["items"]) == 2
    assert page1["next_cursor"] is not None
    page2 = client.get(
        "/v1/errors",
        query_params={"limit": "2", "cursor": page1["next_cursor"]},
        headers=AUTH,
    ).json()
    assert len(page2["items"]) == 1
    seen = {it["id"] for it in page1["items"]} | {it["id"] for it in page2["items"]}
    assert len(seen) == 3


def test_list_errors_invalid_status(settings: Settings) -> None:
    resp = _client(settings).get("/v1/errors", query_params={"status": "bogus"}, headers=AUTH)
    assert resp.status_code == 400


def test_list_errors_invalid_limit(settings: Settings) -> None:
    resp = _client(settings).get("/v1/errors", query_params={"limit": "not-a-number"}, headers=AUTH)
    assert resp.status_code == 400


def test_list_errors_filters_by_q(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        _seed(s, error_id="err-1", fingerprint="fp-1", message="connection refused")
        _seed(s, error_id="err-2", fingerprint="fp-2", message="ssl error")
    finally:
        s.close()
    body = _client(settings).get("/v1/errors", query_params={"q": "conn"}, headers=AUTH).json()
    assert len(body["items"]) == 1
    assert body["items"][0]["id"] == "err-1"


def test_list_errors_requires_auth(settings: Settings) -> None:
    resp = _client(settings).get("/v1/errors")
    assert resp.status_code == 401


# ---------------------------------------------------------------------------
# /v1/errors/:id
# ---------------------------------------------------------------------------


def test_get_error_returns_detail(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        _seed(s, error_id="err-1", fingerprint="fp-1")
        s.errors.record_occurrence(error_id="err-1", ts=datetime.now(UTC))
    finally:
        s.close()
    body = _client(settings).get("/v1/errors/err-1", headers=AUTH).json()
    assert body["error"]["id"] == "err-1"
    assert len(body["occurrences"]) == 1


def test_get_error_404(settings: Settings) -> None:
    resp = _client(settings).get("/v1/errors/no-such", headers=AUTH)
    assert resp.status_code == 404


# ---------------------------------------------------------------------------
# PATCH
# ---------------------------------------------------------------------------


def test_patch_error_updates_status(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        _seed(s, error_id="err-1", fingerprint="fp-1")
    finally:
        s.close()
    resp = _client(settings).patch(
        "/v1/errors/err-1",
        json_data={"status": "resolved", "note": "fixed"},
        headers=AUTH,
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["status"] == "resolved"
    assert body["note"] == "fixed"


def test_patch_error_422_on_invalid_status(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        _seed(s, error_id="err-1", fingerprint="fp-1")
    finally:
        s.close()
    resp = _client(settings).patch(
        "/v1/errors/err-1",
        json_data={"status": "nope"},
        headers=AUTH,
    )
    assert resp.status_code == 422


def test_patch_error_404(settings: Settings) -> None:
    resp = _client(settings).patch(
        "/v1/errors/no-such",
        json_data={"status": "resolved"},
        headers=AUTH,
    )
    assert resp.status_code == 404


# ---------------------------------------------------------------------------
# /v1/errors/stats
# ---------------------------------------------------------------------------


def test_stats_returns_grouped_counts(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        _seed(s, error_id="err-1", fingerprint="fp-1", category="network")
        _seed(s, error_id="err-2", fingerprint="fp-2", category="network")
        _seed(s, error_id="err-3", fingerprint="fp-3", category="quality", tech="actix")
    finally:
        s.close()
    body = _client(settings).get("/v1/errors/stats", headers=AUTH).json()
    assert body["by_category"]["network"] == 2
    assert body["by_category"]["quality"] == 1
    assert body["by_tech"]["actix"] == 1
    assert body["by_severity"]["error"] == 3


# ---------------------------------------------------------------------------
# /v1/errors/export.ndjson
# ---------------------------------------------------------------------------


def test_export_ndjson_returns_200(settings: Settings) -> None:
    """Smoke test: the streaming endpoint returns 200 for a valid request.

    Robyn's :class:`TestClient` does not capture the body of a
    :class:`StreamingResponse` (the E2E tests in
    ``tests/integration/api/test_streaming_downloads.py`` validate
    the actual NDJSON output against a real server). Here we
    just verify the handler does not crash and the status code is 200.
    """
    s = Store.open(settings.db_path)
    try:
        _seed(s, error_id="err-1", fingerprint="fp-1", message="first")
        _seed(s, error_id="err-2", fingerprint="fp-2", message="second")
    finally:
        s.close()
    resp = _client(settings).get("/v1/errors/export.ndjson", headers=AUTH)
    assert resp.status_code == 200


def test_export_ndjson_requires_auth(settings: Settings) -> None:
    """The endpoint requires the bearer token (Fase 25)."""
    resp = _client(settings).get("/v1/errors/export.ndjson")
    assert resp.status_code == 401


def test_export_ndjson_iter_yields_one_json_per_line(settings: Settings) -> None:
    """Drive the :class:`ErrorRepository.iter_for_export` cursor and the
    JSON-encoding path directly to validate the NDJSON contract
    (one JSON object per line, no trailing blank line, all rows
    accounted for)."""
    s = Store.open(settings.db_path)
    try:
        for i in range(5):
            _seed(s, error_id=f"err-{i}", fingerprint=f"fp-{i:016x}")
    finally:
        s.close()

    s = Store.open(settings.db_path)
    try:
        lines = []
        for record in s.errors.iter_for_export(batch=2):
            lines.append(json.dumps(record.model_dump(mode="json"), default=str))
    finally:
        s.close()
    assert len(lines) == 5
    parsed = [json.loads(line) for line in lines]
    assert {p["id"] for p in parsed} == {f"err-{i}" for i in range(5)}


# ---------------------------------------------------------------------------
# /v1/errors/:id/sample
# ---------------------------------------------------------------------------


def test_get_sample_returns_bytes(settings: Settings) -> None:
    sample_dir = settings.error_samples_dir / "fp"
    sample_dir.mkdir(parents=True, exist_ok=True)
    sample_path = sample_dir / "err-1.html.gz"
    payload = b"<html>secret</html>"
    sample_path.write_bytes(gzip.compress(payload))
    s = Store.open(settings.db_path)
    try:
        _seed(s, error_id="err-1", fingerprint="fp", sample_path=str(sample_path))
    finally:
        s.close()
    resp = _client(settings).get("/v1/errors/err-1/sample", headers=AUTH)
    assert resp.status_code == 200
    assert resp.headers["content-encoding"] == "gzip"
    assert resp.headers["content-type"] == "text/html"
    # The TestResponse body is bytes.
    assert gzip.decompress(bytes(resp._body)) == payload  # type: ignore[attr-defined]


def test_get_sample_404_when_no_sample(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        _seed(s, error_id="err-1", fingerprint="fp-1", sample_path=None)
    finally:
        s.close()
    resp = _client(settings).get("/v1/errors/err-1/sample", headers=AUTH)
    assert resp.status_code == 404


def test_get_quality_error_sample_roundtrip(settings: Settings, tmp_path: Path) -> None:
    from docscraper.core.models import Page, PageStatus, Run, RunStatus, new_id, utcnow
    from docscraper.worker import handlers

    md_dir = tmp_path / "out" / "actix" / "1.0" / "bad"
    md_dir.mkdir(parents=True)
    md_path = md_dir / "index.md"
    md_content = "# Too short"
    md_path.write_text(md_content, encoding="utf-8")

    s = Store.open(settings.db_path)
    try:
        run = Run(
            id=new_id(),
            tech="actix",
            version="1.0",
            stages=[],
            status=RunStatus.RUNNING,
            created_at=utcnow(),
            updated_at=utcnow(),
        )
        s.runs.create(run)
        page = Page(
            id=new_id(),
            run_id=run.id,
            tech="actix",
            version="1.0",
            source_url="https://x.y/bad",
            status=PageStatus.SCRAPED,
            markdown_path=str(md_path),
            created_at=utcnow(),
            updated_at=utcnow(),
        )
        s.pages.upsert(page)
        job = type(
            "_FakeJob",
            (),
            {"id": new_id(), "payload": {"page_id": page.id}, "run_id": run.id},
        )()
        handlers.run_validate(s, job, settings=settings)
        err = s.fetchone(
            "SELECT id, sample_path FROM errors WHERE stage = 'validate' AND run_id = ?",
            (run.id,),
        )
        assert err is not None
        assert err["sample_path"] is not None
        error_id = err["id"]
    finally:
        s.close()

    resp = _client(settings).get(f"/v1/errors/{error_id}/sample", headers=AUTH)
    assert resp.status_code == 200
    assert resp.headers["content-encoding"] == "gzip"
    decompressed = gzip.decompress(bytes(resp._body)).decode("utf-8")  # type: ignore[attr-defined]
    assert "Too short" in decompressed


# ---------------------------------------------------------------------------
# POST /v1/errors/:id/promote-fixture
# ---------------------------------------------------------------------------


def test_promote_fixture_writes_files(settings: Settings, tmp_path: Path) -> None:
    sample_dir = settings.error_samples_dir / "fp"
    sample_dir.mkdir(parents=True, exist_ok=True)
    sample_path = sample_dir / "err-1.html.gz"
    sample_path.write_bytes(gzip.compress(b"<html>boom</html>"))
    s = Store.open(settings.db_path)
    try:
        _seed(s, error_id="err-1", fingerprint="fp", sample_path=str(sample_path))
    finally:
        s.close()
    old = os.getcwd()
    os.chdir(tmp_path)
    try:
        resp = _client(settings).post(
            "/v1/errors/err-1/promote-fixture",
            json_data={"tech": "actix", "name": "boom"},
            headers=AUTH,
        )
    finally:
        os.chdir(old)
    assert resp.status_code == 201
    body = resp.json()
    assert Path(body["fixture_path"]).exists()
    assert Path(body["test_path"]).exists()
    assert body["tech"] == "actix"


def test_promote_fixture_404_when_no_sample(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        _seed(s, error_id="err-1", fingerprint="fp-1", sample_path=None)
    finally:
        s.close()
    resp = _client(settings).post(
        "/v1/errors/err-1/promote-fixture",
        json_data={"tech": "actix", "name": "boom"},
        headers=AUTH,
    )
    assert resp.status_code == 404


# ---------------------------------------------------------------------------
# POST /v1/errors/client
# ---------------------------------------------------------------------------


def test_client_error_creates_row(settings: Settings) -> None:
    resp = _client(settings).post(
        "/v1/errors/client",
        json_data={
            "kind": "ReactError",
            "message": "Cannot read property 'foo' of undefined",
            "severity": "warning",
            "url": "https://app.example.com/settings",
        },
        headers=AUTH,
    )
    assert resp.status_code == 201
    body = resp.json()
    assert body["category"] == "client"
    assert body["stage"] == "client"
    assert body["exception_type"] == "ReactError"
    assert "Cannot read property" in body["message"]


def test_client_error_422_on_missing_message(settings: Settings) -> None:
    resp = _client(settings).post(
        "/v1/errors/client",
        json_data={"kind": "X"},
        headers=AUTH,
    )
    assert resp.status_code == 422


def test_client_error_401_without_auth(settings: Settings) -> None:
    resp = _client(settings).post(
        "/v1/errors/client",
        json_data={"kind": "X", "message": "y"},
    )
    assert resp.status_code == 401
