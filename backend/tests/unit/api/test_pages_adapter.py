"""Test the ``pages.adapter`` column and the worker write (Fase 43)."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.core.models import new_id, utcnow
from docscraper.store import Store


def _seed_page(store: Store, **kwargs):
    from docscraper.core.models import Page, PageStatus

    defaults = dict(
        id=new_id(),
        tech=kwargs.get("tech", "actix"),
        version=kwargs.get("version", "1.0"),
        source_url=kwargs.get("source_url", "https://e/1"),
        title=kwargs.get("title", "p"),
        status=kwargs.get("status", PageStatus.SCRAPED),
        markdown_path=kwargs.get("markdown_path", "out/a.md"),
        adapter=kwargs.get("adapter"),
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    defaults.update(kwargs)
    p = Page(**defaults)
    store.pages.upsert(p)
    return p


def test_pages_table_has_adapter_column(api_settings) -> None:
    """The migration adds the column; introspecting the schema confirms it."""
    # Opening the store triggers ``ensure_migrations`` which applies
    # 009_add_pages_adapter.sql.
    store = Store.open(api_settings.db_path)
    try:
        cols = [r["name"] for r in store.fetchall("PRAGMA table_info(pages)")]
    finally:
        store.close()
    assert "adapter" in cols


def test_selectors_groups_by_adapter(api_settings) -> None:
    store = Store.open(api_settings.db_path)
    try:
        _seed_page(store, source_url="https://e/a", adapter="YAMLAdapter")
        _seed_page(store, source_url="https://e/b", adapter="YAMLAdapter")
        _seed_page(store, source_url="https://e/c", adapter="_generic_")
        _seed_page(store, source_url="https://e/d", adapter=None)
        _seed_page(store, source_url="https://e/e", markdown_path=None)
    finally:
        store.close()
    app = create_app(api_settings)
    client = TestClient(app)
    r = client.get(
        "/v1/audit/selectors/actix",
        headers={"Authorization": "Bearer test-secret"},
    )
    assert r.status_code == 200
    body = r.json()
    by_adapter = {row["adapter"]: row["converted"] for row in body["by_adapter"]}
    assert by_adapter == {
        "YAMLAdapter": 2,
        "_generic_": 1,
        "_unknown_": 1,
    }
    assert body["converted_total"] == 4
    assert body["unknown_adapter_total"] == 1
    assert body["generic_extractor_estimate"] == 1
