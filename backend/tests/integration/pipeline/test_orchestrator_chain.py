"""End-to-end test for the orchestrator's chain behavior (Fase 35).

This test runs the orchestrator and worker in-process with a
mocked discoverer so the test stays hermetic (no network, no
Playwright). The chain is:

* run created via :func:`enqueue_run` → 1 DISCOVER job
* worker claims DISCOVER → discover handler runs the mock
  discoverer → upserts 2 Page rows → enqueues FETCH_PAGE per page
* worker claims FETCH_PAGE → fetch handler runs (mocked HTTP) →
  page is SCRAPED → enqueues CONVERT_PAGE
* worker claims CONVERT_PAGE → convert handler writes MD → enqueues
  VALIDATE_PAGE (if the run's stages include ``validate``)
* worker claims VALIDATE_PAGE → validate handler writes
  ``quality_results``
"""

from __future__ import annotations

import sqlite3
import tempfile
from datetime import UTC, datetime
from pathlib import Path
from unittest.mock import patch

import pytest

from docscraper.core.config import load_settings
from docscraper.core.models import (
    EventLevel,
    EventType,
    JobKind,
    JobStatus,
    Page,
    PageStatus,
    Run,
    RunStage,
    RunStatus,
    new_id,
    utcnow,
)
from docscraper.http.client import FetchResult
from docscraper.pipeline import (
    enqueue_run,
    enqueue_stage_batch,
)
from docscraper.store import Store
from docscraper.store.migrations import MigrationRunner


def _seed_db(tmp_path: Path) -> Path:
    db = tmp_path / "store.sqlite"
    conn = sqlite3.connect(str(db))
    try:
        MigrationRunner(conn).apply()
    finally:
        conn.close()
    return db


def _make_run(store: Store, *, stages: list[RunStage]) -> Run:
    now = utcnow()
    run = Run(
        id=new_id(),
        tech="foo",
        version="1.0",
        stages=stages,
        force=False,
        limit=None,
        status=RunStatus.QUEUED,
        created_at=now,
        updated_at=now,
    )
    store.runs.create(run)
    return run


def test_full_chain_in_process(tmp_path: Path) -> None:
    import asyncio

    asyncio.run(_test_chain(tmp_path))


async def _test_chain(tmp_path: Path) -> None:
    import asyncio

    from docscraper.worker.runner import WorkerConfig, WorkerRunner

    db = _seed_db(tmp_path)
    out = tmp_path / "out"
    out.mkdir()
    load_settings(db_path=db, output_dir=out, data_dir=tmp_path / "data")
    store = Store.open(db)
    try:
        # Skip the EXPORT stage: it requires a Notion token and is
        # covered by the existing unit tests for ``run_export_notion``.
        stages = [s for s in RunStage if s is not RunStage.EXPORT]
        run = _make_run(store, stages=stages)
        enqueue_run(store, run)
    finally:
        store.close()

    # Monkey-patch the discoverer to return 2 deterministic URLs.
    from docscraper.discover.types import DiscoveredUrl, DiscovererResult

    def _fake_discover_sync(store, *, run, settings=None):
        pages: list[Page] = []
        now = utcnow()
        for order, url in enumerate(
            [
                "https://example.com/a/",
                "https://example.com/b/",
            ]
        ):
            existing = store.pages.find_by_natural_key(run.tech, run.version, url, run_id=run.id)
            if existing is not None:
                pages.append(existing)
                continue
            page = Page(
                id=new_id(),
                tech=run.tech,
                version=run.version,
                source_url=url,  # type: ignore[arg-type]
                status=PageStatus.PENDING,
                run_id=run.id,
                order=order,
                created_at=now,
                updated_at=now,
            )
            pages.append(store.pages.upsert(page))
        return pages

    # Monkey-patch the HTTP fetch to return a simple HTML body.
    html_a = (
        "<html><head><title>A</title></head><body>"
        "<nav>nav-a</nav><main><h1>A</h1>"
        "<p>Lorem ipsum dolor sit amet, consectetur adipiscing elit. "
        * 10
        + "</p></main><footer>footer-a</footer></body></html>"
    )
    html_b = html_a.replace("A", "B").replace("a", "b")

    def _fake_fetch(url, headers=None):  # type: ignore[no-untyped-def]
        if url is None:
            url = "https://example.com/a/"
        body = html_a if url.endswith("/a/") else html_b
        return FetchResult(
            status=200,
            url=url,
            final_url=url,
            body=body.encode("utf-8"),
            etag=None,
            last_modified=None,
            content_type="text/html",
            content_encoding=None,
            duration_ms=1.0,
            from_cache=False,
            attempts=1,
            bytes_downloaded=len(body),
        )

    def _make_fake_http_cls() -> type:
        class _FakeHttpClient:
            def __init__(self, *args, **kwargs) -> None:
                pass

            @classmethod
            def from_settings(cls, settings, *, client=None):  # type: ignore[no-untyped-def]
                return cls()

            def fetch_sync(self, url, headers=None):  # type: ignore[no-untyped-def]
                return _fake_fetch(url, headers)

            async def aclose(self) -> None:
                return None

        return _FakeHttpClient

    with (
        patch("docscraper.pipeline.discover_sync", _fake_discover_sync),
        patch("docscraper.worker.handlers.HttpClient", _make_fake_http_cls()),
    ):
        config = WorkerConfig(
            db_path=db,
            worker_id="w-chain",
            concurrency=1,
            lease_seconds=10,
            max_jobs=None,
            use_process_pool=False,
            poll_interval_seconds=0.05,
        )
        runner = WorkerRunner(config)

        async def _stop_after(seconds: float) -> None:
            await asyncio.sleep(seconds)
            runner.stop()

        # At most: 1 DISCOVER + 2 FETCH + 2 CONVERT + 2 VALIDATE + 1 LINK_CHECK = 8 jobs
        await asyncio.gather(runner.run(), _stop_after(25.0))
        print("chain test: runner stats:", runner.stats)
        # Dump job statuses for diagnostics.
        store_dbg = Store.open(db)
        try:
            jobs = store_dbg.fetchall(
                "SELECT id, kind, status, last_error FROM jobs ORDER BY created_at"
            )
            for j in jobs:
                print("  job:", dict(j))
        finally:
            store_dbg.close()

    store = Store.open(db)
    try:
        pages = store.pages.list_for_run(run.id)
        assert len(pages) == 2
        for p in pages:
            assert p.status is PageStatus.SCRAPED, p.source_url
            assert p.file_path is not None
            assert p.markdown_path is not None
            assert Path(p.markdown_path).exists()
        # Quality results were written for both pages.
        qr = store.fetchall("SELECT page_id FROM quality_results WHERE run_id = ?", (run.id,))
        assert len(qr) == 2
        # Run reached a terminal state (succeeded because all jobs
        # were either ok or skipped).
        run_after = store.runs.get(run.id)
        assert run_after.status is RunStatus.SUCCEEDED
        print("runner stats:", runner.stats)
    finally:
        store.close()
