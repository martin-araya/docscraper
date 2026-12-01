"""Tests for the Pydantic v2 domain models (Fase 2)."""

from __future__ import annotations

import json
from datetime import UTC, datetime

import pytest
from pydantic import ValidationError

from docscraper.core.models import (
    Event,
    EventLevel,
    EventType,
    Job,
    JobKind,
    JobStatus,
    Page,
    PageStatus,
    Run,
    RunStage,
    RunStatus,
    SiteConfig,
    SiteStatus,
    VersionSource,
    new_id,
    utcnow,
)


def test_new_id_is_32_hex_chars() -> None:
    for _ in range(10):
        ident = new_id()
        assert len(ident) == 32
        int(ident, 16)


def test_utcnow_is_timezone_aware_utc() -> None:
    now = utcnow()
    assert now.tzinfo is not None
    assert now.utcoffset().total_seconds() == 0


def test_site_config_minimal_required() -> None:
    cfg = SiteConfig(tech="react", name="React", base_url="https://react.dev/")
    assert cfg.tech == "react"
    assert cfg.name == "react.dev" or cfg.name == "React"
    assert str(cfg.base_url) == "https://react.dev/"
    assert cfg.discoverers == ["llms_txt", "sitemap", "nav_crawl", "seeds"]
    assert cfg.needs_js is False
    assert cfg.status is SiteStatus.ACTIVE
    assert cfg.version_source is VersionSource.URL


def test_site_config_tech_pattern_rejects_uppercase() -> None:
    with pytest.raises(ValidationError):
        SiteConfig(tech="React", name="React", base_url="https://react.dev/")


def test_site_config_rejects_bad_url() -> None:
    with pytest.raises(ValidationError):
        SiteConfig(tech="react", name="React", base_url="not a url")


def test_site_config_extra_forbid() -> None:
    with pytest.raises(ValidationError):
        SiteConfig(
            tech="react",
            name="React",
            base_url="https://react.dev/",
            unknown_field=True,
        )


def test_site_config_serializes_to_json() -> None:
    cfg = SiteConfig(tech="react", name="React", base_url="https://react.dev/")
    blob = cfg.model_dump_json()
    decoded = json.loads(blob)
    assert decoded["tech"] == "react"
    assert decoded["base_url"] == "https://react.dev/"


def test_page_defaults() -> None:
    ts = utcnow()
    page = Page(
        id=new_id(),
        tech="actix",
        version="0.1",
        source_url="https://actix.rs/docs/",
        created_at=ts,
        updated_at=ts,
    )
    assert page.status is PageStatus.PENDING
    assert page.breadcrumbs == []
    assert page.order == 0
    assert page.error is None
    assert page.run_id is None


def test_page_accepts_http_date_last_modified() -> None:
    """Legacy rows may hold the raw RFC 1123 header; it must rehydrate."""
    ts = utcnow()
    page = Page(
        id=new_id(),
        tech="angular",
        version="adhoc",
        source_url="https://angular.dev/overview",
        last_modified="Wed, 14 Oct 2026 23:50:40 GMT",  # type: ignore[arg-type]
        created_at=ts,
        updated_at=ts,
    )
    assert page.last_modified == datetime(2026, 10, 14, 23, 50, 40, tzinfo=UTC)


def test_run_full_stages_default() -> None:
    ts = utcnow()
    run = Run(
        id=new_id(),
        tech="react",
        version="19.0",
        created_at=ts,
        updated_at=ts,
    )
    assert run.stages == list(RunStage)
    assert run.status is RunStatus.QUEUED
    assert run.counters == {}


def test_job_default_retries() -> None:
    ts = utcnow()
    job = Job(
        id=new_id(),
        run_id=new_id(),
        kind=JobKind.FETCH_PAGE,
        created_at=ts,
    )
    assert job.status is JobStatus.QUEUED
    assert job.attempts == 0
    assert job.max_attempts == 3
    assert job.payload == {}


def test_event_with_optional_ids() -> None:
    evt = Event(
        id=new_id(),
        ts=utcnow(),
        level=EventLevel.INFO,
        type=EventType.RUN_STARTED,
        message="started",
    )
    assert evt.run_id is None
    assert evt.job_id is None
    assert evt.context == {}


def test_enums_have_expected_values() -> None:
    assert PageStatus.SCRAPED.value == "scraped"
    assert RunStage.DISCOVER.value == "discover"
    assert JobKind.EXPORT_NOTION.value == "export_notion"
    assert EventLevel.ERROR.value == "error"
    assert EventType.PAGE_FAILED.value == "page_failed"


def test_run_serializes_with_iso_timestamps() -> None:
    ts = utcnow()
    run = Run(
        id=new_id(),
        tech="rust",
        version="1.80",
        created_at=ts,
        updated_at=ts,
    )
    blob = json.loads(run.model_dump_json())
    assert "T" in blob["created_at"]
    assert blob["created_at"].endswith("+00:00") or blob["created_at"].endswith("Z")
