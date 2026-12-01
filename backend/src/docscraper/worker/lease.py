"""Lease renewal for long-running jobs.

A handler can run for longer than ``lease_seconds`` (HTTP retries, a
large conversion, a Notion batch). Without renewal another worker's
``reap_expired`` loop re-queues the job while it is still running, so a
second worker executes it in parallel: duplicated network work, doubled
events and, for exports, duplicated side effects.

:class:`LeaseKeeper` runs a daemon thread that extends the lease while
the handler executes. It opens its own :class:`~docscraper.store.connection.Store`
inside the thread (SQLite connections are not shareable across threads)
and stops as soon as the job is no longer owned by the worker.
"""

from __future__ import annotations

import threading
from pathlib import Path
from types import TracebackType

from docscraper.store.connection import Store


class LeaseKeeper:
    """Context manager that periodically renews a job's lease."""

    def __init__(
        self,
        db_path: str | Path,
        job_id: str,
        worker_id: str,
        lease_seconds: int,
        *,
        interval_seconds: float | None = None,
    ) -> None:
        self._db_path = Path(db_path)
        self._job_id = job_id
        self._worker_id = worker_id
        self._lease_seconds = max(1, int(lease_seconds))
        self._interval = (
            max(0.05, float(interval_seconds))
            if interval_seconds is not None
            else max(0.1, self._lease_seconds / 3)
        )
        self._stop = threading.Event()
        self._thread = threading.Thread(
            target=self._run,
            name=f"lease-{job_id[:8]}",
            daemon=True,
        )

    def __enter__(self) -> LeaseKeeper:
        self._thread.start()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self._stop.set()
        self._thread.join(timeout=2.0)

    def _run(self) -> None:
        interval = self._interval
        store: Store | None = None
        try:
            while not self._stop.wait(interval):
                if store is None:
                    store = Store.open(self._db_path)
                try:
                    renewed = store.queue.heartbeat(
                        self._job_id, self._worker_id, self._lease_seconds
                    )
                except Exception:  # pragma: no cover - transient DB contention
                    continue
                if not renewed:
                    # The job was completed, reaped or claimed by another
                    # worker; there is nothing left to renew.
                    return
        finally:
            if store is not None:
                store.close()


__all__ = ["LeaseKeeper"]
