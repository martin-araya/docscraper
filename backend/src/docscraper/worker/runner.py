"""Queue workers: asyncio I/O + ProcessPool CPU (Phase 17).

The :class:`WorkerRunner` orchestrates job claim, dispatch, and
lifecycle. It runs an ``asyncio`` event loop on the main process for
I/O-bound work (HTTP fetches) and a :class:`ProcessPoolExecutor`
for CPU-bound work (HTML → Markdown conversion).
"""

from __future__ import annotations

import asyncio
import contextlib
import os
import signal
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path

from docscraper.core import get_logger
from docscraper.core.models import Job
from docscraper.store.connection import Store
from docscraper.worker.lease import LeaseKeeper

logger = get_logger("worker.runner")


@dataclass
class WorkerConfig:
    """Configuration for :class:`WorkerRunner`."""

    db_path: Path
    worker_id: str
    concurrency: int = 2
    lease_seconds: int = 30
    max_jobs: int | None = None
    poll_interval_seconds: float = 0.5
    # If True (default), CPU-bound jobs run in a ProcessPoolExecutor
    # so the GIL doesn't block the asyncio loop. Set to False for
    # test environments where fork-based pools leak semaphores.
    use_process_pool: bool = True


@dataclass
class WorkerStats:
    """Counters for the worker run."""

    jobs_processed: int = 0
    jobs_failed: int = 0
    jobs_skipped: int = 0
    started_at: float = 0.0
    finished_at: float = 0.0

    @property
    def duration_s(self) -> float:
        return self.finished_at - self.started_at


class WorkerRunner:
    """Async worker loop that claims jobs and dispatches them.

    Usage::

        config = WorkerConfig(db_path=Path("store.sqlite"), worker_id="w1",
                              concurrency=2, lease_seconds=30)
        runner = WorkerRunner(config)
        asyncio.run(runner.run())
    """

    def __init__(self, config: WorkerConfig) -> None:
        self._config = config
        self._stop_event = asyncio.Event()
        self._stats = WorkerStats()

    def stop(self) -> None:
        self._stop_event.set()

    @property
    def stats(self) -> WorkerStats:
        return self._stats

    async def run(self) -> WorkerStats:
        self._stats = WorkerStats(started_at=time.monotonic())
        reconciled = await asyncio.to_thread(self._reconcile_once)
        if reconciled:
            logger.info("reconciled %d stale run(s)", reconciled)
        use_pool = self._config.use_process_pool and os.name != "nt"
        ctx: ProcessPoolExecutor | None = None
        if use_pool:
            ctx = ProcessPoolExecutor(max_workers=self._config.concurrency)
        try:
            while not self._stop_event.is_set():
                if (
                    self._config.max_jobs is not None
                    and self._total_processed() >= self._config.max_jobs
                ):
                    break
                await asyncio.to_thread(self._reap_once)
                job = await asyncio.to_thread(self._claim_once)
                if job is None:
                    with contextlib.suppress(TimeoutError):
                        await asyncio.wait_for(
                            self._stop_event.wait(),
                            timeout=self._config.poll_interval_seconds,
                        )
                    continue
                if ctx is not None and job.kind.value == "convert_page":
                    fut = ctx.submit(
                        _execute_in_subprocess,
                        self._config.db_path,
                        job,
                        self._config.lease_seconds,
                    )
                    pair = await asyncio.wrap_future(fut)
                else:
                    pair = await asyncio.to_thread(
                        _execute_in_subprocess,
                        self._config.db_path,
                        job,
                        self._config.lease_seconds,
                    )
                status, error = pair if pair is not None else ("failed", "no result")
                if status == "ok":
                    self._stats.jobs_processed += 1
                elif status == "skipped":
                    self._stats.jobs_skipped += 1
                else:
                    self._stats.jobs_failed += 1
                    if error:
                        logger.warning("job failed: %s", error)
        finally:
            if ctx is not None:
                ctx.shutdown(wait=True)
        self._stats.finished_at = time.monotonic()
        return self._stats

    def _total_processed(self) -> int:
        return self._stats.jobs_processed + self._stats.jobs_failed + self._stats.jobs_skipped

    # -- internals -----------------------------------------------------------

    def _reconcile_once(self) -> int:
        from docscraper.store._dispatch import reconcile_running_runs

        store = Store.open(self._config.db_path)
        try:
            return reconcile_running_runs(store)
        finally:
            store.close()

    def _reap_once(self) -> int:
        store = Store.open(self._config.db_path)
        try:
            expired = store.queue.reap_expired()
            return len(expired)
        finally:
            store.close()

    def _claim_once(self) -> Job | None:
        store = Store.open(self._config.db_path)
        try:
            return store.queue.claim_next(
                self._config.worker_id,
                lease_seconds=self._config.lease_seconds,
            )
        finally:
            store.close()


def _execute_in_subprocess(
    db_path: Path, job: Job, lease_seconds: int = 30
) -> tuple[str, str | None]:
    """Execute a job in the current process.

    Returns ``(status, error)`` where ``status`` is one of ``"ok"``,
    ``"skipped"``, ``"failed"``. The lease is renewed while the handler
    runs so a slow job is not reaped and executed twice.
    """
    from docscraper.store._dispatch import (
        execute_job,
        finalize_run_if_done,
        record_job_outcome,
    )
    from docscraper.store.connection import Store

    store = Store.open(db_path)
    worker_id = job.claimed_by or "unknown"
    try:
        with LeaseKeeper(db_path, job.id, worker_id, lease_seconds):
            try:
                status = execute_job(store, job)
            except Exception as exc:
                error = f"{type(exc).__name__}: {exc}"
                record_job_outcome(store, job, "failed", worker_id=worker_id, error=error)
                finalize_run_if_done(store, job.run_id)
                store.close()
                return "failed", error
            if status == "cancelled":
                from docscraper.core.models import JobStatus

                with contextlib.suppress(Exception):
                    store.jobs.mark_status(job.id, JobStatus.CANCELLED)
                store.close()
                return "cancelled", None
            record_job_outcome(store, job, status, worker_id=worker_id)
        finalize_run_if_done(store, job.run_id)
        store.close()
        return status, None
    except Exception:
        store.close()
        raise
    # Unreachable: the function returns inside the try block or
    # re-raises. The mypy analyzer does not see the `raise` as a
    # terminator, so we add an explicit return.
    return "ok", None  # unreachable but mypy wants a return


def run_with_stop_handlers(
    config: WorkerConfig,
    *,
    stop_signals: tuple[int, ...] = (signal.SIGINT, signal.SIGTERM),
) -> WorkerRunner:
    """Create a runner and wire ``stop_signals`` to ``runner.stop()``."""
    runner = WorkerRunner(config)
    if not stop_signals:
        return runner

    def _handle(signum: int, _frame: object) -> None:
        logger.info("received signal %d, stopping", signum)
        runner.stop()

    for sig in stop_signals:
        with contextlib.suppress(ValueError, OSError):  # pragma: no cover
            signal.signal(sig, _handle)
    return runner


__all__ = [
    "WorkerRunner",
    "WorkerConfig",
    "WorkerStats",
    "run_with_stop_handlers",
]
