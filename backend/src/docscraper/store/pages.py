"""Persistence for the ``Page`` aggregate.

Pages are upserted by their natural key ``(tech, version, source_url)``
(``UNIQUE`` constraint in the schema). The repository does **not** change
the ``id`` of an existing row: if a conflicting insert arrives with a
different ``id``, the original is preserved and the caller is informed
by returning the surviving row.
"""

from __future__ import annotations

import sqlite3
from collections.abc import Iterable

from docscraper.core.errors import NotFoundError
from docscraper.core.models import Page, PageStatus, utcnow
from docscraper.store.connection import Store
from docscraper.store.row_mapping import dumps_json, loads_json, model_to_row, row_to_model


def _row_to_page(row: sqlite3.Row) -> Page:
    data = dict(row)
    if "breadcrumbs" in data:
        data["breadcrumbs"] = loads_json(data["breadcrumbs"]) or []
    if "order_idx" in data:
        data["order"] = data.pop("order_idx")
    return row_to_model(data, Page)


# Columns persisted in the ``pages`` table. Anything in the Pydantic model
# not in this set is computed or derived and not stored (currently none,
# but kept as a guard against accidental drift).
_COLUMNS: tuple[str, ...] = (
    "id",
    "tech",
    "version",
    "source_url",
    "final_url",
    "title",
    "breadcrumbs",
    "parent_id",
    "order_idx",
    "content_hash",
    "status",
    "http_status",
    "etag",
    "last_modified",
    "scraped_at",
    "file_path",
    "markdown_path",
    "run_id",
    "error",
    "adapter",
    "created_at",
    "updated_at",
)


class PageRepository:
    def __init__(self, store: Store) -> None:
        self._store = store

    def _to_row(self, page: Page) -> dict[str, object]:
        row = model_to_row(page)
        row["order_idx"] = row.pop("order", 0)
        row["breadcrumbs"] = dumps_json(page.breadcrumbs)
        return row

    def upsert(self, page: Page) -> Page:
        """Insert or update a page by ``(tech, version, source_url, run_id)``.

        ``run_id`` may be ``None`` to upsert a page not associated with a
        run. The natural key for the upsert is therefore
        ``(tech, version, source_url, run_id)``. The existing row's
        ``id`` is preserved on conflict.
        """
        row = self._to_row(page)
        placeholders = ", ".join(["?"] * len(_COLUMNS))
        updates = ", ".join(
            f"{c} = excluded.{c}" if c != "id" else "id = pages.id" for c in _COLUMNS if c != "id"
        )
        sql = (
            f"INSERT INTO pages ({', '.join(_COLUMNS)}) VALUES ({placeholders}) "
            f"ON CONFLICT(tech, version, source_url, run_id) DO UPDATE SET {updates} "
            "RETURNING *"
        )
        params = tuple(row.get(c) for c in _COLUMNS)
        result = self._store.execute(sql, params)
        fetched = result.fetchone()
        assert fetched is not None
        return _row_to_page(fetched)

    def bulk_upsert(self, pages: Iterable[Page]) -> int:
        """Upsert many pages in a single transaction. Returns the number affected."""
        rows = [self._to_row(p) for p in pages]
        if not rows:
            return 0
        placeholders = ", ".join(["?"] * len(_COLUMNS))
        updates = ", ".join(
            f"{c} = excluded.{c}" if c != "id" else "id = pages.id" for c in _COLUMNS if c != "id"
        )
        sql = (
            f"INSERT INTO pages ({', '.join(_COLUMNS)}) VALUES ({placeholders}) "
            f"ON CONFLICT(tech, version, source_url, run_id) DO UPDATE SET {updates}"
        )
        params_list = [tuple(row.get(c) for c in _COLUMNS) for row in rows]
        with self._store.transaction():
            cursor = self._store.executemany(sql, params_list)
        return cursor.rowcount

    def mark_duplicate(self, page_id: str, canonical_id: str) -> None:
        """Mark ``page_id`` as an alias of ``canonical_id`` and drop its MD path."""
        self._store.execute(
            "UPDATE pages SET status = ?, markdown_path = NULL, error = ?, updated_at = ? "
            "WHERE id = ?",
            (
                PageStatus.DUPLICATE.value,
                f"duplicate_of:{canonical_id}",
                utcnow().isoformat(),
                page_id,
            ),
        )

    def get(self, page_id: str) -> Page:
        row = self._store.fetchone("SELECT * FROM pages WHERE id = ?", (page_id,))
        if row is None:
            raise NotFoundError(f"page {page_id!r} not found", context={"page_id": page_id})
        return _row_to_page(row)

    def find_by_id(self, page_id: str) -> Page | None:
        row = self._store.fetchone("SELECT * FROM pages WHERE id = ?", (page_id,))
        return _row_to_page(row) if row is not None else None

    def find_by_natural_key(
        self, tech: str, version: str, source_url: str, *, run_id: str | None = None
    ) -> Page | None:
        """Return the page for ``(tech, version, source_url)``.

        If ``run_id`` is provided, returns the per-run row.
        Otherwise returns the most recently updated row across all runs.
        """
        if run_id is None:
            row = self._store.fetchone(
                "SELECT * FROM pages WHERE tech = ? AND version = ? AND source_url = ? "
                "ORDER BY updated_at DESC LIMIT 1",
                (tech, version, str(source_url)),
            )
        else:
            row = self._store.fetchone(
                "SELECT * FROM pages WHERE tech = ? AND version = ? "
                "AND source_url = ? AND run_id = ?",
                (tech, version, str(source_url), run_id),
            )
        return _row_to_page(row) if row is not None else None

    def list_for_run(self, run_id: str, *, status: PageStatus | None = None) -> list[Page]:
        if status is None:
            rows = self._store.fetchall(
                "SELECT * FROM pages WHERE run_id = ? ORDER BY order_idx, id",
                (run_id,),
            )
        else:
            rows = self._store.fetchall(
                "SELECT * FROM pages WHERE run_id = ? AND status = ? ORDER BY order_idx, id",
                (run_id, status.value),
            )
        return [_row_to_page(r) for r in rows]

    def list_for_tech_version(self, tech: str, version: str) -> list[Page]:
        rows = self._store.fetchall(
            "SELECT * FROM pages WHERE tech = ? AND version = ? ORDER BY order_idx, id",
            (tech, version),
        )
        return [_row_to_page(r) for r in rows]

    def list_versions(self, tech: str) -> list[str]:
        """Return the versions with pages for ``tech``, most recent first."""
        rows = self._store.fetchall(
            "SELECT version, MAX(created_at) AS latest FROM pages "
            "WHERE tech = ? GROUP BY version ORDER BY latest DESC, version DESC",
            (tech,),
        )
        return [str(row["version"]) for row in rows]

    def list_pages(
        self,
        *,
        tech: str | None = None,
        version: str | None = None,
        status: PageStatus | None = None,
        q: str | None = None,
        limit: int = 50,
        after: str | None = None,
    ) -> list[Page]:
        """Filtered page list with keyset pagination (Phase 24).

        Filters: ``tech``, ``version``, ``status``. The ``q`` filter
        performs a ``LIKE`` against ``title`` and ``source_url`` — a
        cheap fallback that always works. The repository also accepts
        a full-text-search match when the migration has been applied
        and the FTS index is populated (currently a no-op stub;
        tracked in Fase 24.D).
        """
        clauses: list[str] = []
        params: list[object] = []
        if tech:
            clauses.append("tech = ?")
            params.append(tech)
        if version:
            clauses.append("version = ?")
            params.append(version)
        if status is not None:
            clauses.append("status = ?")
            params.append(status.value)
        if q:
            like = f"%{q}%"
            clauses.append("(title LIKE ? OR source_url LIKE ?)")
            params.extend([like, like])
        if after:
            clauses.append("id > ?")
            params.append(after)
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        sql = f"SELECT * FROM pages {where} ORDER BY id LIMIT ?"
        params.append(int(limit))
        rows = self._store.fetchall(sql, tuple(params))
        return [_row_to_page(r) for r in rows]

    def list_for_convert(self, tech: str, version: str, *, limit: int | None = None) -> list[Page]:
        """List pages that are ready to be converted to Markdown (Phase 11).

        A page is "ready" when:

        * ``status = 'scraped'`` (the fetcher wrote the HTML)
        * ``markdown_path IS NULL`` (no prior conversion succeeded, or it
          was marked for re-conversion)
        * ``file_path IS NOT NULL`` (the fetcher persisted the HTML on
          disk — without it, the convert step has no input)

        Results are ordered by ``(order_idx, id)`` for deterministic
        output across runs.
        """
        sql = (
            "SELECT * FROM pages WHERE tech = ? AND version = ? "
            "AND status = 'scraped' AND markdown_path IS NULL "
            "AND file_path IS NOT NULL "
            "ORDER BY order_idx, id"
        )
        params: tuple[object, ...] = (tech, version)
        if limit is not None:
            sql += " LIMIT ?"
            params = (*params, int(limit))
        rows = self._store.fetchall(sql, params)
        return [_row_to_page(r) for r in rows]

    def mark_status(
        self,
        page_id: str,
        status: PageStatus,
        *,
        error: str | None = None,
    ) -> Page:
        from docscraper.core.models import utcnow

        assignments = ["status = ?", "updated_at = ?"]
        params: list[object] = [status.value, utcnow().isoformat()]
        if error is not None:
            assignments.append("error = ?")
            params.append(error)
        sql = f"UPDATE pages SET {', '.join(assignments)} WHERE id = ?"
        params.append(page_id)
        cursor = self._store.execute(sql, tuple(params))
        if cursor.rowcount == 0:
            raise NotFoundError(f"page {page_id!r} not found", context={"page_id": page_id})
        return self.get(page_id)


__all__ = ["PageRepository"]
