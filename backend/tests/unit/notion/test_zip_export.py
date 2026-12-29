"""Unit tests for the Notion-native ZIP export (Fase 32)."""

from __future__ import annotations

import asyncio
import hashlib
import zipfile
from collections.abc import Iterable
from datetime import datetime
from pathlib import Path

import pytest

from docscraper.core.config import Settings
from docscraper.core.models import Asset, Page, PageStatus, utcnow
from docscraper.notion.zip_export import (
    build_notion_zip,
    collect_archive_files,
)
from docscraper.store.connection import Store


@pytest.fixture
def settings(tmp_path: Path) -> Settings:
    return Settings(
        output_dir=tmp_path,
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "test.sqlite",
    )


@pytest.fixture
def store() -> Store:
    s = Store.in_memory()
    try:
        yield s
    finally:
        s.close()


def _make_page(
    *,
    md_relpath: str,
    body: str,
    tech: str = "react",
    version: str = "1.0",
) -> Page:
    now = utcnow()
    return Page(
        id=hashlib.md5(md_relpath.encode()).hexdigest()[:32],
        tech=tech,
        version=version,
        source_url=f"https://example.com/{md_relpath.replace('index.md', '')}",  # type: ignore[arg-type]
        final_url=f"https://example.com/{md_relpath.replace('index.md', '')}",  # type: ignore[arg-type]
        title=md_relpath.split("/")[0],
        status=PageStatus.SCRAPED,
        scraped_at=now,
        file_path="",
        markdown_path=f"{tech}/{version}/{md_relpath}",
        created_at=now,
        updated_at=now,
    )


def _write_page_files(settings: Settings, page: Page, body: str) -> None:
    out_path = settings.output_dir / page.markdown_path
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(body, encoding="utf-8")


def test_collect_archive_files_includes_markdown(settings: Settings, store: Store) -> None:
    page = _make_page(md_relpath="intro/index.md", body="# hi")
    _write_page_files(settings, page, page.title or "hi")
    files = collect_archive_files(settings, "react", "1.0", [page], [])
    arcnames = [a for a, _ in files]
    assert "react/1.0/intro/index.md" in arcnames


def test_collect_archive_files_skips_missing_markdown(settings: Settings, store: Store) -> None:
    page = _make_page(md_relpath="intro/index.md", body="# hi")
    # Don't write the file.
    files = collect_archive_files(settings, "react", "1.0", [page], [])
    assert files == []


def test_collect_archive_files_omits_manifest(settings: Settings, store: Store) -> None:
    page = _make_page(md_relpath="intro/index.md", body="# hi")
    _write_page_files(settings, page, "hi")
    files = collect_archive_files(settings, "react", "1.0", [page], [])
    arcnames = {a for a, _ in files}
    assert "manifest.json" not in arcnames
    assert "react/1.0/manifest.json" not in arcnames


def test_collect_archive_files_assets_next_to_page(settings: Settings, store: Store) -> None:
    page = _make_page(md_relpath="intro/index.md", body="hi")
    _write_page_files(settings, page, "see ![logo](https://example.com/logo.png)")
    asset_path = settings.output_dir / "react" / "1.0" / "intro" / "images" / "logo.png"
    asset_path.parent.mkdir(parents=True, exist_ok=True)
    asset_path.write_bytes(b"\x89PNG\r\n\x1a\n")
    asset = Asset(
        id="a1",
        tech="react",
        version="1.0",
        source_url="https://example.com/logo.png",  # type: ignore[arg-type]
        local_path=str(asset_path),
        sha256="0" * 64,
        bytes=10,
        content_type="image/png",
        downloaded_at=datetime.now(),
    )
    files = collect_archive_files(settings, "react", "1.0", [page], [asset])
    arcnames = {a for a, _ in files}
    # The asset is placed under the page's directory.
    assert any(a.startswith("react/1.0/intro/images/") for a in arcnames)


def test_build_notion_zip_produces_valid_archive(settings: Settings, store: Store) -> None:
    page = _make_page(md_relpath="intro/index.md", body="body-marker")
    _write_page_files(settings, page, "body-marker")

    async def _run() -> bytes:
        from docscraper.notion.zip_export import _drain_async

        buf = bytearray()
        async for chunk in _drain_async(
            build_notion_zip(settings, "react", "1.0", [page], [], chunk=4096)
        ):
            buf.extend(chunk)
        return bytes(buf)

    body = asyncio.run(_run())
    assert body
    # Open the archive and verify the layout.
    import io

    with zipfile.ZipFile(io.BytesIO(body), "r") as zf:
        names = zf.namelist()
        assert "react/1.0/intro/index.md" in names
        assert "manifest.json" not in names
        with zf.open("react/1.0/intro/index.md") as f:
            text = f.read().decode("utf-8")
        assert "body-marker" in text


if __name__ == "__main__":  # pragma: no cover
    pytest.main([__file__, "-q"])


def test_collect_archive_files_handles_absolute_markdown_path(
    settings: Settings,
) -> None:
    """A stored absolute markdown_path (real DB) still maps to the layout."""
    page = _make_page(md_relpath="intro/index.md", body="# hi")
    path = settings.output_dir / page.markdown_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("# hi", encoding="utf-8")
    page = page.model_copy(update={"markdown_path": str(path)})
    files = collect_archive_files(settings, "react", "1.0", [page], [])
    assert "react/1.0/intro/index.md" in [arc for arc, _ in files]
