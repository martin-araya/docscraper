"""Unit tests for the idempotent page exporter (Fase 33).

Drives a mock ``NotionClientWrapper`` (a Protocol-based stub) so the
exporter's logic — idempotency, archive-then-create, hash equality —
is verified without a real network.
"""

from __future__ import annotations

import hashlib
from datetime import datetime
from pathlib import Path
from typing import Any

import pytest

from docscraper.core.config import Settings
from docscraper.core.models import (
    ExportStatus,
    Page,
    PageStatus,
    utcnow,
)
from docscraper.notion.client import NotionAPIError
from docscraper.notion.exporter import (
    ExportOutcome,
    NotionExportError,
    PageExporter,
    content_hash_of,
)
from docscraper.store.connection import Store

# --- Mock client -----------------------------------------------------------


class MockNotionClient:
    """Records every call and lets the test drive the responses."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.created: list[dict[str, Any]] = []
        self.archived: list[str] = []
        self._counter = 0
        self._fail_with: NotionAPIError | None = None

    def create_page(  # type: ignore[override]
        self,
        *,
        parent_id: str,
        title: str,
        markdown: str,
        properties: dict[str, Any] | None = None,
        icon: dict[str, Any] | None = None,
    ) -> str:
        if self._fail_with is not None:
            raise self._fail_with
        self._counter += 1
        page_id = f"page-{self._counter:03d}"
        self.created.append(
            {
                "parent_id": parent_id,
                "title": title,
                "markdown": markdown,
                "properties": properties or {},
            }
        )
        return page_id

    def archive_page(self, page_id: str) -> None:  # type: ignore[override]
        self.archived.append(page_id)

    def append_children(  # type: ignore[override]
        self, page_id: str, children: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        return []


# --- Fixtures ---------------------------------------------------------------


@pytest.fixture
def settings(tmp_path: Path) -> Settings:
    return Settings(
        notion_token="secret_test",
        notion_parent_page_id="parent-default",
        notion_concurrent_requests=1,
        notion_max_blocks_per_request=100,
        notion_max_rich_text_length=1900,
        output_dir=tmp_path,
    )


@pytest.fixture
def store() -> Store:
    s = Store.in_memory()
    try:
        yield s
    finally:
        s.close()


def _write_page_md(
    store: Store,
    settings: Settings,
    *,
    tech: str = "react",
    version: str = "1.0",
    md_relpath: str = "intro/index.md",
    body: str = "# Hello\n\nBody content.",
    title: str = "Hello",
) -> Page:
    out_path = settings.output_dir / tech / version / md_relpath
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(body, encoding="utf-8")
    now = utcnow()
    page = Page(
        id=hashlib.md5(str(out_path).encode()).hexdigest()[:32],
        tech=tech,
        version=version,
        source_url=f"https://example.com/{md_relpath}",  # type: ignore[arg-type]
        final_url=f"https://example.com/{md_relpath}",  # type: ignore[arg-type]
        title=title,
        status=PageStatus.SCRAPED,
        scraped_at=now,
        file_path=str(out_path),
        markdown_path=str(out_path),
        created_at=now,
        updated_at=now,
    )
    store.pages.upsert(page)
    return page


# --- Tests ------------------------------------------------------------------


def test_first_export_creates_page(settings: Settings, store: Store) -> None:
    page = _write_page_md(store, settings)
    client = MockNotionClient(settings)
    exporter = PageExporter(store, client, settings=settings)  # type: ignore[arg-type]
    outcome = exporter.export(page)
    assert outcome.status == ExportStatus.SUCCEEDED
    assert outcome.notion_page_id == "page-001"
    assert len(client.created) == 1
    # The page_id is persisted in the idempotency map.
    ref = store.conn.execute(  # type: ignore[attr-defined]
        "SELECT * FROM notion_pages WHERE tech = ? AND version = ? AND md_path = ?",
        ("react", "1.0", page.markdown_path),
    ).fetchone()
    assert ref is not None
    assert ref["notion_page_id"] == "page-001"


def test_repeat_export_with_same_hash_is_skipped(settings: Settings, store: Store) -> None:
    page = _write_page_md(store, settings)
    client = MockNotionClient(settings)
    exporter = PageExporter(store, client, settings=settings)  # type: ignore[arg-type]
    first = exporter.export(page)
    assert first.status == ExportStatus.SUCCEEDED
    second = exporter.export(page)
    assert second.status == ExportStatus.SKIPPED
    assert second.notion_page_id == first.notion_page_id
    # Only one create call.
    assert len(client.created) == 1


def test_changed_hash_archives_old_and_creates_new(settings: Settings, store: Store) -> None:
    page = _write_page_md(store, settings, body="v1")
    client = MockNotionClient(settings)
    exporter = PageExporter(store, client, settings=settings)  # type: ignore[arg-type]
    first = exporter.export(page)
    # Mutate the on-disk Markdown.
    Path(page.markdown_path).write_text("v2", encoding="utf-8")
    second = exporter.export(page)
    assert first.status == ExportStatus.SUCCEEDED
    assert second.status == ExportStatus.SUCCEEDED
    assert first.notion_page_id != second.notion_page_id
    assert client.archived == [first.notion_page_id]
    # The idempotency map points at the new id.
    ref = store.conn.execute(  # type: ignore[attr-defined]
        "SELECT notion_page_id FROM notion_pages WHERE tech=? AND version=? AND md_path=?",
        ("react", "1.0", page.markdown_path),
    ).fetchone()
    assert ref["notion_page_id"] == second.notion_page_id


def test_missing_parent_raises_export_error(settings: Settings, store: Store) -> None:
    settings = Settings(
        notion_token="secret_test",
        notion_parent_page_id=None,
        notion_per_tech_parent={},
        output_dir=settings.output_dir,
    )
    page = _write_page_md(store, settings)
    client = MockNotionClient(settings)
    exporter = PageExporter(store, client, settings=settings)  # type: ignore[arg-type]
    with pytest.raises(NotionExportError):
        exporter.export(page)


def test_api_error_returns_failed(settings: Settings, store: Store) -> None:
    page = _write_page_md(store, settings)
    client = MockNotionClient(settings)
    client._fail_with = NotionAPIError("notion down", status=502, retryable=True)
    exporter = PageExporter(store, client, settings=settings)  # type: ignore[arg-type]
    outcome = exporter.export(page)
    assert outcome.status == ExportStatus.FAILED
    assert outcome.error is not None
    assert "notion down" in outcome.error


def test_content_hash_of_is_stable() -> None:
    a = content_hash_of("hello")
    b = content_hash_of("hello")
    assert a == b
    assert content_hash_of("hello") != content_hash_of("world")


def test_empty_markdown_is_skipped(settings: Settings, store: Store) -> None:
    page = _write_page_md(store, settings, body="   \n\n  ")
    client = MockNotionClient(settings)
    exporter = PageExporter(store, client, settings=settings)  # type: ignore[arg-type]
    outcome = exporter.export(page)
    assert outcome.status == ExportStatus.SKIPPED
    assert outcome.error == "empty_markdown"
    assert len(client.created) == 0


if __name__ == "__main__":  # pragma: no cover
    pytest.main([__file__, "-q"])
