"""Persistence for the ``Run`` aggregate.

The repository maps Pydantic v2 ``Run`` models to the ``runs`` table.
JSON columns (``stages``, ``counters``) are stored as compact JSON text
and rehydrated on read.

The natural key for idempotency is ``runs.idempotency_key`` (UNIQUE
partial index in the schema); ``create()`` raises
:class:`ConflictError` if a duplicate is presented.
"""

from __future__ import annotations

import contextlib
import logging
import sqlite3

from docscraper.core.errors import ConflictError, NotFoundError
from docscraper.core.models import EventLevel, EventType, Run, RunStage, RunStatus, utcnow
from docscraper.store.connection import Store
from docscraper.store.row_mapping import dumps_json, loads_json, model_to_row, row_to_model

logger = logging.getLogger(__name__)


def _row_to_run(row: sqlite3.Row) -> Run:
    data = dict(row)
    # JSON columns back to native types
    if "stages" in data:
        data["stages"] = [RunStage(s) for s in loads_json(data["stages"]) or []]
    if "counters" in data:
        data["counters"] = loads_json(data["counters"]) or {}
    # Pydantic field name from SQL column name
    if "order_idx" in data:
        data["order"] = data.pop("order_idx")
    if "limit_n" in data:
        data["limit"] = data.pop("limit_n")
    return row_to_model(data, Run)


class RunRepository:
    def __init__(self, store: Store) -> None:
        self._store = store

    def create(self, run: Run) -> Run:
        """Insert a new run. Raises :class:`ConflictError` on duplicate idempotency_key."""
        # Normalize the model to a row dict, then map to SQL column names.
        row = model_to_row(run)
        row["order_idx"] = row.pop("order", 0)
        row["limit_n"] = row.pop("limit", None)
        row["stages"] = dumps_json([s.value if hasattr(s, "value") else s for s in run.stages])
        row["counters"] = dumps_json(run.counters)
        row["force"] = 1 if run.force else 0
        if row.get("idempotency_key") is None:
            row.pop("idempotency_key", None)
        columns = [
            "id",
            "tech",
            "version",
            "stages",
            "force",
            "limit_n",
            "status",
            "started_at",
            "finished_at",
            "counters",
            "idempotency_key",
            "config_ref",
            "requested_by",
            "created_at",
            "updated_at",
        ]
        placeholders = ", ".join(["?"] * len(columns))
        sql = f"INSERT INTO runs ({', '.join(columns)}) VALUES ({placeholders})"
        params = tuple(row.get(c) for c in columns)
        try:
            self._store.execute(sql, params)
        except sqlite3.IntegrityError as exc:
            raise ConflictError(
                f"run with idempotency_key {run.idempotency_key!r} already exists",
                context={"idempotency_key": run.idempotency_key, "sqlite_error": str(exc)},
            ) from exc
        return run

    def get(self, run_id: str) -> Run:
        row = self._store.fetchone("SELECT * FROM runs WHERE id = ?", (run_id,))
        if row is None:
            raise NotFoundError(f"run {run_id!r} not found", context={"run_id": run_id})
        return _row_to_run(row)

    def find_by_id(self, run_id: str) -> Run | None:
        row = self._store.fetchone("SELECT * FROM runs WHERE id = ?", (run_id,))
        return _row_to_run(row) if row is not None else None

    def find_by_idempotency_key(self, key: str) -> Run | None:
        row = self._store.fetchone("SELECT * FROM runs WHERE idempotency_key = ?", (key,))
        return _row_to_run(row) if row is not None else None

    def list(
        self,
        *,
        tech: str | None = None,
        status: RunStatus | None = None,
        limit: int = 50,
        offset: int = 0,
        after: str | None = None,
    ) -> list[Run]:
        clauses: list[str] = []
        params: list[object] = []
        if tech is not None:
            clauses.append("tech = ?")
            params.append(tech)
        if status is not None:
            clauses.append("status = ?")
            params.append(status.value)
        # Keyset pagination: if ``after`` is provided, skip the row
        # with that id. Useful for the API which sends ``?after=...``.
        if after is not None:
            clauses.append("id != ?")
            params.append(after)
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        sql = f"SELECT * FROM runs {where} ORDER BY created_at DESC LIMIT ? OFFSET ?"
        params.extend([limit, offset])
        rows = self._store.fetchall(sql, tuple(params))
        return [_row_to_run(r) for r in rows]

    def update_status(
        self,
        run_id: str,
        status: RunStatus,
        *,
        started_at: str | None = None,
        finished_at: str | None = None,
        counters: dict[str, int] | None = None,
    ) -> Run:
        current = self.get(run_id)
        # Terminal state protection: CANCELLED or FAILED cannot be transitioned to RUNNING or SUCCEEDED
        if current.status == RunStatus.CANCELLED and status != RunStatus.CANCELLED:
            logger.info("Ignoring transition of cancelled run %s to %s", run_id, status.value)
            return current
        if current.status == RunStatus.FAILED and status not in (
            RunStatus.FAILED,
            RunStatus.CANCELLED,
        ):
            logger.info("Ignoring transition of failed run %s to %s", run_id, status.value)
            return current

        assignments: list[str] = ["status = ?", "updated_at = ?"]
        params: list[object] = [status.value, utcnow().isoformat()]
        if started_at is not None:
            assignments.append("started_at = ?")
            params.append(started_at)
        if finished_at is not None:
            assignments.append("finished_at = ?")
            params.append(finished_at)
        if counters is not None:
            assignments.append("counters = ?")
            params.append(dumps_json(counters))
        sql = f"UPDATE runs SET {', '.join(assignments)} WHERE id = ?"
        params.append(run_id)
        cursor = self._store.execute(sql, tuple(params))
        if cursor.rowcount == 0:
            raise NotFoundError(f"run {run_id!r} not found", context={"run_id": run_id})
        return self.get(run_id)

    def finish_if_running(self, run_id: str, status: RunStatus, *, finished_at: str) -> bool:
        """Atomically transition a ``RUNNING`` run to ``status``.

        Returns ``False`` when the run was no longer ``RUNNING`` (for
        example because ``cancel`` committed concurrently), so callers
        never clobber a terminal state.
        """
        cursor = self._store.execute(
            "UPDATE runs SET status = ?, finished_at = ?, updated_at = ? "
            "WHERE id = ? AND status = 'running'",
            (status.value, finished_at, utcnow().isoformat(), run_id),
        )
        return cursor.rowcount > 0

    def cancel(self, run_id: str) -> Run:
        """Cancel a run and all its pending jobs and pages atomically."""
        run = self.get(run_id)
        if run.status in (
            RunStatus.SUCCEEDED,
            RunStatus.FAILED,
            RunStatus.CANCELLED,
        ):
            raise ConflictError(
                f"cannot cancel run {run_id} in terminal state {run.status.value}",
                context={"run_id": run_id, "status": run.status.value},
            )
        now_iso = utcnow().isoformat()
        with self._store.transaction():
            # 1. Update run
            self._store.execute(
                "UPDATE runs SET status = ?, finished_at = ?, updated_at = ? WHERE id = ?",
                (RunStatus.CANCELLED.value, now_iso, now_iso, run_id),
            )
            # 2. Cancel non-terminal jobs
            self._store.execute(
                "UPDATE jobs SET status = 'cancelled', finished_at = ?, lease_expires_at = NULL "
                "WHERE run_id = ? AND status NOT IN ('succeeded', 'failed', 'dead_letter', 'cancelled')",
                (now_iso, run_id),
            )
            # 3. Cancel pending pages
            self._store.execute(
                "UPDATE pages SET status = 'cancelled', updated_at = ? WHERE run_id = ? AND status = 'pending'",
                (now_iso, run_id),
            )
        with contextlib.suppress(Exception):
            self._store.append_event(
                run_id=run_id,
                level=EventLevel.INFO.value,
                type=EventType.RUN_CANCELLED.value,
                message=f"run {run_id} cancelled",
            )
        return self.get(run_id)

    def merge_counters(self, run_id: str, additions: dict[str, int]) -> Run:
        """Add ``additions`` (integer merges) to the run's counters JSON.

        Existing non-integer values are replaced by the new ones.
        """
        run = self.get(run_id)
        merged = dict(run.counters)
        for key, delta in additions.items():
            existing = merged.get(key, 0)
            if isinstance(existing, int) and isinstance(delta, int):
                merged[key] = existing + delta
            else:
                merged[key] = delta
        return self.update_status(run_id, run.status, counters=merged)


__all__ = ["RunRepository"]
