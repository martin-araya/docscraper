"""Tests for the pages endpoints (Phase 24)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.core.config import Settings
from docscraper.core.models import Page, PageStatus, new_id, utcnow
from docscraper.store.connection import Store

AUTH = {"Authorization": "Bearer test-secret"}


def _seed_page(
    store: Store,
    *,
    tech: str = "actix",
    version: str = "1.0",
    title: str = "untitled",
    source_url: str = "https://example.com/page",
    status: PageStatus = PageStatus.SCRAPED,
    markdown_path: str | None = None,
) -> Page:
    page = Page(
        id=new_id(),
        tech=tech,
        version=version,
        source_url=source_url,
        title=title,
        status=status,
        markdown_path=markdown_path,
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    store.pages.upsert(page)
    return page


def _client(api_settings: Settings) -> TestClient:
    return TestClient(create_app(api_settings))


# ---------------------------------------------------------------------------
# /v1/pages
# ---------------------------------------------------------------------------


def test_list_pages_filters_by_tech_version_status(
    api_settings: Settings,
) -> None:
    store = Store.open(api_settings.db_path)
    try:
        _seed_page(store, tech="actix", title="a1", source_url="https://e/1")
        _seed_page(store, tech="actix", title="a2", source_url="https://e/2")
        _seed_page(store, tech="react", title="r1", source_url="https://e/3")
    finally:
        store.close()

    tc = _client(api_settings)
    r = tc.get("/v1/pages", query_params={"tech": "actix"}, headers=AUTH)
    assert r.status_code == 200
    body = r.json()
    assert len(body["items"]) == 2
    assert {p["tech"] for p in body["items"]} == {"actix"}
    assert body["next_cursor"] is None


def test_list_pages_pagination_is_stable(api_settings: Settings) -> None:
    store = Store.open(api_settings.db_path)
    try:
        for i in range(5):
            _seed_page(
                store,
                tech="actix",
                title=f"p{i}",
                source_url=f"https://e/{i}",
            )
    finally:
        store.close()

    tc = _client(api_settings)
    page1 = tc.get("/v1/pages", query_params={"tech": "actix", "limit": "2"}, headers=AUTH).json()
    cursor1 = page1["next_cursor"]
    assert cursor1 is not None
    page2 = tc.get(
        "/v1/pages",
        query_params={"tech": "actix", "limit": "2", "after": cursor1},
        headers=AUTH,
    ).json()
    page3 = tc.get(
        "/v1/pages",
        query_params={"tech": "actix", "limit": "2", "after": page2["next_cursor"]},
        headers=AUTH,
    ).json()
    seen = [p["id"] for p in page1["items"] + page2["items"] + page3["items"]]
    assert len(seen) == 5
    assert len(set(seen)) == 5  # no duplicates, no overlaps


def test_list_pages_q_uses_like_fallback(api_settings: Settings) -> None:
    store = Store.open(api_settings.db_path)
    try:
        _seed_page(store, tech="actix", title="Hello World", source_url="https://e/1")
        _seed_page(store, tech="actix", title="Other", source_url="https://e/2")
    finally:
        store.close()

    tc = _client(api_settings)
    r = tc.get("/v1/pages", query_params={"q": "Hello"}, headers=AUTH)
    assert r.status_code == 200
    assert len(r.json()["items"]) == 1
    assert r.json()["items"][0]["title"] == "Hello World"


def test_list_pages_invalid_status_returns_400(api_settings: Settings) -> None:
    tc = _client(api_settings)
    r = tc.get("/v1/pages", query_params={"status": "nope"}, headers=AUTH)
    assert r.status_code == 400


def test_list_pages_requires_auth(api_settings: Settings) -> None:
    tc = _client(api_settings)
    r = tc.get("/v1/pages")
    assert r.status_code == 401


# ---------------------------------------------------------------------------
# /v1/pages/{id}
# ---------------------------------------------------------------------------


def test_get_page_returns_markdown_and_frontmatter(
    api_settings: Settings,
) -> None:
    md_path = api_settings.output_dir / "actix" / "1.0" / "index.md"
    md_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.write_text(
        "---\ntitle: Hello\ntech: actix\n---\n# Body\n\nSome content.\n",
        encoding="utf-8",
    )
    store = Store.open(api_settings.db_path)
    try:
        page = _seed_page(
            store,
            tech="actix",
            version="1.0",
            title="Hello",
            source_url="https://e/index",
            markdown_path="actix/1.0/index.md",
        )
    finally:
        store.close()

    tc = _client(api_settings)
    r = tc.get(f"/v1/pages/{page.id}", headers=AUTH)
    assert r.status_code == 200
    body = r.json()
    assert body["page"]["id"] == page.id
    assert body["frontmatter"]["title"] == "Hello"
    assert body["frontmatter"]["tech"] == "actix"
    assert body["markdown"].startswith("# Body")


def test_get_page_without_markdown_returns_empty_strings(
    api_settings: Settings,
) -> None:
    store = Store.open(api_settings.db_path)
    try:
        page = _seed_page(
            store,
            tech="actix",
            title="x",
            source_url="https://e/x",
            markdown_path=None,
        )
    finally:
        store.close()

    tc = _client(api_settings)
    r = tc.get(f"/v1/pages/{page.id}", headers=AUTH)
    assert r.status_code == 200
    body = r.json()
    assert body["markdown"] == ""
    assert body["frontmatter"] == {}


def test_get_page_404_when_missing(api_settings: Settings) -> None:
    tc = _client(api_settings)
    r = tc.get("/v1/pages/does-not-exist", headers=AUTH)
    assert r.status_code == 404
    assert r.json()["error"] == "not_found"


def test_get_page_handles_missing_file_on_disk(
    api_settings: Settings,
) -> None:
    """A page with a markdown_path pointing to a non-existent file
    still returns 200 with empty markdown (no 5xx)."""
    store = Store.open(api_settings.db_path)
    try:
        page = _seed_page(
            store,
            tech="actix",
            title="x",
            source_url="https://e/x",
            markdown_path="actix/1.0/missing.md",
        )
    finally:
        store.close()

    tc = _client(api_settings)
    r = tc.get(f"/v1/pages/{page.id}", headers=AUTH)
    assert r.status_code == 200
    assert r.json()["markdown"] == ""


def test_get_page_handles_absolute_markdown_path(
    api_settings: Settings,
    tmp_path: Path,
) -> None:
    """A page with an absolute markdown_path returns markdown and frontmatter correctly."""
    abs_md = tmp_path / "custom_location" / "page.md"
    abs_md.parent.mkdir(parents=True, exist_ok=True)
    abs_md.write_text(
        "---\ntitle: Absolute Page\nversion: 2.0\n---\n# Absolute Content\n\nWorks properly.\n",
        encoding="utf-8",
    )
    store = Store.open(api_settings.db_path)
    try:
        page = _seed_page(
            store,
            tech="actix",
            version="2.0",
            title="Absolute Page",
            source_url="https://example.com/abs",
            markdown_path=str(abs_md),
        )
    finally:
        store.close()

    tc = _client(api_settings)
    r = tc.get(f"/v1/pages/{page.id}", headers=AUTH)
    assert r.status_code == 200
    body = r.json()
    assert body["page"]["id"] == page.id
    assert body["frontmatter"]["title"] == "Absolute Page"
    assert "Works properly." in body["markdown"]
