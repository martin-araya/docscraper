"""Persistence for the ``link_checks`` table (Phase 42 — Bloque K).

The table stores the result of an external-link HEAD/GET scan
triggered by ``POST /v1/audit/scan``. The worker handler
(:func:`docscraper.worker.handlers.run_audit_links`) writes one
row per (source_url, target_url) check; the API reads them back
for the audit dashboard.
"""

from __future__ import annotations

import sqlite3
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict

from docscraper.core.models import new_id
from docscraper.store.connection import Store
from docscraper.store.row_mapping import row_to_model

_SELECT_COLUMNS = (
    "id, run_id, source_url, target_url, status_code, ok, method, error, duration_ms, checked_at"
)


class LinkCheckRecord(BaseModel):
    """One row of the ``link_checks`` table."""

    model_config = ConfigDict(extra="ignore")

    id: str
    run_id: str
    source_url: str
    target_url: str
    status_code: int | None
    ok: int
    method: str
    error: str | None
    duration_ms: int | None
    checked_at: datetime


class LinkCheckRepository:
    """CRUD over ``link_checks``."""

    def __init__(self, store: Store) -> None:
        self._store = store

    # ------------------------------------------------------------------ rows

    def _row_to_model(self, row: sqlite3.Row) -> LinkCheckRecord:
        return row_to_model(dict(row), LinkCheckRecord)

    def bulk_insert(self, rows: list[dict[str, Any]]) -> int:
        """Insert many rows in a single transaction. Returns the count.

        Each ``row`` dict must contain the columns listed in
        :data:`_SELECT_COLUMNS` (except ``id``, which is generated
        here). ``ok`` is an int (0/1); ``checked_at`` is an ISO
        string or ``datetime`` (we stringify here).
        """
        if not rows:
            return 0
        cols = (
            "id, run_id, source_url, target_url, status_code, ok, method, "
            "error, duration_ms, checked_at"
        )
        placeholders = ", ".join(["?"] * len(cols.split(",")))
        params: list[Any] = []
        for row in rows:
            checked_at = row["checked_at"]
            if isinstance(checked_at, datetime):
                checked_at = checked_at.isoformat()
            params.append(
                (
                    new_id(),
                    row["run_id"],
                    row["source_url"],
                    row["target_url"],
                    row.get("status_code"),
                    int(row["ok"]),
                    row["method"],
                    row.get("error"),
                    row.get("duration_ms"),
                    checked_at,
                )
            )
        sql = f"INSERT INTO link_checks ({cols}) VALUES ({placeholders})"
        with self._store.transaction() as cur:
            cur.executemany(sql, params)
        return len(rows)

    def list_for_run(
        self,
        run_id: str,
        *,
        only_failed: bool = False,
        limit: int = 50,
        after: str | None = None,
    ) -> list[LinkCheckRecord]:
        clauses = ["run_id = ?"]
        params: list[Any] = [run_id]
        if only_failed:
            clauses.append("ok = 0")
        if after:
            clauses.append("id > ?")
            params.append(after)
        where = " AND ".join(clauses)
        sql = f"SELECT {_SELECT_COLUMNS} FROM link_checks WHERE {where} ORDER BY id LIMIT ?"
        params.append(int(limit))
        rows = self._store.fetchall(sql, tuple(params))
        return [self._row_to_model(r) for r in rows]

    def count_for_run(
        self,
        run_id: str,
        *,
        only_failed: bool = False,
    ) -> int:
        clauses = ["run_id = ?"]
        params: list[Any] = [run_id]
        if only_failed:
            clauses.append("ok = 0")
        where = " AND ".join(clauses)
        row = self._store.fetchone(
            f"SELECT COUNT(*) AS c FROM link_checks WHERE {where}",
            tuple(params),
        )
        return int(row["c"]) if row is not None else 0


__all__ = [
    "LinkCheckRecord",
    "LinkCheckRepository",
]
