"""Persistence for the ``Event`` aggregate.

Events are append-only: the repository does not support update or delete
operations. The table is the source of truth for SSE streams (Fase 23),
quality reports (Fase 19) and error capture (Fase 40).
"""

from __future__ import annotations

from collections.abc import Iterable
from datetime import datetime
from typing import Any

from docscraper.core.models import Event, EventLevel
from docscraper.store.connection import Store
from docscraper.store.row_mapping import dumps_json, loads_json, model_to_row, row_to_model


def _row_to_event(row: Any) -> Event:
    data = dict(row)
    if "context" in data:
        data["context"] = loads_json(data["context"]) or {}
    return row_to_model(data, Event)


_COLUMNS: tuple[str, ...] = (
    "id",
    "run_id",
    "job_id",
    "ts",
    "level",
    "type",
    "message",
    "context",
)


class EventRepository:
    def __init__(self, store: Store) -> None:
        self._store = store

    def _to_row(self, event: Event) -> dict[str, object]:
        row = model_to_row(event)
        row["context"] = dumps_json(event.context)
        return row

    def append(self, event: Event) -> Event:
        row = self._to_row(event)
        placeholders = ", ".join(["?"] * len(_COLUMNS))
        sql = f"INSERT INTO events ({', '.join(_COLUMNS)}) VALUES ({placeholders})"
        params = tuple(row.get(c) for c in _COLUMNS)
        self._store.execute(sql, params)
        return event

    def append_many(self, events: Iterable[Event]) -> int:
        rows = [self._to_row(e) for e in events]
        if not rows:
            return 0
        placeholders = ", ".join(["?"] * len(_COLUMNS))
        sql = f"INSERT INTO events ({', '.join(_COLUMNS)}) VALUES ({placeholders})"
        params_list = [tuple(row.get(c) for c in _COLUMNS) for row in rows]
        with self._store.transaction():
            cursor = self._store.executemany(sql, params_list)
        return cursor.rowcount

    def get(self, event_id: str) -> Event:
        row = self._store.fetchone("SELECT * FROM events WHERE id = ?", (event_id,))
        if row is None:
            from docscraper.core.errors import NotFoundError

            raise NotFoundError(f"event {event_id!r} not found", context={"event_id": event_id})
        return _row_to_event(row)

    def list_for_run(
        self,
        run_id: str,
        *,
        since_id: str | None = None,
        level: EventLevel | None = None,
        limit: int = 500,
    ) -> list[Event]:
        clauses = ["run_id = ?"]
        params: list[object] = [run_id]
        if since_id is not None:
            clauses.append("ts > (SELECT ts FROM events WHERE id = ?)")
            params.append(since_id)
        if level is not None:
            clauses.append("level = ?")
            params.append(level.value)
        where = " AND ".join(clauses)
        sql = f"SELECT * FROM events WHERE {where} ORDER BY ts, id LIMIT ?"
        params.append(limit)
        rows = self._store.fetchall(sql, tuple(params))
        return [_row_to_event(r) for r in rows]

    def list_since(
        self,
        ts: datetime,
        *,
        level: EventLevel | None = None,
        limit: int = 500,
    ) -> list[Event]:
        clauses = ["ts >= ?"]
        params: list[object] = [ts.isoformat()]
        if level is not None:
            clauses.append("level = ?")
            params.append(level.value)
        where = " AND ".join(clauses)
        sql = f"SELECT * FROM events WHERE {where} ORDER BY ts, id LIMIT ?"
        params.append(limit)
        rows = self._store.fetchall(sql, tuple(params))
        return [_row_to_event(r) for r in rows]

    def count(self) -> int:
        row = self._store.fetchone("SELECT COUNT(*) AS c FROM events")
        return int(row["c"]) if row else 0


__all__ = ["EventRepository"]
