"""Tests for the audit endpoints (Phase 42)."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.core.config import Settings
from docscraper.core.models import (
    Page,
    PageStatus,
    new_id,
    utcnow,
)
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


def _seed_page(
    store: Store,
    *,
    tech: str = "actix",
    version: str = "1.0",
    source_url: str = "https://e/1",
    title: str = "p",
    status: PageStatus = PageStatus.SCRAPED,
    markdown_path: str | None = None,
    adapter: str | None = None,
) -> Page:
    p = Page(
        id=new_id(),
        tech=tech,
        version=version,
        source_url=source_url,
        title=title,
        status=status,
        markdown_path=markdown_path,
        adapter=adapter,
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    store.pages.upsert(p)
    return p


# ---------------------------------------------------------------------------
# /v1/audit/sitemap/:tech/:version
# ---------------------------------------------------------------------------


def test_sitemap_lists_pages(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        _seed_page(s, source_url="https://e/1")
        _seed_page(s, source_url="https://e/2")
        _seed_page(s, tech="react", source_url="https://e/3")
    finally:
        s.close()
    body = _client(settings).get("/v1/audit/sitemap/actix/1.0", headers=AUTH).json()
    assert len(body["items"]) == 2


def test_sitemap_filters_by_status(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        _seed_page(s, source_url="https://e/1", status=PageStatus.SCRAPED)
        _seed_page(s, source_url="https://e/2", status=PageStatus.FAILED)
    finally:
        s.close()
    body = (
        _client(settings)
        .get(
            "/v1/audit/sitemap/actix/1.0",
            query_params={"status": "failed"},
            headers=AUTH,
        )
        .json()
    )
    assert len(body["items"]) == 1
    assert body["items"][0]["status"] == "failed"


def test_sitemap_invalid_status(settings: Settings) -> None:
    resp = _client(settings).get(
        "/v1/audit/sitemap/actix/1.0",
        query_params={"status": "bogus"},
        headers=AUTH,
    )
    assert resp.status_code == 400


# ---------------------------------------------------------------------------
# /v1/audit/coverage/:tech/:version
# ---------------------------------------------------------------------------


def test_coverage_groups_by_status(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        _seed_page(s, source_url="https://e/1", status=PageStatus.SCRAPED)
        _seed_page(s, source_url="https://e/2", status=PageStatus.SCRAPED)
        _seed_page(s, source_url="https://e/3", status=PageStatus.FAILED)
    finally:
        s.close()
    body = _client(settings).get("/v1/audit/coverage/actix/1.0", headers=AUTH).json()
    assert body["discovered"] == 3
    assert body["by_status"]["scraped"] == 2
    assert body["by_status"]["failed"] == 1


def test_coverage_groups_by_section(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        _seed_page(s, source_url="https://e/docs/intro/one")
        _seed_page(s, source_url="https://e/docs/intro/two")
        _seed_page(s, source_url="https://e/blog/post-1")
    finally:
        s.close()
    body = _client(settings).get("/v1/audit/coverage/actix/1.0", headers=AUTH).json()
    by_section = body["by_section"]
    assert by_section["/docs/"]["total"] == 2
    assert by_section["/blog/"]["total"] == 1


def test_coverage_empty(settings: Settings) -> None:
    body = _client(settings).get("/v1/audit/coverage/actix/1.0", headers=AUTH).json()
    assert body["discovered"] == 0
    assert body["by_status"] == {}


# ---------------------------------------------------------------------------
# /v1/audit/selectors/:tech
# ---------------------------------------------------------------------------


def test_selectors_conversion_rate(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        _seed_page(
            s,
            source_url="https://e/1",
            status=PageStatus.SCRAPED,
            markdown_path="out/a.md",
            adapter="YAMLAdapter",
        )
        _seed_page(
            s,
            source_url="https://e/2",
            status=PageStatus.SCRAPED,
            markdown_path="out/b.md",
            adapter="_generic_",
        )
        # Converted page with unknown adapter (pre-migration or deleted SiteConfig).
        _seed_page(
            s,
            source_url="https://e/3",
            status=PageStatus.SCRAPED,
            markdown_path="out/c.md",
            adapter=None,
        )
        # Scraped but no markdown_path → not counted in ``converted_total``.
        _seed_page(s, source_url="https://e/4", status=PageStatus.SCRAPED, markdown_path=None)
    finally:
        s.close()
    body = _client(settings).get("/v1/audit/selectors/actix", headers=AUTH).json()
    assert body["scraped_total"] == 4
    assert body["converted_total"] == 3
    assert body["conversion_rate"] == pytest.approx(3 / 4)
    assert body["generic_extractor_estimate"] == 1
    assert body["unknown_adapter_total"] == 1
    by_adapter = {row["adapter"]: row["converted"] for row in body["by_adapter"]}
    assert by_adapter == {"YAMLAdapter": 1, "_generic_": 1, "_unknown_": 1}


def test_selectors_empty(settings: Settings) -> None:
    body = _client(settings).get("/v1/audit/selectors/actix", headers=AUTH).json()
    assert body["scraped_total"] == 0
    assert body["converted_total"] == 0
    assert body["conversion_rate"] == 0.0
    assert body["generic_extractor_estimate"] == 0
    assert body["unknown_adapter_total"] == 0
    assert body["by_adapter"] == []


# ---------------------------------------------------------------------------
# /v1/audit/links/:run_id
# ---------------------------------------------------------------------------


def test_links_returns_results_for_run(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        broken = json.dumps(
            [{"md_path": "out/actix/1.0/x/index.md", "raw_url": "y", "reason": "missing"}]
        )
        s.execute(
            "INSERT INTO link_results (id, run_id, page_id, tech, version, "
            "total_links, internal_total, external_total, broken_count, "
            "anchor_count, broken, anchors, created_at) "
            "VALUES (?, ?, ?, ?, ?, 0, 0, 0, 1, 0, ?, '[]', ?)",
            (
                "lr-1",
                "run-1",
                "page-1",
                "actix",
                "1.0",
                broken,
                datetime.now(UTC).isoformat(),
            ),
        )
    finally:
        s.close()
    body = _client(settings).get("/v1/audit/links/run-1", headers=AUTH).json()
    assert len(body["items"]) == 1
    assert body["items"][0]["broken_count"] == 1


def test_links_empty_run(settings: Settings) -> None:
    body = _client(settings).get("/v1/audit/links/no-such-run", headers=AUTH).json()
    assert body["items"] == []


# ---------------------------------------------------------------------------
# /v1/audit/links-external/:run_id
# ---------------------------------------------------------------------------


def test_links_external_returns_rows(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        s.link_checks.bulk_insert(
            [
                {
                    "run_id": "run-1",
                    "source_url": "https://e/1",
                    "target_url": "https://ext/1",
                    "status_code": 200,
                    "ok": 1,
                    "method": "HEAD",
                    "error": None,
                    "duration_ms": 50,
                    "checked_at": datetime.now(UTC),
                },
                {
                    "run_id": "run-1",
                    "source_url": "https://e/1",
                    "target_url": "https://ext/2",
                    "status_code": 500,
                    "ok": 0,
                    "method": "HEAD",
                    "error": "HTTP 500",
                    "duration_ms": 30,
                    "checked_at": datetime.now(UTC),
                },
            ]
        )
    finally:
        s.close()
    body = _client(settings).get("/v1/audit/links-external/run-1", headers=AUTH).json()
    assert body["total"] == 2
    assert body["failed"] == 1
    assert len(body["items"]) == 2


def test_links_external_only_failed_filter(settings: Settings) -> None:
    s = Store.open(settings.db_path)
    try:
        s.link_checks.bulk_insert(
            [
                {
                    "run_id": "r",
                    "source_url": "s",
                    "target_url": "https://a/1",
                    "status_code": 200,
                    "ok": 1,
                    "method": "HEAD",
                    "error": None,
                    "duration_ms": 10,
                    "checked_at": datetime.now(UTC),
                },
                {
                    "run_id": "r",
                    "source_url": "s",
                    "target_url": "https://a/2",
                    "status_code": 404,
                    "ok": 0,
                    "method": "HEAD",
                    "error": "HTTP 404",
                    "duration_ms": 10,
                    "checked_at": datetime.now(UTC),
                },
            ]
        )
    finally:
        s.close()
    body = (
        _client(settings)
        .get(
            "/v1/audit/links-external/r",
            query_params={"only_failed": "1"},
            headers=AUTH,
        )
        .json()
    )
    assert body["total"] == 2
    assert body["failed"] == 1
    assert len(body["items"]) == 1
    assert body["items"][0]["target_url"] == "https://a/2"


# ---------------------------------------------------------------------------
# POST /v1/audit/scan
# ---------------------------------------------------------------------------


def test_scan_enqueues_job(settings: Settings) -> None:
    resp = _client(settings).post(
        "/v1/audit/scan",
        json_data={"tech": "actix", "version": "1.0", "sample_size": 10},
        headers=AUTH,
    )
    assert resp.status_code == 202
    body = resp.json()
    assert body["audit_id"]
    assert body["job_id"]
    s = Store.open(settings.db_path)
    try:
        row = s.fetchone("SELECT * FROM jobs WHERE id = ?", (body["job_id"],))
    finally:
        s.close()
    assert row is not None
    assert row["kind"] == "audit_links"


def test_scan_422_on_bad_tech(settings: Settings) -> None:
    resp = _client(settings).post(
        "/v1/audit/scan",
        json_data={"tech": "BAD TECH", "version": "1.0"},
        headers=AUTH,
    )
    assert resp.status_code == 422


# ---------------------------------------------------------------------------
# auth
# ---------------------------------------------------------------------------


def test_audit_requires_auth(settings: Settings) -> None:
    resp = _client(settings).get("/v1/audit/coverage/actix/1.0")
    assert resp.status_code == 401
