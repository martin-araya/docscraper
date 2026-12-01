"""Persistence for the ``Asset`` aggregate (Phase 12).

An ``Asset`` row is the record of a successful download of an image
(or other binary) from ``source_url`` to ``local_path``. The
``(tech, version, source_url)`` triple is unique so re-running the
link rewriter is idempotent at the DB level. The
``(tech, version, sha256)`` triple is unique so the same content
shared by two URLs is stored only once on disk.
"""

from __future__ import annotations

import sqlite3
from collections.abc import Iterable

from docscraper.core.models import Asset
from docscraper.store.connection import Store
from docscraper.store.row_mapping import model_to_row, row_to_model


def _row_to_asset(row: sqlite3.Row) -> Asset:
    return row_to_model(dict(row), Asset)


# Columns persisted in the ``assets`` table.
_COLUMNS: tuple[str, ...] = (
    "id",
    "tech",
    "version",
    "source_url",
    "local_path",
    "sha256",
    "bytes",
    "content_type",
    "downloaded_at",
)


class AssetRepository:
    def __init__(self, store: Store) -> None:
        self._store = store

    def _to_row(self, asset: Asset) -> dict[str, object]:
        return model_to_row(asset)

    def upsert(self, asset: Asset) -> Asset:
        """Insert or update an asset by its natural key.

        The natural key is ``(tech, version, source_url)``; the
        original ``id`` is preserved on conflict.
        """
        row = self._to_row(asset)
        placeholders = ", ".join(["?"] * len(_COLUMNS))
        updates = ", ".join(
            f"{c} = excluded.{c}" if c != "id" else "id = assets.id" for c in _COLUMNS if c != "id"
        )
        sql = (
            f"INSERT INTO assets ({', '.join(_COLUMNS)}) VALUES ({placeholders}) "
            f"ON CONFLICT(tech, version, source_url) DO UPDATE SET {updates} "
            "RETURNING *"
        )
        params = tuple(row.get(c) for c in _COLUMNS)
        result = self._store.execute(sql, params)
        fetched = result.fetchone()
        assert fetched is not None
        return _row_to_asset(fetched)

    def bulk_upsert(self, assets: Iterable[Asset]) -> int:
        rows = [self._to_row(a) for a in assets]
        if not rows:
            return 0
        placeholders = ", ".join(["?"] * len(_COLUMNS))
        updates = ", ".join(
            f"{c} = excluded.{c}" if c != "id" else "id = assets.id" for c in _COLUMNS if c != "id"
        )
        sql = (
            f"INSERT INTO assets ({', '.join(_COLUMNS)}) VALUES ({placeholders}) "
            f"ON CONFLICT(tech, version, source_url) DO UPDATE SET {updates}"
        )
        params_list = [tuple(row.get(c) for c in _COLUMNS) for row in rows]
        with self._store.transaction():
            cursor = self._store.executemany(sql, params_list)
        return cursor.rowcount

    def find_by_url(self, tech: str, version: str, source_url: str) -> Asset | None:
        row = self._store.fetchone(
            "SELECT * FROM assets WHERE tech = ? AND version = ? AND source_url = ?",
            (tech, version, source_url),
        )
        return _row_to_asset(row) if row is not None else None

    def find_by_sha256(self, tech: str, version: str, sha256: str) -> Asset | None:
        row = self._store.fetchone(
            "SELECT * FROM assets WHERE tech = ? AND version = ? AND sha256 = ?",
            (tech, version, sha256),
        )
        return _row_to_asset(row) if row is not None else None

    def list_for_tech_version(self, tech: str, version: str) -> list[Asset]:
        rows = self._store.fetchall(
            "SELECT * FROM assets WHERE tech = ? AND version = ? ORDER BY downloaded_at, id",
            (tech, version),
        )
        return [_row_to_asset(r) for r in rows]


__all__ = ["AssetRepository"]
