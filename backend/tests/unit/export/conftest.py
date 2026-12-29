"""Fixtures for the export-target tests."""

from __future__ import annotations

from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path

import pytest

from docscraper.core.config import Settings
from docscraper.core.models import Page, PageStatus, new_id


@pytest.fixture
def settings(tmp_path: Path) -> Settings:
    return Settings(
        output_dir=tmp_path / "out",
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "test.sqlite",
        config_dir=tmp_path / "configs",
        error_samples_dir=tmp_path / "errors",
    )


@pytest.fixture
def make_page(settings: Settings) -> Callable[..., Page]:
    def _make(
        rel: str,
        body: str,
        *,
        tech: str = "demo",
        version: str = "adhoc",
        title: str | None = None,
        source_url: str | None = None,
    ) -> Page:
        now = datetime.now(UTC)
        slug = rel.removesuffix("/index.md").removesuffix(".md")
        page = Page(
            id=new_id(),
            tech=tech,
            version=version,
            source_url=source_url or f"https://docs.example.com/{slug}",
            title=title or slug,
            status=PageStatus.SCRAPED,
            scraped_at=now,
            markdown_path=f"{tech}/{version}/{rel}",
            created_at=now,
            updated_at=now,
        )
        path = settings.output_dir / page.markdown_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
        return page

    return _make
