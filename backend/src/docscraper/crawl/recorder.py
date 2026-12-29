"""Record site crawls as runs in the persistent store.

``crawl-links`` fetches pages directly instead of going through the job
queue. Recording the crawl as a run (plus one page row per URL) is what
makes it visible to ``list``, ``top``, ``cancel``, the exporters and the
TUI. Recording is best effort: a broken database never stops a crawl.
"""

from __future__ import annotations

import asyncio
import contextlib
import logging
import os
from collections.abc import Coroutine, Iterable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from docscraper.core.models import Page, PageStatus, Run, RunStage, RunStatus, new_id, utcnow
from docscraper.store import Store

logger = logging.getLogger("docscraper.crawl.recorder")

CRAWL_VERSION = "crawl"
RUN_IDS_FILE_ENV = "DOCSCRAPER_RUN_IDS_FILE"

_PREFIX = "source_type=crawl;"


@dataclass(frozen=True)
class PageOutcome:
    """Result of one crawled page."""

    url: str
    ok: bool
    target_file: str | None = None
    title: str | None = None
    error: str | None = None


@dataclass(frozen=True)
class CrawlInfo:
    """Crawl details kept in ``Run.config_ref``."""

    seed_url: str
    root_dir: Path
    pid: int

    @property
    def log_path(self) -> Path:
        return self.root_dir / "crawl.log"


def crawl_info(run: Run) -> CrawlInfo | None:
    """Parse the crawl details of ``run``; ``None`` if it is not a crawl."""
    ref = run.config_ref or ""
    if not ref.startswith(_PREFIX):
        return None
    head, _, seed = ref.removeprefix(_PREFIX).partition(";name=")
    pid, _, root = head.partition(";root=")
    try:
        return CrawlInfo(seed_url=seed, root_dir=Path(root), pid=int(pid.removeprefix("pid=")))
    except ValueError:
        return None


def announce_run(run_id: str) -> None:
    """Tell the parent process (the TUI) which run this command created."""
    target = os.environ.get(RUN_IDS_FILE_ENV)
    if not target:
        return
    with contextlib.suppress(OSError), open(target, "a", encoding="utf-8") as handle:
        handle.write(run_id + "\n")


def pid_alive(pid: int) -> bool:
    """Return whether a process with ``pid`` exists on this machine."""
    if os.name == "nt":  # pragma: no cover - ``os.kill(pid, 0)`` would kill it
        return True
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except OSError:
        return True
    return True


def reconcile_crawls(store: Store) -> int:
    """Mark crawls whose process died without finishing as cancelled."""
    fixed = 0
    for run in store.runs.list(status=RunStatus.RUNNING, limit=1000):
        info = crawl_info(run)
        if info is not None and not pid_alive(info.pid):
            store.runs.cancel(run.id)
            fixed += 1
    return fixed


class CrawlRecorder:
    """Writes the life of one crawl to the store."""

    def __init__(self, store: Store, run: Run, root_dir: Path) -> None:
        self._store = store
        self._run = run
        self._root_dir = root_dir
        self._pages: dict[str, Page] = {}

    @property
    def run_id(self) -> str:
        return self._run.id

    @classmethod
    def start(
        cls,
        db_path: Path,
        *,
        tech: str,
        seed_url: str,
        root_dir: Path,
        urls: Iterable[str],
        limit: int | None = None,
    ) -> CrawlRecorder | None:
        """Create the run and its pending pages; ``None`` if the store fails."""
        now = utcnow()
        root_dir = root_dir.absolute()
        try:
            store = Store.open(db_path)
            run = store.runs.create(
                Run(
                    id=new_id(),
                    tech=tech,
                    version=CRAWL_VERSION,
                    stages=[RunStage.DISCOVER, RunStage.FETCH, RunStage.CONVERT],
                    limit=limit,
                    status=RunStatus.RUNNING,
                    config_ref=f"{_PREFIX}pid={os.getpid()};root={root_dir};name={seed_url}",
                    created_at=now,
                    updated_at=now,
                )
            )
            store.runs.update_status(run.id, RunStatus.RUNNING, started_at=now.isoformat())
            recorder = cls(store, run, root_dir)
            for url in urls:
                recorder._page(url)
            store.pages.bulk_upsert(recorder._pages.values())
        except Exception as exc:
            logger.warning("crawl will not appear in the run history: %s", exc)
            return None
        announce_run(run.id)
        return recorder

    def _page(self, url: str) -> Page:
        page = self._pages.get(url)
        if page is None:
            now = utcnow()
            page = Page(
                id=new_id(),
                tech=self._run.tech,
                version=self._run.version,
                source_url=url,  # type: ignore[arg-type]
                run_id=self._run.id,
                order=len(self._pages),
                created_at=now,
                updated_at=now,
            )
            self._pages[url] = page
        return page

    def page_done(self, outcome: PageOutcome) -> None:
        """Persist the result of one page."""
        try:
            page = self._page(outcome.url)
            page.status = PageStatus.SCRAPED if outcome.ok else PageStatus.FAILED
            page.error = outcome.error
            page.updated_at = utcnow()
            if outcome.title:
                page.title = outcome.title
            if outcome.ok and outcome.target_file:
                page.markdown_path = str(self._root_dir / outcome.target_file)
                page.scraped_at = page.updated_at
                # Re-crawling overwrites the file, so it now belongs to this
                # run; otherwise every export would contain it twice.
                self._store.execute(
                    "UPDATE pages SET markdown_path = NULL WHERE markdown_path = ? AND run_id != ?",
                    (page.markdown_path, self._run.id),
                )
            self._store.pages.upsert(page)
        except Exception as exc:
            logger.warning("cannot record page %s: %s", outcome.url, exc)

    def is_cancelled(self) -> bool:
        """Return whether someone cancelled this run in the store."""
        try:
            run = self._store.runs.find_by_id(self._run.id)
        except Exception:
            return False
        return run is not None and run.status is RunStatus.CANCELLED

    def finish(self, *, duplicates: Iterable[tuple[str, str]] = ()) -> None:
        """Close the run. ``duplicates`` are ``(url, canonical)`` pairs."""
        try:
            for url, canonical in duplicates:
                page = self._pages.get(url)
                if page is not None:
                    twin = self._pages.get(canonical)
                    self._store.pages.mark_duplicate(page.id, twin.id if twin else canonical)
                    page.status = PageStatus.DUPLICATE
            states = [p.status for p in self._pages.values()]
            counters = {
                "total": len(states),
                "ok": states.count(PageStatus.SCRAPED),
                "failed": states.count(PageStatus.FAILED),
                "duplicates": states.count(PageStatus.DUPLICATE),
            }
            ok = counters["ok"] > 0 and counters["failed"] == 0
            self._store.runs.update_status(
                self._run.id,
                RunStatus.SUCCEEDED if ok else RunStatus.FAILED,
                finished_at=utcnow().isoformat(),
                counters=counters,
            )
        except Exception as exc:
            logger.warning("cannot close run %s: %s", self._run.id, exc)
        finally:
            self._store.close()

    def cancel(self) -> None:
        """Close the run as cancelled."""
        try:
            if not self.is_cancelled():
                self._store.runs.cancel(self._run.id)
        except Exception as exc:
            logger.warning("cannot cancel run %s: %s", self._run.id, exc)
        finally:
            self._store.close()


class CrawlCancelled(Exception):
    """The run was cancelled from another process (``cancel``, API or TUI)."""


def run_recorded[T](recorder: CrawlRecorder | None, crawl: Coroutine[Any, Any, T]) -> T:
    """Run ``crawl`` to completion, stopping early if its run gets cancelled.

    Any interruption (cancellation, Ctrl+C, crash) closes the run, so it
    never stays "running" in the history.
    """
    if recorder is None:
        return asyncio.run(crawl)

    async def _supervise() -> T:
        task = asyncio.ensure_future(crawl)
        try:
            while not task.done():
                await asyncio.wait({task}, timeout=0.5)
                if not task.done() and recorder.is_cancelled():
                    raise CrawlCancelled(recorder.run_id)
        finally:
            if not task.done():
                task.cancel()
                await asyncio.wait({task})
        return task.result()

    try:
        return asyncio.run(_supervise())
    except BaseException:
        recorder.cancel()
        raise


__all__ = [
    "CrawlCancelled",
    "CRAWL_VERSION",
    "RUN_IDS_FILE_ENV",
    "CrawlInfo",
    "CrawlRecorder",
    "PageOutcome",
    "announce_run",
    "crawl_info",
    "pid_alive",
    "reconcile_crawls",
    "run_recorded",
]
