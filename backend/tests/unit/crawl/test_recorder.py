"""Crawls are recorded as runs so history, monitor and exports see them."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from docscraper.core.models import PageStatus, RunStatus
from docscraper.core.progress import calculate_run_progress
from docscraper.crawl.recorder import (
    CRAWL_VERSION,
    CrawlRecorder,
    PageOutcome,
    crawl_info,
    reconcile_crawls,
)
from docscraper.store import Store
from docscraper.store._dispatch import reconcile_running_runs

SEED = "https://docs.example.com/guide"
URLS = [SEED, f"{SEED}/a", f"{SEED}/b"]


@pytest.fixture
def store(tmp_path: Path) -> Store:
    return Store.open(tmp_path / "store.sqlite")


def _start(tmp_path: Path, urls: list[str] | None = None) -> CrawlRecorder:
    recorder = CrawlRecorder.start(
        tmp_path / "store.sqlite",
        tech="example",
        seed_url=SEED,
        root_dir=tmp_path / "out" / "example",
        urls=URLS if urls is None else urls,
    )
    assert recorder is not None
    return recorder


def test_progress_and_final_state(tmp_path: Path, store: Store) -> None:
    rec = _start(tmp_path)
    rec.page_done(PageOutcome(url=URLS[0], ok=True, target_file="index.md", title="Guide"))
    progress = calculate_run_progress(store, rec.run_id)
    assert (progress.status, progress.progress.total_pages, progress.counts.pending) == (
        "running",
        3,
        2,
    )
    rec.page_done(PageOutcome(url=URLS[1], ok=False, error="HTTP 404"))
    rec.page_done(PageOutcome(url=URLS[2], ok=True, target_file="b.md"))
    rec.finish(duplicates=[(URLS[2], URLS[0])])

    run = store.runs.get(rec.run_id)
    assert run.version == CRAWL_VERSION
    assert run.status is RunStatus.FAILED
    assert run.counters == {"total": 3, "ok": 1, "failed": 1, "duplicates": 1}
    pages = {str(p.source_url): p for p in store.pages.list_for_run(rec.run_id)}
    assert pages[URLS[0]].markdown_path == str(tmp_path / "out" / "example" / "index.md")
    assert pages[URLS[0]].title == "Guide"
    assert pages[URLS[1]].status is PageStatus.FAILED
    assert pages[URLS[1]].error == "HTTP 404"
    assert pages[URLS[2]].status is PageStatus.DUPLICATE
    assert pages[URLS[2]].markdown_path is None


def test_success_when_nothing_failed(tmp_path: Path, store: Store) -> None:
    rec = _start(tmp_path, [SEED])
    rec.page_done(PageOutcome(url=SEED, ok=True, target_file="index.md"))
    rec.finish()
    assert store.runs.get(rec.run_id).status is RunStatus.SUCCEEDED


def test_pages_unknown_upfront_are_added(tmp_path: Path, store: Store) -> None:
    rec = _start(tmp_path, [])
    rec.page_done(PageOutcome(url=URLS[1], ok=True, target_file="a.md"))
    assert len(store.pages.list_for_run(rec.run_id)) == 1


def test_second_crawl_takes_over_the_files(tmp_path: Path, store: Store) -> None:
    for _ in range(2):
        rec = _start(tmp_path, [SEED])
        rec.page_done(PageOutcome(url=SEED, ok=True, target_file="index.md"))
        rec.finish()
    pages = store.pages.list_for_tech_version("example", CRAWL_VERSION)
    assert [p.run_id for p in pages if p.markdown_path] == [rec.run_id]


def test_cancel_from_another_process(tmp_path: Path, store: Store) -> None:
    rec = _start(tmp_path)
    assert rec.is_cancelled() is False
    store.runs.cancel(rec.run_id)
    assert rec.is_cancelled() is True
    rec.finish()
    assert store.runs.get(rec.run_id).status is RunStatus.CANCELLED


def test_info_round_trip_with_awkward_seed(tmp_path: Path, store: Store) -> None:
    seed = "https://docs.example.com/a;pid=9?x=1;y"
    rec = CrawlRecorder.start(
        tmp_path / "store.sqlite", tech="t", seed_url=seed, root_dir=tmp_path / "o", urls=[]
    )
    assert rec is not None
    info = crawl_info(store.runs.get(rec.run_id))
    assert info is not None
    assert (info.seed_url, info.root_dir, info.pid) == (seed, tmp_path / "o", os.getpid())


def test_killed_crawl_does_not_stay_running(
    tmp_path: Path, store: Store, monkeypatch: pytest.MonkeyPatch
) -> None:
    rec = _start(tmp_path)
    assert reconcile_crawls(store) == 0
    monkeypatch.setattr("docscraper.crawl.recorder.pid_alive", lambda pid: False)
    assert reconcile_crawls(store) == 1
    assert store.runs.get(rec.run_id).status is RunStatus.CANCELLED


def test_worker_reconciliation_ignores_crawls(tmp_path: Path, store: Store) -> None:
    rec = _start(tmp_path, [])
    reconcile_running_runs(store)
    assert store.runs.get(rec.run_id).status is RunStatus.RUNNING
    assert store.jobs.list_for_run(rec.run_id) == []


def test_unusable_database_does_not_break_the_crawl(tmp_path: Path) -> None:
    blocker = tmp_path / "file"
    blocker.write_text("x")
    assert (
        CrawlRecorder.start(
            blocker / "store.sqlite", tech="t", seed_url=SEED, root_dir=tmp_path, urls=[]
        )
        is None
    )
