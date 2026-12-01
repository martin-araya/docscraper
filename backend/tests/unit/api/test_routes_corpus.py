"""Tests for the corpus ZIP download endpoint (Phase 23, Phase 49)."""

from __future__ import annotations

import asyncio
import hashlib
import io
import zipfile
from pathlib import Path

import pytest

from docscraper.api import create_app
from docscraper.api.routes.corpus import corpus_zip_stream
from docscraper.core.config import Settings
from docscraper.core.models import (
    Asset,
    Page,
    PageStatus,
    new_id,
    utcnow,
)
from docscraper.store.connection import Store


def _seed_page(
    store: Store,
    *,
    tech: str = "actix",
    version: str = "1.0",
    markdown_path: str | None = None,
    title: str = "untitled",
    status: PageStatus = PageStatus.SCRAPED,
) -> Page:
    page = Page(
        id=new_id(),
        tech=tech,
        version=version,
        source_url=f"https://example.com/{markdown_path or 'page'}",
        title=title,
        status=status,
        markdown_path=markdown_path,
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    store.pages.upsert(page)
    return page


def _seed_asset(
    store: Store,
    *,
    tech: str = "actix",
    version: str = "1.0",
    local_path: str | None = None,
) -> Asset:
    asset = Asset(
        id=new_id(),
        tech=tech,
        version=version,
        source_url="https://example.com/img.png",
        local_path=local_path or "/tmp/missing.png",
        sha256=hashlib.sha256(b"x").hexdigest(),
        bytes=1,
        content_type="image/png",
        downloaded_at=utcnow(),
    )
    store.assets.upsert(asset)
    return asset


def _write_md(base: Path, rel: str, body: str) -> Path:
    full = base / rel
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(body, encoding="utf-8")
    return full


async def _collect(gen) -> bytes:
    out = bytearray()
    async for chunk in gen:
        out.extend(chunk)
    return bytes(out)


# ---------------------------------------------------------------------------
# async generator unit tests
# ---------------------------------------------------------------------------


async def test_stream_corpus_raises_not_found_for_missing_pages(
    api_settings: Settings,
) -> None:
    """No pages seeded for this (tech, version): the generator raises
    NotFoundError so the handler can map it to a clean 404 before the
    StreamingResponse is built.
    """
    from docscraper.core.errors import NotFoundError

    with pytest.raises(NotFoundError):
        async for _ in corpus_zip_stream(api_settings, "ghost", "0.0.1"):
            pass  # pragma: no cover


async def test_stream_corpus_zip_skips_pages_without_markdown_path(
    api_settings: Settings,
) -> None:
    """Pages with ``markdown_path=None`` don't contribute to the archive."""
    store = Store.open(api_settings.db_path)
    try:
        _seed_page(store, markdown_path=None)  # type: ignore[arg-type]
    finally:
        store.close()

    blob = await _collect(corpus_zip_stream(api_settings, "actix", "1.0"))
    with zipfile.ZipFile(io.BytesIO(blob)) as zf:
        names = zf.namelist()
        assert names == ["actix/1.0/manifest.json"]


async def test_stream_corpus_zip_contains_expected_files(
    api_settings: Settings, tmp_path: Path
) -> None:
    base = api_settings.output_dir
    _write_md(base, "index.md", "# Index\n")
    _write_md(base, "guide/intro.md", "# Intro\nhi\n")
    _write_md(base, "guide/setup.md", "# Setup\nbye\n")

    store = Store.open(api_settings.db_path)
    try:
        _seed_page(store, markdown_path="index.md", title="Index")
        _seed_page(store, markdown_path="guide/intro.md", title="Intro")
        _seed_page(store, markdown_path="guide/setup.md", title="Setup")
    finally:
        store.close()

    blob = await _collect(corpus_zip_stream(api_settings, "actix", "1.0"))
    with zipfile.ZipFile(io.BytesIO(blob)) as zf:
        names = set(zf.namelist())
        assert "actix/1.0/index.md" in names
        assert "actix/1.0/guide/intro.md" in names
        assert "actix/1.0/guide/setup.md" in names
        assert "actix/1.0/manifest.json" in names
        assert zf.read("actix/1.0/guide/intro.md") == b"# Intro\nhi\n"
        import json as _json

        manifest = _json.loads(zf.read("actix/1.0/manifest.json"))
        assert manifest["tech"] == "actix"
        assert manifest["version"] == "1.0"
        assert manifest["page_count"] == 3
        assert {p["path"] for p in manifest["pages"]} == {
            "index.md",
            "guide/intro.md",
            "guide/setup.md",
        }


async def test_stream_corpus_zip_streams_in_chunks(
    api_settings: Settings,
) -> None:
    """A multi-page corpus produces more than one chunk of output."""
    import os

    payload = os.urandom(16 * 1024)  # 16 KiB of incompressible bytes per page
    base = api_settings.output_dir
    store = Store.open(api_settings.db_path)
    try:
        for i in range(8):
            rel = f"p{i:02d}.md"
            full = base / rel
            full.parent.mkdir(parents=True, exist_ok=True)
            full.write_bytes(payload)
            _seed_page(store, markdown_path=rel)
    finally:
        store.close()

    chunks: list[bytes] = []
    async for c in corpus_zip_stream(api_settings, "actix", "1.0"):
        chunks.append(c)
    assert len(chunks) > 1, "ZIP should be split into multiple chunks"


async def test_stream_corpus_zip_includes_assets(api_settings: Settings, tmp_path: Path) -> None:
    base = api_settings.output_dir
    _write_md(base, "actix/1.0/index.md", "# Index\n")
    img_path = tmp_path / "logo.png"
    img_bytes = b"\x89PNG\r\n\x1a\n" + b"x" * 1024
    img_path.write_bytes(img_bytes)

    store = Store.open(api_settings.db_path)
    try:
        _seed_page(store, markdown_path="index.md")
        _seed_asset(store, local_path=str(img_path))
    finally:
        store.close()

    blob = await _collect(corpus_zip_stream(api_settings, "actix", "1.0"))
    with zipfile.ZipFile(io.BytesIO(blob)) as zf:
        names = [n for n in zf.namelist() if n.startswith("actix/1.0/images/")]
        assert len(names) == 1
        assert zf.read(names[0]) == img_bytes


async def test_stream_corpus_zip_skips_missing_files(
    api_settings: Settings,
) -> None:
    """A page whose markdown_path no longer exists on disk is skipped."""
    store = Store.open(api_settings.db_path)
    try:
        _seed_page(store, markdown_path="missing.md")
    finally:
        store.close()

    blob = await _collect(corpus_zip_stream(api_settings, "actix", "1.0"))
    with zipfile.ZipFile(io.BytesIO(blob)) as zf:
        names = zf.namelist()
        assert names == ["actix/1.0/manifest.json"]


# ---------------------------------------------------------------------------
# route registration smoke
# ---------------------------------------------------------------------------


def test_corpus_route_registered(api_settings: Settings) -> None:
    app = create_app(api_settings)
    paths = [getattr(r, "route", "") for r in app.router.get_routes()]
    assert any("/v1/corpus/:tech/:version" in p for p in paths)


def test_corpus_404_when_no_pages(api_settings: Settings) -> None:
    """The handler does the 404 check before the StreamingResponse is built."""
    from robyn.testing import TestClient

    app = create_app(api_settings)
    test_client = TestClient(app)
    resp = test_client.get(
        "/v1/corpus/ghost/0.0.1.zip",
        headers={"Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 404
    body = resp.json()
    assert body["status"] == 404
    assert body["title"] == "Not Found"


def test_corpus_zip_handler_returns_200(api_settings: Settings) -> None:
    """Smoke test: a valid request to ``/v1/corpus/.../....zip`` returns 200.

    Robyn's :class:`TestClient` does not stream the body of a
    :class:`StreamingResponse` — the captured body is the
    ``repr()`` of the wrapper, not the ZIP bytes. The streaming
    path is covered end-to-end by
    ``tests/integration/api/test_streaming_downloads.py`` against a
    real server. Here we just verify the handler does not crash
    and the status code is 200 for a valid request.
    """
    from robyn.testing import TestClient

    base = api_settings.output_dir
    _write_md(base, "index.md", "# Index\n")
    store = Store.open(api_settings.db_path)
    try:
        _seed_page(store, markdown_path="index.md")
    finally:
        store.close()

    app = create_app(api_settings)
    test_client = TestClient(app)
    resp = test_client.get(
        "/v1/corpus/actix/1.0.zip",
        headers={"Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 200


async def test_stream_corpus_zip_normalizes_prefixed_and_absolute_paths(
    api_settings: Settings,
) -> None:
    """Verifies that markdown_path with tech/version prefix or absolute path
    does not create duplicate directory segments or absolute paths in the ZIP."""
    base = api_settings.output_dir
    _write_md(base, "actix/1.0/guide/start.md", "# Start\n")
    p2 = _write_md(base, "actix/1.0/api/core.md", "# Core\n")

    store = Store.open(api_settings.db_path)
    try:
        # p1 seeded with prefixed relative path
        _seed_page(store, markdown_path="actix/1.0/guide/start.md", title="Start")
        # p2 seeded with absolute path
        _seed_page(store, markdown_path=str(p2.resolve()), title="Core")
    finally:
        store.close()

    blob = await _collect(corpus_zip_stream(api_settings, "actix", "1.0"))
    with zipfile.ZipFile(io.BytesIO(blob)) as zf:
        names = set(zf.namelist())
        assert "actix/1.0/guide/start.md" in names
        assert "actix/1.0/api/core.md" in names
        # Ensure no duplicated tech/version prefix
        assert not any("actix/1.0/actix/1.0" in n for n in names)
        # Ensure no absolute paths in arcname
        assert not any(str(base) in n for n in names)
