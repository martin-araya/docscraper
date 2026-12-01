"""Tests for the Frontmatter Pydantic model and builder (Phase 11)."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest
from pydantic import AnyHttpUrl, ValidationError

from docscraper.core.errors import ConfigError
from docscraper.core.models import Page, PageStatus, new_id
from docscraper.frontmatter.model import Frontmatter, build_frontmatter


def _page(**overrides: object) -> Page:
    base: dict[str, object] = {
        "id": new_id(),
        "tech": "actix",
        "version": "1.0",
        "source_url": "https://actix.rs/docs/intro/",
        "scraped_at": datetime(2026, 10, 11, 0, 0, 0, tzinfo=UTC),
        "content_hash": "abc123",
        "title": "Intro",
        "breadcrumbs": ["Docs", "Getting started"],
        "parent_id": None,
        "order": 0,
        "status": PageStatus.SCRAPED,
        "created_at": datetime(2026, 10, 11, 0, 0, 0, tzinfo=UTC),
        "updated_at": datetime(2026, 10, 11, 0, 0, 0, tzinfo=UTC),
    }
    base.update(overrides)
    return Page(**base)  # type: ignore[arg-type]


def test_build_from_minimal_page() -> None:
    page = _page(
        title=None,
        breadcrumbs=[],
        content_hash=None,
    )
    fm = build_frontmatter(page)
    assert fm.title is None
    assert str(fm.source_url) == "https://actix.rs/docs/intro/"
    assert fm.tech == "actix"
    assert fm.version == "1.0"
    assert fm.scraped_at == datetime(2026, 10, 11, 0, 0, 0, tzinfo=UTC)
    assert fm.content_hash is None
    assert fm.breadcrumbs == []
    assert fm.parent is None
    assert fm.order == 0
    assert fm.license is None


def test_build_preserves_all_fields() -> None:
    page = _page()
    fm = build_frontmatter(page)
    assert fm.title == "Intro"
    assert fm.content_hash == "abc123"
    assert fm.breadcrumbs == ["Docs", "Getting started"]


def test_build_with_site_license() -> None:
    from docscraper.core.models import SiteConfig

    site = SiteConfig(
        tech="actix",
        name="Actix",
        base_url="https://actix.rs/",  # type: ignore[arg-type]
        license="MIT",
    )
    page = _page()
    fm = build_frontmatter(page, site=site)
    assert fm.license == "MIT"


def test_build_without_site_keeps_license_none() -> None:
    page = _page()
    fm = build_frontmatter(page, site=None)
    assert fm.license is None


def test_build_with_explicit_parent() -> None:
    page = _page(parent_id="some-uuid")
    fm = build_frontmatter(page, parent="docs/index.md")
    assert fm.parent == "docs/index.md"


def test_build_without_parent_argument_keeps_none() -> None:
    page = _page(parent_id="some-uuid")
    fm = build_frontmatter(page)
    assert fm.parent is None


def test_build_requires_scraped_at() -> None:
    page = _page()
    # Simulate the missing-scraped_at case by mutating the field.
    page_no_scrape = page.model_copy(update={"scraped_at": None})
    with pytest.raises(ConfigError, match="scraped_at"):
        build_frontmatter(page_no_scrape)


def test_extra_field_is_model_dump_compatible() -> None:
    fm = Frontmatter(
        source_url="https://actix.rs/",  # type: ignore[arg-type]
        tech="actix",
        version="1.0",
        scraped_at=datetime(2026, 10, 11, tzinfo=UTC),
        extra={"phase": 11, "reviewed": True},
    )
    payload = fm.model_dump(mode="json", exclude={"extra"})
    payload.update(fm.extra)
    assert payload["phase"] == 11
    assert payload["reviewed"] is True


def test_rejects_unknown_top_level_field() -> None:
    with pytest.raises(ValidationError):
        Frontmatter(
            source_url="https://actix.rs/",  # type: ignore[arg-type]
            tech="actix",
            version="1.0",
            scraped_at=datetime(2026, 10, 11, tzinfo=UTC),
            bogus_field="x",  # type: ignore[call-arg]
        )


def test_tech_field_validates_pattern() -> None:
    with pytest.raises(ValidationError):
        Frontmatter(
            source_url="https://actix.rs/",  # type: ignore[arg-type]
            tech="Actix",  # uppercase not allowed
            version="1.0",
            scraped_at=datetime(2026, 10, 11, tzinfo=UTC),
        )
