"""SQLite-backed idempotency map for the Notion exporter (Fase 33).

Each row records the Notion page id that mirrors a given ``(tech,
version, md_path)`` plus the SHA-256 of the Markdown body that was
exported. The exporter consults this table on every run:

* hit + same content hash -> ``SKIPPED`` (the page is up to date);
* hit + different content hash -> ``archive_page`` then create;
* miss -> create a new page.

The map is intentionally separate from the ``exports`` table: the
``exports`` table tracks per-attempt outcomes (which may move through
``pending``/``in_progress``/``succeeded``/``failed``), whereas this
table is the durable record of the canonical Notion page that
mirrors each Markdown file.
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from datetime import UTC, datetime

from docscraper.store.connection import Store


@dataclass(frozen=True)
class NotionPageRef:
    """A row of the ``notion_pages`` table."""

    tech: str
    version: str
    md_path: str
    notion_page_id: str
    content_hash: str
    last_exported_at: str


def _row_to_ref(row: sqlite3.Row) -> NotionPageRef:
    return NotionPageRef(
        tech=str(row["tech"]),
        version=str(row["version"]),
        md_path=str(row["md_path"]),
        notion_page_id=str(row["notion_page_id"]),
        content_hash=str(row["content_hash"]),
        last_exported_at=str(row["last_exported_at"]),
    )


class IdempotencyMap:
    """Wrapper over the ``notion_pages`` table."""

    def __init__(self, store: Store) -> None:
        self._store = store

    def get(self, tech: str, version: str, md_path: str) -> NotionPageRef | None:
        """Return the persisted Notion page reference (or ``None``)."""
        row = self._store.fetchone(
            "SELECT * FROM notion_pages WHERE tech = ? AND version = ? AND md_path = ?",
            (tech, version, md_path),
        )
        return _row_to_ref(row) if row is not None else None

    def put(
        self,
        tech: str,
        version: str,
        md_path: str,
        notion_page_id: str,
        content_hash: str,
    ) -> NotionPageRef:
        """Upsert the mapping and return the persisted row."""
        now = datetime.now(UTC).isoformat()
        self._store.execute(
            "INSERT INTO notion_pages "
            "(tech, version, md_path, notion_page_id, content_hash, last_exported_at) "
            "VALUES (?, ?, ?, ?, ?, ?) "
            "ON CONFLICT(tech, version, md_path) DO UPDATE SET "
            "  notion_page_id = excluded.notion_page_id, "
            "  content_hash = excluded.content_hash, "
            "  last_exported_at = excluded.last_exported_at",
            (tech, version, md_path, notion_page_id, content_hash, now),
        )
        return NotionPageRef(
            tech=tech,
            version=version,
            md_path=md_path,
            notion_page_id=notion_page_id,
            content_hash=content_hash,
            last_exported_at=now,
        )

    def delete(self, tech: str, version: str, md_path: str) -> int:
        """Remove the mapping (used after a hard archive). Returns affected rows."""
        cursor = self._store.execute(
            "DELETE FROM notion_pages WHERE tech = ? AND version = ? AND md_path = ?",
            (tech, version, md_path),
        )
        return cursor.rowcount

    def list_for_tech_version(self, tech: str, version: str) -> list[NotionPageRef]:
        rows = self._store.fetchall(
            "SELECT * FROM notion_pages WHERE tech = ? AND version = ? ORDER BY md_path",
            (tech, version),
        )
        return [_row_to_ref(r) for r in rows]


__all__ = ["IdempotencyMap", "NotionPageRef"]
