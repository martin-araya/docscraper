"""Tests for the Obsidian/AppFlowy ZIP download endpoints."""

from __future__ import annotations

from pathlib import Path

from docscraper.api import create_app
from docscraper.core.config import Settings
from docscraper.core.models import Page, PageStatus, new_id, utcnow
from docscraper.store.connection import Store


def _seed(settings: Settings, *, rel: str = "guia/routing/index.md") -> None:
    markdown_path = f"demo/adhoc/{rel}"
    path = settings.output_dir / markdown_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("# Routing\n", encoding="utf-8")
    store = Store.open(settings.db_path)
    try:
        store.pages.upsert(
            Page(
                id=new_id(),
                tech="demo",
                version="adhoc",
                source_url="https://docs.example.com/guia/routing/",
                title="Routing",
                status=PageStatus.SCRAPED,
                markdown_path=markdown_path,
                created_at=utcnow(),
                updated_at=utcnow(),
            )
        )
    finally:
        store.close()


def test_export_target_routes_registered(api_settings: Settings) -> None:
    app = create_app(api_settings)
    paths = [getattr(route, "route", "") for route in app.router.get_routes()]
    assert any("/v1/export/obsidian-zip/:tech/:version" in p for p in paths)
    assert any("/v1/export/appflowy-zip/:tech/:version" in p for p in paths)


def test_export_target_zip_404_when_empty(api_settings: Settings) -> None:
    from robyn.testing import TestClient

    client = TestClient(create_app(api_settings))
    headers = {"Authorization": "Bearer test-secret"}
    for target in ("obsidian", "appflowy"):
        response = client.get(f"/v1/export/{target}-zip/ghost/0.0.1", headers=headers)
        assert response.status_code == 404


def test_export_target_zip_200(api_settings: Settings, tmp_path: Path) -> None:
    from robyn.testing import TestClient

    _seed(api_settings)
    client = TestClient(create_app(api_settings))
    headers = {"Authorization": "Bearer test-secret"}
    for target in ("obsidian", "appflowy"):
        response = client.get(f"/v1/export/{target}-zip/demo/adhoc", headers=headers)
        assert response.status_code == 200
