"""Persistence for the ``errors`` and ``error_occurrences`` tables (Phase 40).

The two-table design (deduped ``errors`` + append-only
``error_occurrences``) lets a dashboard answer two different
questions cheaply:

* "How many distinct error fingerprints do we have right now?" →
  ``SELECT COUNT(*) FROM errors WHERE status = 'open'``.
* "How often did this specific fingerprint fire in the last
  hour?" → ``SELECT COUNT(*) FROM error_occurrences WHERE
  error_id = ? AND ts > ?``.

The repository is intentionally minimal — just the operations the
:capture: decorator and the future ``/v1/audit/errors`` endpoint
(Fase 42) need. Filtering and pagination live in the endpoint
layer; this class only knows how to read and write rows.
"""

from __future__ import annotations

import builtins
import sqlite3
from collections.abc import Iterator
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict

from docscraper.core.errors import InternalError
from docscraper.store.connection import Store
from docscraper.store.row_mapping import dumps_json, loads_json, row_to_model

# --- column lists (single source of truth for SELECT and INSERT) ----------

_ERROR_COLUMNS = (
    "id, fingerprint, category, stage, severity, tech, version, url, url_pattern, "
    "adapter, run_id, job_id, exception_type, message, stack, context_json, "
    "sample_path, first_seen, last_seen, count, status, note"
)


class ErrorRecord(BaseModel):
    """One row of the ``errors`` table."""

    model_config = ConfigDict(extra="ignore")

    id: str
    fingerprint: str
    category: str
    stage: str
    severity: str
    tech: str | None
    version: str | None
    url: str | None
    url_pattern: str | None
    adapter: str | None
    run_id: str | None
    job_id: str | None
    exception_type: str
    message: str
    stack: str | None
    context_json: str
    sample_path: str | None
    first_seen: datetime
    last_seen: datetime
    count: int
    status: str
    note: str | None


class ErrorOccurrence(BaseModel):
    """One row of ``error_occurrences`` (an append-only history)."""

    model_config = ConfigDict(extra="ignore")

    error_id: str
    ts: datetime
    run_id: str | None
    job_id: str | None


class ErrorRepository:
    """CRUD over ``errors`` and ``error_occurrences``."""

    def __init__(self, store: Store) -> None:
        self._store = store

    # ------------------------------------------------------------------ rows

    def _row_to_error(self, row: sqlite3.Row) -> ErrorRecord:
        return row_to_model(dict(row), ErrorRecord)

    def _row_to_occurrence(self, row: sqlite3.Row) -> ErrorOccurrence:
        return row_to_model(dict(row), ErrorOccurrence)

    # --------------------------------------------------------------- writes

    def upsert_by_fingerprint(
        self,
        *,
        fingerprint: str,
        category: str,
        stage: str,
        severity: str,
        exception_type: str,
        message: str,
        ts: datetime,
        tech: str | None = None,
        version: str | None = None,
        url: str | None = None,
        url_pattern: str | None = None,
        adapter: str | None = None,
        run_id: str | None = None,
        job_id: str | None = None,
        stack: str | None = None,
        context: dict[str, Any] | None = None,
        sample_path: str | None = None,
        new_id: str,
    ) -> tuple[ErrorRecord, bool]:
        """Insert a new error row or update the existing one for ``fingerprint``.

        Returns ``(record, created)`` where ``created=True`` for a fresh
        row and ``False`` for an increment of the existing one. The
        new occurrence is *not* recorded here — call
        :meth:`record_occurrence` separately so the caller can
        batch the two writes or skip the occurrence when the
        caller doesn't have a ``run_id``.
        """
        from docscraper.core.models import new_id as _new_id  # noqa: F401

        context_str = dumps_json(context or {})
        iso = ts.isoformat()
        existing = self._store.fetchone(
            "SELECT id, count FROM errors WHERE fingerprint = ?", (fingerprint,)
        )
        if existing is None:
            error_id = new_id
            try:
                self._store.execute(
                    "INSERT INTO errors ("
                    "id, fingerprint, category, stage, severity, tech, version, "
                    "url, url_pattern, adapter, run_id, job_id, exception_type, "
                    "message, stack, context_json, sample_path, first_seen, "
                    "last_seen, count, status, note"
                    ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, 'open', NULL)",
                    (
                        error_id,
                        fingerprint,
                        category,
                        stage,
                        severity,
                        tech,
                        version,
                        url,
                        url_pattern,
                        adapter,
                        run_id,
                        job_id,
                        exception_type,
                        message,
                        stack,
                        context_str,
                        sample_path,
                        iso,
                        iso,
                    ),
                )
                record = self.get(error_id)
                if record is None:
                    raise InternalError("failed to load error row after insert")
                return record, True
            except sqlite3.IntegrityError:
                # Concurrent worker inserted this fingerprint; re-fetch existing
                existing = self._store.fetchone(
                    "SELECT id, count FROM errors WHERE fingerprint = ?", (fingerprint,)
                )
                if existing is None:
                    raise
        # Update existing row: increment count, refresh last_seen,
        # refresh volatile fields (url, run_id, job_id) but keep
        # first_seen and the original id. Sample path is refreshed
        # only if the caller supplied one (we don't want to clobber
        # an older sample with a null when a later capture didn't
        # write one).
        error_id = str(existing["id"])
        new_count = int(existing["count"]) + 1
        if sample_path is None:
            self._store.execute(
                "UPDATE errors SET count = ?, last_seen = ?, url = ?, url_pattern = ?, "
                "run_id = COALESCE(?, run_id), job_id = COALESCE(?, job_id), "
                "context_json = ? WHERE id = ?",
                (
                    new_count,
                    iso,
                    url,
                    url_pattern,
                    run_id,
                    job_id,
                    context_str,
                    error_id,
                ),
            )
        else:
            self._store.execute(
                "UPDATE errors SET count = ?, last_seen = ?, url = ?, url_pattern = ?, "
                "run_id = COALESCE(?, run_id), job_id = COALESCE(?, job_id), "
                "context_json = ?, sample_path = ? WHERE id = ?",
                (
                    new_count,
                    iso,
                    url,
                    url_pattern,
                    run_id,
                    job_id,
                    context_str,
                    sample_path,
                    error_id,
                ),
            )
        record = self.get(error_id)
        if record is None:
            raise InternalError("failed to load error row after update")
        return record, False

    def record_occurrence(
        self,
        *,
        error_id: str,
        ts: datetime,
        run_id: str | None = None,
        job_id: str | None = None,
    ) -> None:
        """Append one row to ``error_occurrences`` (idempotent on the PK)."""
        # The PK is (error_id, ts, run_id, job_id); duplicates are
        # silently swallowed so callers can fire-and-forget without
        # worrying about a unique-constraint violation.
        self._store.execute(
            "INSERT OR IGNORE INTO error_occurrences (error_id, ts, run_id, job_id) "
            "VALUES (?, ?, ?, ?)",
            (error_id, ts.isoformat(), run_id, job_id),
        )

    def mark_status(self, error_id: str, status: str, *, note: str | None = None) -> None:
        """Update the operator-facing ``status`` of an error row."""
        if status not in ("open", "ack", "ignored", "resolved"):
            raise InternalError(
                f"invalid error status {status!r}",
                context={"error_id": error_id, "status": status},
            )
        self._store.execute(
            "UPDATE errors SET status = ?, note = COALESCE(?, note) WHERE id = ?",
            (status, note, error_id),
        )

    # Aliases the API layer uses for PATCH semantics.
    def set_status(self, error_id: str, status: str, *, note: str | None = None) -> None:
        return self.mark_status(error_id, status, note=note)

    # ----------------------------------------------------------------- list

    def list(
        self,
        *,
        category: str | None = None,
        stage: str | None = None,
        severity: str | None = None,
        status: str | None = None,
        tech: str | None = None,
        version: str | None = None,
        run_id: str | None = None,
        adapter: str | None = None,
        since: str | None = None,
        q: str | None = None,
        limit: int = 50,
        after: tuple[str, str] | None = None,
    ) -> builtins.list[ErrorRecord]:
        """Filtered, keyset-paginated error list (Phase 41).

        Order: ``last_seen DESC, id ASC`` (most-recent first). The
        cursor is the composite ``(last_seen, id)`` of the last
        returned row, encoded by the caller as a single string
        (see ``api/sse.py::encode_error_cursor`` / ``decode``).
        ``after`` is a tuple ``(last_seen, id)``; the API layer
        decodes the cursor into that tuple before calling here.
        """
        clauses: list[str] = []
        params: list[Any] = []
        if category:
            clauses.append("category = ?")
            params.append(category)
        if stage:
            clauses.append("stage = ?")
            params.append(stage)
        if severity:
            clauses.append("severity = ?")
            params.append(severity)
        if status:
            clauses.append("status = ?")
            params.append(status)
        if tech:
            clauses.append("tech = ?")
            params.append(tech)
        if version:
            clauses.append("version = ?")
            params.append(version)
        if run_id:
            clauses.append("run_id = ?")
            params.append(run_id)
        if adapter:
            clauses.append("adapter = ?")
            params.append(adapter)
        if since:
            clauses.append("last_seen >= ?")
            params.append(since)
        if q:
            like = f"%{q}%"
            clauses.append("message LIKE ?")
            params.append(like)
        if after is not None:
            after_seen, after_id = after
            # ``(last_seen, id) < (?, ?)`` emulates DESC + tie-breaker
            # in a single expression: row wins if last_seen is
            # smaller, or last_seen is equal and id is smaller.
            clauses.append("(last_seen < ? OR (last_seen = ? AND id < ?))")
            params.extend([after_seen, after_seen, after_id])
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        sql = f"SELECT {_ERROR_COLUMNS} FROM errors {where} ORDER BY last_seen DESC, id ASC LIMIT ?"
        params.append(int(limit))
        rows = self._store.fetchall(sql, tuple(params))
        return [self._row_to_error(r) for r in rows]

    def recent(self, since_iso: str, *, limit: int = 100) -> builtins.list[ErrorRecord]:
        """Return errors with ``last_seen > since_iso`` (for the SSE stream).

        Returned in ascending ``last_seen`` order so the SSE client
        receives them in the order they occurred.
        """
        rows = self._store.fetchall(
            f"SELECT {_ERROR_COLUMNS} FROM errors WHERE last_seen > ? "
            f"ORDER BY last_seen ASC LIMIT ?",
            (since_iso, int(limit)),
        )
        return [self._row_to_error(r) for r in rows]

    def iter_for_export(
        self,
        *,
        category: str | None = None,
        stage: str | None = None,
        severity: str | None = None,
        status: str | None = None,
        tech: str | None = None,
        version: str | None = None,
        run_id: str | None = None,
        batch: int = 500,
    ) -> Iterator[ErrorRecord]:
        """Iterate over every error matching ``filters`` in ``last_seen DESC, id ASC`` order.

        This is the streaming equivalent of :meth:`list` for the
        :class:`AsyncGenerator`-based NDJSON endpoint
        (``GET /v1/errors/export.ndjson``, Phase 49). Errors are
        pulled from the database in ``batch``-sized chunks via
        ``OFFSET``/``LIMIT`` so the peak memory stays bounded by
        ``batch`` rows regardless of how many errors the table holds.

        The cursor does not survive across ``Store.close()``
        invocations; the consumer is expected to drive the
        iterator to completion inside a single ``open_store``
        context.
        """
        clauses: list[str] = []
        params: list[Any] = []
        if category:
            clauses.append("category = ?")
            params.append(category)
        if stage:
            clauses.append("stage = ?")
            params.append(stage)
        if severity:
            clauses.append("severity = ?")
            params.append(severity)
        if status:
            clauses.append("status = ?")
            params.append(status)
        if tech:
            clauses.append("tech = ?")
            params.append(tech)
        if version:
            clauses.append("version = ?")
            params.append(version)
        if run_id:
            clauses.append("run_id = ?")
            params.append(run_id)
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        sql = (
            f"SELECT {_ERROR_COLUMNS} FROM errors {where} "
            f"ORDER BY last_seen DESC, id ASC LIMIT ? OFFSET ?"
        )
        offset = 0
        while True:
            batch_rows = self._store.fetchall(sql, (*tuple(params), int(batch), int(offset)))
            if not batch_rows:
                return
            for row in batch_rows:
                yield self._row_to_error(row)
            if len(batch_rows) < batch:
                return
            offset += batch

    # --------------------------------------------------------------- stats

    def stats(
        self,
        *,
        group_by: str = "category",
        since: str | None = None,
        tech: str | None = None,
        run_id: str | None = None,
    ) -> dict[str, int]:
        """Group errors by ``category``, ``stage``, ``tech`` or ``severity``.

        ``since`` / ``tech`` / ``run_id`` filter the rows before
        grouping. Unknown ``group_by`` raises :class:`ValueError`.
        """
        allowed = {"category", "stage", "tech", "severity"}
        if group_by not in allowed:
            raise ValueError(f"group_by must be one of {sorted(allowed)}, got {group_by!r}")
        clauses: list[str] = []
        params: list[Any] = []
        if since:
            clauses.append("last_seen >= ?")
            params.append(since)
        if tech:
            clauses.append("tech = ?")
            params.append(tech)
        if run_id:
            clauses.append("run_id = ?")
            params.append(run_id)
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        sql = (
            f"SELECT {group_by} AS g, COUNT(*) AS c FROM errors {where} "
            f"GROUP BY {group_by} ORDER BY c DESC"
        )
        rows = self._store.fetchall(sql, tuple(params))
        out: dict[str, int] = {}
        for r in rows:
            key = r["g"] if r["g"] is not None else "(none)"
            out[str(key)] = int(r["c"])
        return out

    def top_fingerprints(
        self, *, limit: int = 10, since: str | None = None
    ) -> builtins.list[dict[str, object]]:
        """Return the top ``limit`` fingerprints by occurrence count.

        Output shape: ``[{"fingerprint": str, "count": int,
        "message": str, "category": str, "stage": str,
        "exception_type": str}, ...]``. Used by the dashboard to
        show the most common bugs.
        """
        clauses: list[str] = []
        params: list[Any] = []
        if since:
            clauses.append("last_seen >= ?")
            params.append(since)
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        sql = (
            f"SELECT fingerprint, SUM(count) AS total, MAX(message) AS message, "
            f"MAX(category) AS category, MAX(stage) AS stage, "
            f"MAX(exception_type) AS exception_type "
            f"FROM errors {where} "
            f"GROUP BY fingerprint ORDER BY total DESC LIMIT ?"
        )
        params.append(int(limit))
        rows = self._store.fetchall(sql, tuple(params))
        return [
            {
                "fingerprint": str(r["fingerprint"]),
                "count": int(r["total"]),
                "message": str(r["message"]),
                "category": str(r["category"]),
                "stage": str(r["stage"]),
                "exception_type": str(r["exception_type"]),
            }
            for r in rows
        ]

    # ---------------------------------------------------------------- reads

    def get(self, error_id: str) -> ErrorRecord | None:
        row = self._store.fetchone(f"SELECT {_ERROR_COLUMNS} FROM errors WHERE id = ?", (error_id,))
        return self._row_to_error(row) if row is not None else None

    def find_by_fingerprint(self, fingerprint: str) -> ErrorRecord | None:
        row = self._store.fetchone(
            f"SELECT {_ERROR_COLUMNS} FROM errors WHERE fingerprint = ?",
            (fingerprint,),
        )
        return self._row_to_error(row) if row is not None else None

    def list_occurrences(
        self,
        error_id: str,
        *,
        limit: int = 100,
    ) -> builtins.list[ErrorOccurrence]:
        rows = self._store.fetchall(
            "SELECT error_id, ts, run_id, job_id FROM error_occurrences "
            "WHERE error_id = ? ORDER BY ts DESC LIMIT ?",
            (error_id, int(limit)),
        )
        return [self._row_to_occurrence(r) for r in rows]

    def count_occurrences(self, error_id: str) -> int:
        row = self._store.conn.execute(
            "SELECT COUNT(*) AS c FROM error_occurrences WHERE error_id = ?",
            (error_id,),
        ).fetchone()
        return int(row["c"]) if row is not None else 0

    # ----------------------------------------------------------- dev/test
    def clear_all(self) -> int:
        """Delete every row from ``errors`` and ``error_occurrences``.

        Returns the number of error rows removed. Used by the dev
        seed endpoint to give the Bloque K verification suite a
        clean slate; the function name starts with ``_``-prefix-free
        intentionally so it's clear that this is a destructive
        operation and not part of the public API.
        """
        self._store.conn.execute("DELETE FROM error_occurrences")
        cur = self._store.conn.execute("DELETE FROM errors")
        errs = cur.rowcount
        self._store.conn.commit()
        return int(errs)


__all__ = [
    "ErrorRecord",
    "ErrorOccurrence",
    "ErrorRepository",
]


# Quiet linters about ``loads_json`` being unused — kept imported for
# the symmetry with the rest of the package.
_ = loads_json
