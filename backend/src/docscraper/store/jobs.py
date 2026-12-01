"""Persistence for the ``Job`` aggregate plus the persistent queue.

The queue is implemented in SQL on top of the ``jobs`` table. All
operations that mutate job state take a ``claimed_by`` token so the
caller (a worker) can only act on jobs it currently owns.

Concurrency contract:

* ``claim_next`` uses ``BEGIN IMMEDIATE`` so the write lock is held for
  the entire claim transaction; only one worker at a time across all
  processes can be inside the claim SQL.
* ``heartbeat`` is a single ``UPDATE`` keyed on ``(id, claimed_by)``
  with the new ``lease_expires_at``; if the worker lost the lease the
  call returns ``False``.
* ``complete`` is idempotent for the owning worker; a no-op if the
  caller is not the current owner.
* ``fail`` either re-queues the job (until ``max_attempts`` is reached)
  or moves it to ``dead_letter``.
* ``reap_expired`` is the recovery valve: jobs whose lease has expired
  are pushed back to ``queued`` so other workers can claim them.
"""

from __future__ import annotations

import contextlib
import sqlite3
from collections.abc import Iterable
from datetime import datetime, timedelta

from docscraper.core.errors import NotFoundError
from docscraper.core.models import (
    Event,
    EventLevel,
    EventType,
    Job,
    JobStatus,
    new_id,
    utcnow,
)
from docscraper.store.connection import Store
from docscraper.store.row_mapping import dumps_json, loads_json, model_to_row, row_to_model


def _row_to_job(row: sqlite3.Row) -> Job:
    data = dict(row)
    if "payload" in data:
        data["payload"] = loads_json(data["payload"]) or {}
    return row_to_model(data, Job)


_COLUMNS: tuple[str, ...] = (
    "id",
    "run_id",
    "kind",
    "payload",
    "status",
    "attempts",
    "max_attempts",
    "claimed_by",
    "lease_expires_at",
    "created_at",
    "started_at",
    "finished_at",
    "error_id",
    "last_error",
)


class JobRepository:
    def __init__(self, store: Store) -> None:
        self._store = store

    def _to_row(self, job: Job) -> dict[str, object]:
        row = model_to_row(job)
        row["payload"] = dumps_json(job.payload)
        return row

    def enqueue(self, job: Job) -> Job:
        row = self._to_row(job)
        placeholders = ", ".join(["?"] * len(_COLUMNS))
        sql = f"INSERT INTO jobs ({', '.join(_COLUMNS)}) VALUES ({placeholders})"
        params = tuple(row.get(c) for c in _COLUMNS)
        self._store.execute(sql, params)
        return job

    def bulk_enqueue(self, jobs: Iterable[Job]) -> int:
        rows = [self._to_row(j) for j in jobs]
        if not rows:
            return 0
        placeholders = ", ".join(["?"] * len(_COLUMNS))
        sql = f"INSERT INTO jobs ({', '.join(_COLUMNS)}) VALUES ({placeholders})"
        params_list = [tuple(row.get(c) for c in _COLUMNS) for row in rows]
        with self._store.transaction():
            cursor = self._store.executemany(sql, params_list)
        return cursor.rowcount

    def get(self, job_id: str) -> Job:
        row = self._store.fetchone("SELECT * FROM jobs WHERE id = ?", (job_id,))
        if row is None:
            raise NotFoundError(f"job {job_id!r} not found", context={"job_id": job_id})
        return _row_to_job(row)

    def find_by_id(self, job_id: str) -> Job | None:
        row = self._store.fetchone("SELECT * FROM jobs WHERE id = ?", (job_id,))
        return _row_to_job(row) if row is not None else None

    def list_for_run(self, run_id: str, *, status: JobStatus | None = None) -> list[Job]:
        if status is None:
            rows = self._store.fetchall(
                "SELECT * FROM jobs WHERE run_id = ? ORDER BY created_at, id",
                (run_id,),
            )
        else:
            rows = self._store.fetchall(
                "SELECT * FROM jobs WHERE run_id = ? AND status = ? ORDER BY created_at, id",
                (run_id, status.value),
            )
        return [_row_to_job(r) for r in rows]

    def mark_status(
        self,
        job_id: str,
        status: JobStatus,
        *,
        last_error: str | None = None,
        error_id: str | None = None,
    ) -> Job:
        assignments = ["status = ?"]
        params: list[object] = [status.value]
        if last_error is not None:
            assignments.append("last_error = ?")
            params.append(last_error)
        if error_id is not None:
            assignments.append("error_id = ?")
            params.append(error_id)
        sql = f"UPDATE jobs SET {', '.join(assignments)} WHERE id = ?"
        params.append(job_id)
        cursor = self._store.execute(sql, tuple(params))
        if cursor.rowcount == 0:
            raise NotFoundError(f"job {job_id!r} not found", context={"job_id": job_id})
        return self.get(job_id)

    def pending_count(self) -> int:
        row = self._store.fetchone("SELECT COUNT(*) AS c FROM jobs WHERE status = 'queued'")
        return int(row["c"]) if row else 0

    def cancel_for_run(self, run_id: str) -> int:
        """Cancel all non-terminal jobs belonging to ``run_id``."""
        now_iso = utcnow().isoformat()
        cursor = self._store.execute(
            "UPDATE jobs SET status = 'cancelled', finished_at = ?, lease_expires_at = NULL "
            "WHERE run_id = ? AND status NOT IN ('succeeded', 'failed', 'dead_letter', 'cancelled')",
            (now_iso, run_id),
        )
        return cursor.rowcount


class Queue:
    """Persistent job queue built on the ``jobs`` table."""

    def __init__(self, store: Store) -> None:
        self._store = store

    def claim_next(self, worker_id: str, lease_seconds: int = 30) -> Job | None:
        """Atomically claim the next available job for ``worker_id``.

        Returns ``None`` if no job is available.
        """
        now = utcnow()
        lease_until = (now + timedelta(seconds=lease_seconds)).isoformat()
        now_iso = now.isoformat()
        sql = (
            "UPDATE jobs "
            "   SET status = 'running', "
            "       claimed_by = ?, "
            "       lease_expires_at = ?, "
            "       started_at = COALESCE(started_at, ?), "
            "       attempts = attempts + 1 "
            " WHERE id = ("
            "       SELECT j.id FROM jobs j "
            "        LEFT JOIN runs r ON j.run_id = r.id "
            "        WHERE (j.status = 'queued' "
            "           OR (j.status = 'running' AND j.lease_expires_at < ?)) "
            "          AND (r.status IS NULL OR r.status NOT IN ('cancelled', 'failed', 'succeeded')) "
            "        ORDER BY j.created_at, j.id "
            "        LIMIT 1"
            "   ) "
            "RETURNING *"
        )
        with self._store.transaction():
            result = self._store.execute(sql, (worker_id, lease_until, now_iso, now_iso))
            row = result.fetchone()
        return _row_to_job(row) if row is not None else None

    def heartbeat(self, job_id: str, worker_id: str, lease_seconds: int = 30) -> bool:
        """Extend the lease of a job currently owned by ``worker_id``."""
        lease_until = (utcnow() + timedelta(seconds=lease_seconds)).isoformat()
        cursor = self._store.execute(
            "UPDATE jobs SET lease_expires_at = ? "
            "WHERE id = ? AND claimed_by = ? AND status = 'running'",
            (lease_until, job_id, worker_id),
        )
        return cursor.rowcount > 0

    def complete(self, job_id: str, worker_id: str) -> bool:
        """Mark the job succeeded. Returns True if the call took effect.

        The ``claimed_by`` field is preserved on success for audit (it
        records which worker handled the job). Only the lease is
        released.
        """
        cursor = self._store.execute(
            "UPDATE jobs SET status = 'succeeded', "
            "finished_at = ?, lease_expires_at = NULL "
            "WHERE id = ? AND claimed_by = ? AND status = 'running'",
            (utcnow().isoformat(), job_id, worker_id),
        )
        return cursor.rowcount > 0

    def fail(
        self,
        job_id: str,
        worker_id: str,
        error: str,
        *,
        error_id: str | None = None,
    ) -> JobStatus:
        """Mark a job failed. Re-queues it if attempts remain, else dead-letter.

        A job that is no longer ``running`` (for example one that
        ``runs.cancel`` marked ``cancelled`` while the handler was still
        executing) is left untouched: failing it would resurrect it
        inside a run that is already terminal.
        """
        cursor = self._store.execute(
            "SELECT * FROM jobs WHERE id = ? AND claimed_by = ?",
            (job_id, worker_id),
        )
        row = cursor.fetchone()
        if row is None:
            raise NotFoundError(
                f"job {job_id!r} not owned by {worker_id!r}",
                context={"job_id": job_id, "worker_id": worker_id},
            )
        job = _row_to_job(row)
        if job.status is not JobStatus.RUNNING:
            return job.status
        next_attempt = job.attempts  # claim_next already incremented
        if next_attempt < job.max_attempts:
            updated = self._store.execute(
                "UPDATE jobs SET status = 'queued', "
                "claimed_by = NULL, lease_expires_at = NULL, last_error = ?, "
                "error_id = COALESCE(?, error_id) "
                "WHERE id = ? AND status = 'running'",
                (error, error_id, job_id),
            )
            if updated.rowcount == 0:
                return self._store.jobs.get(job_id).status
            return JobStatus.QUEUED
        updated = self._store.execute(
            "UPDATE jobs SET status = 'dead_letter', "
            "finished_at = ?, lease_expires_at = NULL, last_error = ?, "
            "error_id = COALESCE(?, error_id) "
            "WHERE id = ? AND status = 'running'",
            (utcnow().isoformat(), error, error_id, job_id),
        )
        if updated.rowcount == 0:
            return self._store.jobs.get(job_id).status
        return JobStatus.DEAD_LETTER

    def reap_expired(self, now: datetime | None = None) -> list[tuple[str, str | None]]:
        """Push expired-lease jobs back to ``queued``. Returns ``(job_id, run_id)`` pairs."""
        now = now or utcnow()
        now_iso = now.isoformat()
        with self._store.transaction():
            rows = self._store.fetchall(
                "SELECT id, run_id FROM jobs WHERE status = 'running' AND lease_expires_at < ?",
                (now_iso,),
            )
            ids = [r["id"] for r in rows]
            if ids:
                placeholders = ", ".join(["?"] * len(ids))
                self._store.execute(
                    f"UPDATE jobs SET status = 'queued', claimed_by = NULL, "
                    f"lease_expires_at = NULL WHERE id IN ({placeholders})",
                    tuple(ids),
                )
        # Emit a JOB_RETRY event for each.
        for r in rows:
            with contextlib.suppress(Exception):
                self._store.events.append(_make_retry_event(r["id"], r["run_id"], now))
        return [(r["id"], r["run_id"]) for r in rows]

    def pending_count(self) -> int:
        return self._store.jobs.pending_count()


def _make_retry_event(job_id: str, run_id: str | None, now: datetime) -> Event:
    return Event(
        id=new_id(),
        run_id=run_id,
        job_id=job_id,
        ts=now,
        level=EventLevel.WARNING,
        type=EventType.JOB_RETRY,
        message="lease expired; job re-queued",
        context={"reason": "lease_expired"},
    )


__all__ = ["JobRepository", "Queue"]
