"""Tests for the diff endpoint (Phase 24)."""

from __future__ import annotations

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

AUTH = {"Authorization": "Bearer test-secret"}


def _seed_run(store: Store, *, status: RunStatus = RunStatus.SUCCEEDED) -> Run:
    run = Run(
        id=new_id(),
        tech="actix",
        version="1.0",
        stages=[],
        status=status,
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    store.runs.create(run)
    return run


def _seed_page(
    store: Store,
    *,
    run_id: str,
    source_url: str,
    content_hash: str | None = None,
    status: PageStatus = PageStatus.SCRAPED,
) -> Page:
    page = Page(
        id=new_id(),
        tech="actix",
        version="1.0",
        source_url=source_url,
        title=source_url.split("/")[-1],
        status=status,
        content_hash=content_hash,
        run_id=run_id,
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    store.pages.upsert(page)
    return page


def _client(api_settings: Settings) -> TestClient:
    return TestClient(create_app(api_settings))


# ---------------------------------------------------------------------------
# /v1/diff
# ---------------------------------------------------------------------------


def test_diff_returns_added_removed_modified(api_settings: Settings) -> None:
    store = Store.open(api_settings.db_path)
    try:
        run_a = _seed_run(store)
        run_b = _seed_run(store)
        # Common unchanged page.
        _seed_page(
            store,
            run_id=run_a.id,
            source_url="https://e/common",
            content_hash="h1",
        )
        _seed_page(
            store,
            run_id=run_b.id,
            source_url="https://e/common",
            content_hash="h1",
        )
        # Modified: same URL, different hash.
        _seed_page(
            store,
            run_id=run_a.id,
            source_url="https://e/m",
            content_hash="h-old",
        )
        _seed_page(
            store,
            run_id=run_b.id,
            source_url="https://e/m",
            content_hash="h-new",
        )
        # Removed: only in run_a.
        _seed_page(
            store,
            run_id=run_a.id,
            source_url="https://e/removed",
            content_hash="h-r",
        )
        # Added: only in run_b.
        _seed_page(
            store,
            run_id=run_b.id,
            source_url="https://e/added",
            content_hash="h-a",
        )
    finally:
        store.close()

    tc = _client(api_settings)
    r = tc.get(
        "/v1/diff",
        query_params={"a": run_a.id, "b": run_b.id},
        headers=AUTH,
    )
    assert r.status_code == 200
    body = r.json()
    assert body["run_a"] == run_a.id
    assert body["run_b"] == run_b.id
    assert body["unchanged_count"] == 1
    added_urls = {p["source_url"] for p in body["added"]}
    assert added_urls == {"https://e/added"}
    removed_urls = {p["source_url"] for p in body["removed"]}
    assert removed_urls == {"https://e/removed"}
    assert len(body["modified"]) == 1
    assert body["modified"][0]["before"]["content_hash"] == "h-old"
    assert body["modified"][0]["after"]["content_hash"] == "h-new"
    assert body["truncated"] is False
    assert body["total_added"] == 1
    assert body["total_removed"] == 1
    assert body["total_modified"] == 1


def test_diff_truncates_modified_list(api_settings: Settings) -> None:
    store = Store.open(api_settings.db_path)
    try:
        run_a = _seed_run(store)
        run_b = _seed_run(store)
        for i in range(150):
            _seed_page(
                store,
                run_id=run_a.id,
                source_url=f"https://e/m{i}",
                content_hash=f"h-a{i}",
            )
            _seed_page(
                store,
                run_id=run_b.id,
                source_url=f"https://e/m{i}",
                content_hash=f"h-b{i}",
            )
    finally:
        store.close()

    tc = _client(api_settings)
    r = tc.get(
        "/v1/diff",
        query_params={"a": run_a.id, "b": run_b.id, "limit": "10"},
        headers=AUTH,
    )
    assert r.status_code == 200
    body = r.json()
    assert len(body["modified"]) == 10
    assert body["truncated"] is True
    assert body["total_modified"] == 150


def test_diff_400_when_missing_query_params(api_settings: Settings) -> None:
    tc = _client(api_settings)
    r = tc.get("/v1/diff", headers=AUTH)
    assert r.status_code == 400
    r2 = tc.get("/v1/diff", query_params={"a": "x"}, headers=AUTH)
    assert r2.status_code == 400


def test_diff_unknown_runs_returns_empty_diff(api_settings: Settings) -> None:
    tc = _client(api_settings)
    r = tc.get(
        "/v1/diff",
        query_params={"a": "no-such-a", "b": "no-such-b"},
        headers=AUTH,
    )
    assert r.status_code == 200
    body = r.json()
    assert body["added"] == []
    assert body["removed"] == []
    assert body["modified"] == []
    assert body["unchanged_count"] == 0


def test_diff_requires_auth(api_settings: Settings) -> None:
    tc = _client(api_settings)
    r = tc.get("/v1/diff", query_params={"a": "x", "b": "y"})
    assert r.status_code == 401
