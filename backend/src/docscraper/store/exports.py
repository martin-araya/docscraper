"""Persistence for the ``Export`` aggregate.

Exports track per-target export attempts (Notion page, ZIP file, ...).
The natural key is ``(run_id, page_id, target)``: re-running an export
updates the same row instead of inserting a duplicate.
"""

from __future__ import annotations

import sqlite3
from collections.abc import Iterable

from docscraper.core.errors import NotFoundError
from docscraper.core.models import Export, utcnow
from docscraper.store.connection import Store
from docscraper.store.row_mapping import dumps_json, loads_json, model_to_row, row_to_model


def _row_to_export(row: sqlite3.Row) -> Export:
    data = dict(row)
    if "context" in data:
        data["context"] = loads_json(data["context"]) or {}
    return row_to_model(data, Export)


_COLUMNS: tuple[str, ...] = (
    "id",
    "run_id",
    "page_id",
    "target",
    "external_id",
    "status",
    "attempts",
    "started_at",
    "finished_at",
    "error",
    "context",
    "created_at",
    "updated_at",
)


class ExportRepository:
    def __init__(self, store: Store) -> None:
        self._store = store

    def _to_row(self, export: Export) -> dict[str, object]:
        row = model_to_row(export)
        row["context"] = dumps_json(export.context)
        return row

    def upsert(self, export: Export) -> Export:
        row = self._to_row(export)
        placeholders = ", ".join(["?"] * len(_COLUMNS))
        # Preserve the existing row's id on conflict; only the natural
        # key is the upsert key, the synthetic id is stable.
        updates = ", ".join(
            f"{c} = excluded.{c}" if c != "id" else "id = exports.id" for c in _COLUMNS if c != "id"
        )
        sql = (
            f"INSERT INTO exports ({', '.join(_COLUMNS)}) VALUES ({placeholders}) "
            f"ON CONFLICT(run_id, page_id, target) DO UPDATE SET {updates} "
            "RETURNING *"
        )
        params = tuple(row.get(c) for c in _COLUMNS)
        result = self._store.execute(sql, params)
        fetched = result.fetchone()
        assert fetched is not None
        return _row_to_export(fetched)

    def bulk_upsert(self, exports: Iterable[Export]) -> int:
        rows = [self._to_row(e) for e in exports]
        if not rows:
            return 0
        placeholders = ", ".join(["?"] * len(_COLUMNS))
        updates = ", ".join(
            f"{c} = excluded.{c}" if c != "id" else "id = exports.id" for c in _COLUMNS if c != "id"
        )
        sql = (
            f"INSERT INTO exports ({', '.join(_COLUMNS)}) VALUES ({placeholders}) "
            f"ON CONFLICT(run_id, page_id, target) DO UPDATE SET {updates}"
        )
        params_list = [tuple(row.get(c) for c in _COLUMNS) for row in rows]
        with self._store.transaction():
            cursor = self._store.executemany(sql, params_list)
        return cursor.rowcount

    def get(self, export_id: str) -> Export:
        row = self._store.fetchone("SELECT * FROM exports WHERE id = ?", (export_id,))
        if row is None:
            raise NotFoundError(f"export {export_id!r} not found", context={"export_id": export_id})
        return _row_to_export(row)

    def find_by_id(self, export_id: str) -> Export | None:
        row = self._store.fetchone("SELECT * FROM exports WHERE id = ?", (export_id,))
        return _row_to_export(row) if row is not None else None

    def list_for_run(self, run_id: str) -> list[Export]:
        rows = self._store.fetchall(
            "SELECT * FROM exports WHERE run_id = ? ORDER BY created_at, id",
            (run_id,),
        )
        return [_row_to_export(r) for r in rows]

    def update_status(
        self,
        export_id: str,
        status: str,
        *,
        external_id: str | None = None,
        error: str | None = None,
    ) -> Export:
        assignments = ["status = ?", "updated_at = ?"]
        params: list[object] = [status, utcnow().isoformat()]
        if external_id is not None:
            assignments.append("external_id = ?")
            params.append(external_id)
        if error is not None:
            assignments.append("error = ?")
            params.append(error)
        sql = f"UPDATE exports SET {', '.join(assignments)} WHERE id = ?"
        params.append(export_id)
        cursor = self._store.execute(sql, tuple(params))
        if cursor.rowcount == 0:
            raise NotFoundError(f"export {export_id!r} not found", context={"export_id": export_id})
        return self.get(export_id)


__all__ = ["ExportRepository"]
