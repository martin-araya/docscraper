"""Persistence for the ``quality_results`` table (Phase 19/24).

Rows are inserted by the ``docscraper validate`` CLI (Fase 19) and
queried by the ``/v1/quality/{run_id}`` endpoint (Fase 24). The
repository is intentionally small: it exposes a count-by-status
helper (for the report summary) and a paginated list helper.
"""

from __future__ import annotations

import sqlite3
from datetime import datetime

from pydantic import BaseModel, ConfigDict

from docscraper.store.connection import Store
from docscraper.store.row_mapping import row_to_model


class QualityResult(BaseModel):
    """One row of the ``quality_results`` table."""

    model_config = ConfigDict(extra="ignore")

    id: str
    page_id: str
    run_id: str | None
    status: str  # 'ok' | 'suspicious' | 'failed'
    reason: str
    sample_path: str | None
    created_at: datetime


_SELECT_COLUMNS = "id, page_id, run_id, status, reason, sample_path, created_at"


class QualityResultRepository:
    def __init__(self, store: Store) -> None:
        self._store = store

    def _row_to_model(self, row: sqlite3.Row) -> QualityResult:
        return row_to_model(dict(row), QualityResult)

    def list_for_run(
        self,
        run_id: str,
        *,
        status: str | None = None,
        limit: int = 50,
        after: str | None = None,
    ) -> list[QualityResult]:
        clauses = ["run_id = ?"]
        params: list[object] = [run_id]
        if status:
            clauses.append("status = ?")
            params.append(status)
        if after:
            clauses.append("id > ?")
            params.append(after)
        where = " AND ".join(clauses)
        sql = f"SELECT {_SELECT_COLUMNS} FROM quality_results WHERE {where} ORDER BY id LIMIT ?"
        params.append(int(limit))
        rows = self._store.fetchall(sql, tuple(params))
        return [self._row_to_model(r) for r in rows]

    def count_by_status(self, run_id: str) -> dict[str, int]:
        rows = self._store.fetchall(
            "SELECT status, COUNT(DISTINCT page_id) AS c FROM quality_results "
            "WHERE run_id = ? GROUP BY status",
            (run_id,),
        )
        return {row["status"]: int(row["c"]) for row in rows}

    def latest_by_page(self, run_id: str) -> dict[str, QualityResult]:
        """Return the latest quality row per ``page_id`` for ``run_id``."""
        rows = self._store.fetchall(
            f"SELECT {_SELECT_COLUMNS} FROM quality_results "
            "WHERE run_id = ? ORDER BY created_at ASC, rowid ASC",
            (run_id,),
        )
        latest: dict[str, QualityResult] = {}
        for row in rows:
            result = self._row_to_model(row)
            latest[result.page_id] = result
        return latest

    def delete_for_page(self, page_id: str) -> None:
        """Remove all quality rows for ``page_id`` (used by the dedupe pass)."""
        self._store.execute("DELETE FROM quality_results WHERE page_id = ?", (page_id,))

    def summary_for_run(self, run_id: str) -> dict[str, int]:
        """Return ``{ok, suspicious, failed, total}`` for ``run_id``."""
        counts = self.count_by_status(run_id)
        total = sum(counts.values())
        return {
            "ok": counts.get("ok", 0),
            "suspicious": counts.get("suspicious", 0),
            "failed": counts.get("failed", 0),
            "total": total,
        }


__all__ = ["QualityResult", "QualityResultRepository"]
