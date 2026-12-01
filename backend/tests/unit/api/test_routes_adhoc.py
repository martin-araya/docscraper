"""Unit tests for ad-hoc link API routes (Fase 63)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from robyn.testing import TestClient

from docscraper.core.models import JobKind, PageStatus
from docscraper.store.connection import Store

AUTH = {"Authorization": "Bearer test-secret"}


def test_post_runs_links_valid_urls(client: TestClient, open_db: Store) -> None:
    resp = client.post(
        "/v1/runs/links",
        json_data={
            "urls": [
                "https://example.com/docs/intro",
                "https://example.com/docs/guide",
            ],
            "tech": "adhoc",
            "name": "manual_batch",
        },
        headers=AUTH,
    )
    assert resp.status_code == 202
    body = resp.json()
    assert body["status"] == "accepted"
    assert body["total_links"] == 2
    assert body["valid_links"] == 2
    assert body["rejected_links"] == 0
    assert body["enqueued_jobs"] == 2
    run_id = body["run_id"]

    # Verify run persisted
    run = open_db.runs.find_by_id(run_id)
    assert run is not None
    assert run.tech == "adhoc"

    # Verify pages persisted
    pages = open_db.pages.list_for_run(run_id)
    assert len(pages) == 2
    urls = {str(p.source_url) for p in pages}
    assert "https://example.com/docs/intro" in urls

    # Verify jobs enqueued
    jobs = open_db.fetchall("SELECT kind, payload FROM jobs WHERE run_id = ?", (run_id,))
    assert len(jobs) == 2
    assert all(row["kind"] == JobKind.FETCH_PAGE.value for row in jobs)


def test_post_runs_links_empty_list_returns_422(client: TestClient) -> None:
    resp = client.post(
        "/v1/runs/links",
        json_data={"urls": []},
        headers=AUTH,
    )
    assert resp.status_code == 422
    body = resp.json()
    assert "error" in body or "detail" in body or body.get("status") == 422


def test_post_runs_links_invalid_urls_returns_422(client: TestClient) -> None:
    resp = client.post(
        "/v1/runs/links",
        json_data={"urls": ["ftp://invalid-scheme.org", "not-a-valid-url"]},
        headers=AUTH,
    )
    assert resp.status_code == 422
    body = resp.json()
    assert body["status"] == 422
    assert "title" in body


def test_post_upload_links_txt_file(client: TestClient, open_db: Store) -> None:
    txt_content = (
        b"# Links to scrape\n"
        b"https://test.io/page1 [tech=react]\n"
        b"\n"
        b"https://test.io/page2\n"
        b"https://test.io/page3\n"
    )

    resp = client.post(
        "/v1/runs/upload-links",
        files={"file": ("links.txt", txt_content)},
        headers=AUTH,
    )
    assert resp.status_code == 202
    body = resp.json()
    assert body["status"] == "accepted"
    assert body["valid_links"] == 3
    assert body["enqueued_jobs"] == 3

    run_id = body["run_id"]
    pages = open_db.pages.list_for_run(run_id)
    assert len(pages) == 3


def test_post_upload_links_md_file(client: TestClient, open_db: Store) -> None:
    md_content = b"""# Documentation Index
Here is the [Getting Started](https://markdown-site.org/intro) page.
And check <https://markdown-site.org/advanced> autolink.
[Ref Link]: https://markdown-site.org/reference "Reference"
"""

    resp = client.post(
        "/v1/runs/upload-links",
        files={"file": ("guide.md", md_content)},
        headers=AUTH,
    )
    assert resp.status_code == 202
    body = resp.json()
    assert body["status"] == "accepted"
    assert body["valid_links"] >= 2

    run_id = body["run_id"]
    pages = open_db.pages.list_for_run(run_id)
    assert len(pages) >= 2


def test_post_upload_links_empty_file_returns_422(client: TestClient) -> None:
    resp = client.post(
        "/v1/runs/upload-links",
        files={"file": ("empty.txt", b"")},
        headers=AUTH,
    )
    assert resp.status_code == 422
    body = resp.json()
    assert body["status"] == 422


def test_post_runs_links_accepts_links_alias(client: TestClient, open_db: Store) -> None:
    """Audit 5.9: POST /v1/runs/links with links=[...] instead of urls=[...] succeeds with 202."""
    resp = client.post(
        "/v1/runs/links",
        json_data={
            "links": [
                "https://example.com/docs/intro",
                "https://example.com/docs/guide",
            ],
            "tech": "adhoc",
        },
        headers=AUTH,
    )
    assert resp.status_code == 202
    body = resp.json()
    assert body["status"] == "accepted"
    assert body["total_links"] == 2
    assert body["valid_links"] == 2
    assert body["enqueued_jobs"] == 2
