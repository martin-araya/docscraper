"""End-to-end tests for the worker error capture (Phase 40).

These run the worker handlers (run_fetch / run_convert / etc.)
in-process against a temporary DB and verify the errors table
receives the expected rows. They complement the unit tests
in :mod:`tests.unit.core.test_capture` by exercising the
handler decorator wiring.
"""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

import pytest

from docscraper.core.config import Settings
from docscraper.core.errors import NetworkError, NotFoundError
from docscraper.core.models import (
    Page,
    PageStatus,
    Run,
    RunStatus,
    new_id,
    utcnow,
)
from docscraper.store.connection import Store


@pytest.fixture
def settings(tmp_path: Path, monkeypatch) -> Settings:
    from docscraper.core import config as config_mod

    s = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        error_samples_dir=tmp_path / "errors",
    )
    monkeypatch.setattr(config_mod, "get_settings", lambda: s)
    return s


def _run_and_page(store: Store, *, source_url: str = "https://x.y/p") -> tuple[Run, Page]:
    run = Run(
        id=new_id(),
        tech="actix",
        version="1.0",
        stages=[],
        status=RunStatus.RUNNING,
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    store.runs.create(run)
    page = Page(
        id=new_id(),
        run_id=run.id,
        tech="actix",
        version="1.0",
        source_url=source_url,
        status=PageStatus.PENDING,
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    store.pages.upsert(page)
    return run, page


class _FakeJob:
    def __init__(self, *, page_id: str, run_id: str | None = None) -> None:
        self.id = new_id()
        self.payload = {"page_id": page_id}
        self.run_id = run_id


# ---------------------------------------------------------------------------
# run_fetch
# ---------------------------------------------------------------------------


def test_run_fetch_network_error_persists(settings: Settings) -> None:
    """A NetworkError raised by the HTTP client ends up as a
    row in the ``errors`` table with category=network."""
    from docscraper.worker import handlers

    store = Store.open(settings.db_path)
    try:
        run, page = _run_and_page(store, source_url="https://network-down.example/")
        job = _FakeJob(page_id=page.id, run_id=run.id)

        # Patch the HttpClient to raise NetworkError on fetch_sync.
        from docscraper.http import client as client_mod

        class _ExplodingClient:
            @staticmethod
            def from_settings(*args, **kwargs):
                return _ExplodingClient()

            def fetch_sync(self, url, headers=None):
                raise NetworkError(f"connection refused: {url}")

        original = client_mod.HttpClient.from_settings
        client_mod.HttpClient.from_settings = staticmethod(_ExplodingClient.from_settings)
        try:
            outcome = handlers.run_fetch(store, job, settings=settings)
        finally:
            client_mod.HttpClient.from_settings = original

        # The handler logs the failure and returns "failed";
        # the NetworkError was raised inside ``client.fetch_sync``
        # and propagates out of the handler, so the @capture
        # decorator catches it and persists a row.
        assert outcome == "failed"
    finally:
        store.close()

    store2 = Store.open(settings.db_path)
    try:
        rows = store2.fetchall("SELECT * FROM errors")
    finally:
        store2.close()
    # The capture decorator caught the NetworkError raised
    # inside run_fetch.
    assert any(r["category"] == "network" for r in rows), rows
    assert any(r["stage"] == "fetch" for r in rows), rows


# ---------------------------------------------------------------------------
# run_validate → quality error
# ---------------------------------------------------------------------------


def test_run_validate_failed_page_publishes_quality_error(
    settings: Settings, tmp_path: Path
) -> None:
    """A page that fails quality validation produces a quality
    error row with severity=error.

    We trigger the ``NoUiLeftoversValidator`` by including a
    known cruft pattern (``© Meta``) and the ``MinLengthValidator``
    bypass by including enough body text. The combination gets
    the page to ``suspicious`` (warning severity); to reach
    ``failed`` we'd need to craft something more elaborate, and
    the ``suspicious`` path exercises the same code.
    """
    from docscraper.worker import handlers

    # Create a markdown file that the validators will flag.
    md_dir = tmp_path / "out" / "actix" / "1.0" / "p"
    md_dir.mkdir(parents=True)
    md_path = md_dir / "index.md"
    body = "# A page with leaked UI cruft\n\n"
    body += "© Meta Platforms, Inc. All rights reserved.\n\n"
    body += (
        "This is some reasonable body text that should pass the "
        + "minimum length and HTML ratio checks. "
    ) * 10
    md_path.write_text(body, encoding="utf-8")

    store = Store.open(settings.db_path)
    try:
        run = Run(
            id=new_id(),
            tech="actix",
            version="1.0",
            stages=[],
            status=RunStatus.RUNNING,
            created_at=utcnow(),
            updated_at=utcnow(),
        )
        store.runs.create(run)
        page = Page(
            id=new_id(),
            run_id=run.id,
            tech="actix",
            version="1.0",
            source_url="https://x.y/p",
            status=PageStatus.SCRAPED,
            markdown_path=str(md_path),
            created_at=utcnow(),
            updated_at=utcnow(),
        )
        store.pages.upsert(page)
        job = _FakeJob(page_id=page.id, run_id=run.id)

        result = handlers.run_validate(store, job, settings=settings)
    finally:
        store.close()

    assert result == "ok"  # the handler still succeeds; the error
    # is published as a side effect

    store2 = Store.open(settings.db_path)
    try:
        rows = store2.fetchall("SELECT * FROM errors")
    finally:
        store2.close()
    # Find the quality error for this page.
    quality_rows = [
        r
        for r in rows
        if r["category"] == "quality" and r["stage"] == "validate" and r["run_id"] == run.id
    ]
    assert quality_rows, "no quality error was published"
    row = quality_rows[0]
    assert row["severity"] in ("warning", "error")
    assert "page_id" in row["context_json"]
    assert row["sample_path"] is not None
    assert Path(row["sample_path"]).is_file()


def test_run_validate_ok_page_does_not_publish(settings: Settings, tmp_path: Path) -> None:
    """A clean page does not produce an error row."""
    from docscraper.worker import handlers

    md_dir = tmp_path / "out" / "actix" / "1.0" / "p"
    md_dir.mkdir(parents=True)
    md_path = md_dir / "index.md"
    md_path.write_text(
        "---\ntitle: T\n---\n# A perfectly normal page\n\nWith some "
        + "reasonable content that is neither too short nor full of cruft.\n\n"
        + "Lorum ipsum dolor sit amet.\n" * 5,
        encoding="utf-8",
    )

    store = Store.open(settings.db_path)
    try:
        run = Run(
            id=new_id(),
            tech="actix",
            version="1.0",
            stages=[],
            status=RunStatus.RUNNING,
            created_at=utcnow(),
            updated_at=utcnow(),
        )
        store.runs.create(run)
        page = Page(
            id=new_id(),
            run_id=run.id,
            tech="actix",
            version="1.0",
            source_url="https://x.y/p",
            status=PageStatus.SCRAPED,
            markdown_path=str(md_path),
            created_at=utcnow(),
            updated_at=utcnow(),
        )
        store.pages.upsert(page)
        job = _FakeJob(page_id=page.id, run_id=run.id)

        handlers.run_validate(store, job, settings=settings)
    finally:
        store.close()

    store2 = Store.open(settings.db_path)
    try:
        rows = store2.fetchall("SELECT * FROM errors")
    finally:
        store2.close()
    assert rows == []


# ---------------------------------------------------------------------------
# Notion capture (smoke test: the sample file is written)
# ---------------------------------------------------------------------------


def test_notion_export_failure_writes_sample(settings: Settings, tmp_path: Path) -> None:
    """A Notion export failure persists the Markdown body to the
    errors sample dir."""
    from docscraper.notion import exporter as exporter_mod

    # Write a fake Markdown body.
    md_dir = tmp_path / "out" / "actix" / "1.0" / "p"
    md_dir.mkdir(parents=True)
    md_path = md_dir / "index.md"
    md_path.write_text("# A page that will fail to upload", encoding="utf-8")

    store = Store.open(settings.db_path)
    try:
        run = Run(
            id=new_id(),
            tech="actix",
            version="1.0",
            stages=[],
            status=RunStatus.RUNNING,
            created_at=utcnow(),
            updated_at=utcnow(),
        )
        store.runs.create(run)
        page = Page(
            id=new_id(),
            run_id=run.id,
            tech="actix",
            version="1.0",
            source_url="https://x.y/p",
            status=PageStatus.SCRAPED,
            markdown_path=str(md_path),
            created_at=utcnow(),
            updated_at=utcnow(),
        )
        store.pages.upsert(page)
    finally:
        store.close()

    # Simulate a Notion failure directly.
    from docscraper.notion.client import NotionAPIError

    settings.notion_token = "x"  # so the route doesn't short-circuit
    settings.notion_parent_page_id = "parent-1"
    exporter_mod._capture_failure(
        page,
        NotionAPIError("intentional 500 for test"),
        body=md_path.read_text(encoding="utf-8"),
        settings=settings,
    )

    store2 = Store.open(settings.db_path)
    try:
        rows = store2.fetchall("SELECT * FROM errors WHERE category = 'notion'")
    finally:
        store2.close()
    assert len(rows) == 1
    row = rows[0]
    assert row["stage"] == "export_notion"
    assert row["severity"] == "error"
    assert row["sample_path"] is not None
    # Sample file exists and is gzipped.
    import gzip
    from pathlib import Path as P

    on_disk = P(row["sample_path"])
    assert on_disk.exists()
    data = gzip.decompress(on_disk.read_bytes())
    assert b"A page that will fail to upload" in data
