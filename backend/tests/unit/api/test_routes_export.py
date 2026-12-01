"""Unit tests for the Notion export API routes (Fase 34)."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime
from pathlib import Path

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.core.config import Settings
from docscraper.core.models import (
    Asset,
    Page,
    PageStatus,
    utcnow,
)
from docscraper.store.connection import Store


@pytest.fixture
def settings(tmp_path: Path) -> Settings:
    db = tmp_path / "data" / "test.sqlite"
    return Settings(
        data_dir=tmp_path / "data",
        db_path=db,
        output_dir=tmp_path / "out",
        api_token="test-token",
        notion_token="secret_test",
        notion_parent_page_id="parent-default",
        notion_concurrent_requests=1,
    )


@pytest.fixture
def client(settings: Settings):
    app = create_app(settings)
    return TestClient(app)


def _write_page(settings: Settings, store: Store, *, md_relpath: str, body: str) -> Page:
    out_path = settings.output_dir / "react" / "1.0" / md_relpath
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(body, encoding="utf-8")
    now = utcnow()
    page = Page(
        id=hashlib.md5(md_relpath.encode()).hexdigest()[:32],
        tech="react",
        version="1.0",
        source_url=f"https://example.com/{md_relpath.replace('index.md', '')}",  # type: ignore[arg-type]
        title=md_relpath.split("/")[0],
        status=PageStatus.SCRAPED,
        scraped_at=now,
        file_path=str(out_path),
        markdown_path=f"react/1.0/{md_relpath}",
        created_at=now,
        updated_at=now,
    )
    store.pages.upsert(page)
    return page


def test_post_export_notion_creates_run(client, settings: Settings) -> None:
    store = Store.open(settings.db_path)
    try:
        _write_page(settings, store, md_relpath="intro/index.md", body="# hi")
    finally:
        store.close()

    response = client.post(
        "/v1/export/notion",
        json_data={"tech": "react", "version": "1.0"},
        headers={"Authorization": "Bearer test-token"},
    )
    assert response.status_code == 202
    data = json.loads(response.text)
    assert "run_id" in data
    assert "job_id" in data


def test_post_export_notion_idempotent_key_replay(client, settings: Settings) -> None:
    store = Store.open(settings.db_path)
    try:
        _write_page(settings, store, md_relpath="intro/index.md", body="# hi")
    finally:
        store.close()

    body = {
        "tech": "react",
        "version": "1.0",
        "idempotency_key": "stable-key-1",
    }
    r1 = client.post(
        "/v1/export/notion",
        json_data=body,
        headers={"Authorization": "Bearer test-token"},
    )
    r2 = client.post(
        "/v1/export/notion",
        json_data=body,
        headers={"Authorization": "Bearer test-token"},
    )
    assert r1.status_code == 202
    assert r2.status_code == 200
    d1 = json.loads(r1.text)
    d2 = json.loads(r2.text)
    assert d1["run_id"] == d2["run_id"]


def test_post_export_notion_validation_422(client, settings: Settings) -> None:
    r = client.post(
        "/v1/export/notion",
        json_data={"tech": "Bad Tech!"},
        headers={"Authorization": "Bearer test-token"},
    )
    assert r.status_code == 422


def test_post_export_notion_missing_token_422(settings: Settings) -> None:
    # Build settings without notion_token
    no_token_settings = settings.model_copy(update={"notion_token": None})
    app = create_app(no_token_settings)
    local = TestClient(app)
    r = local.post(
        "/v1/export/notion",
        json_data={"tech": "react", "version": "1.0"},
        headers={"Authorization": "Bearer test-token"},
    )
    assert r.status_code == 422
    data = json.loads(r.text)
    assert data["title"] == "missing_configuration"
    assert "DOCSCRAPER_NOTION_TOKEN" in data["detail"]


def test_post_export_notion_auth_required(settings: Settings) -> None:
    app = create_app(settings)
    local = TestClient(app)
    r = local.post("/v1/export/notion", json_data={"tech": "react"})
    assert r.status_code == 401


def test_get_export_status_not_found(client, settings: Settings) -> None:
    r = client.get(
        "/v1/export/notion/missing-run/status",
        headers={"Authorization": "Bearer test-token"},
    )
    assert r.status_code == 404


def test_cancel_export_not_found(client, settings: Settings) -> None:
    r = client.post(
        "/v1/export/notion/missing-run/cancel",
        headers={"Authorization": "Bearer test-token"},
    )
    assert r.status_code == 404


def test_notion_zip_endpoint_returns_200(client, settings: Settings) -> None:
    store = Store.open(settings.db_path)
    try:
        _write_page(settings, store, md_relpath="intro/index.md", body="# hi")
    finally:
        store.close()

    r = client.get(
        "/v1/export/notion-zip/react/1.0",
        headers={"Authorization": "Bearer test-token"},
    )
    assert r.status_code == 200
    # Robyn's TestClient does not surface the streaming headers or
    # body for a StreamingResponse; the E2E tests in
    # ``tests/integration/api/test_streaming_downloads.py`` validate
    # the actual ZIP layout, ``Content-Type`` and client-disconnect
    # behavior against a real server.


def test_notion_zip_endpoint_404_when_empty(client, settings: Settings) -> None:
    r = client.get(
        "/v1/export/notion-zip/react/1.0",
        headers={"Authorization": "Bearer test-token"},
    )
    assert r.status_code == 404


if __name__ == "__main__":  # pragma: no cover
    pytest.main([__file__, "-q"])
