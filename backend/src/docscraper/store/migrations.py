"""Versioned SQL migrations for the SQLite store.

Each migration is a single ``.sql`` file under
``src/docscraper/store/migrations/`` whose filename is
``<version>_<slug>.sql`` (e.g. ``001_initial.sql``). Files are sorted
lexicographically and applied in order; each one runs inside its own
``BEGIN IMMEDIATE`` transaction.

The ``schema_migrations`` table is the canonical record of applied
versions. ``PRAGMA user_version`` is kept in sync as a belt-and-braces
check that can survive a corrupted ``schema_migrations`` row.
"""

from __future__ import annotations

import contextlib
import re
import sqlite3
from dataclasses import dataclass
from pathlib import Path

from docscraper.core.errors import ConfigError

_MIGRATION_FILENAME_RE = re.compile(r"^(\d{3,})_([a-z0-9_]+)\.sql$")
_DEFAULT_MIGRATIONS_DIR = Path(__file__).parent / "migrations"


def _split_sql(sql: str) -> list[str]:
    """Split a SQL script into individual statements on top-level ``;`` separators.

    Strips SQL line comments (``-- ...``). The split is intentionally
    simple: it does not handle string literals or nested blocks, which
    is fine for the hand-written DDL we ship.
    """
    cleaned_lines: list[str] = []
    for line in sql.splitlines():
        stripped = line.split("--", 1)[0]
        cleaned_lines.append(stripped)
    cleaned = "\n".join(cleaned_lines)
    return cleaned.split(";")


@dataclass(frozen=True)
class Migration:
    """A migration script discovered on disk."""

    version: int
    slug: str
    path: Path

    @property
    def label(self) -> str:
        return f"{self.version:03d}_{self.slug}"


def discover_migrations(directory: Path = _DEFAULT_MIGRATIONS_DIR) -> list[Migration]:
    """Return the migrations in ``directory`` sorted by ``(version, slug)``."""
    if not directory.exists():
        return []
    found: list[Migration] = []
    for entry in sorted(directory.iterdir()):
        if not entry.is_file():
            continue
        match = _MIGRATION_FILENAME_RE.match(entry.name)
        if not match:
            continue
        version = int(match.group(1))
        slug = match.group(2)
        found.append(Migration(version=version, slug=slug, path=entry))
    found.sort(key=lambda m: (m.version, m.slug))
    return found


class MigrationRunner:
    """Apply migrations to a database connection."""

    def __init__(self, conn: sqlite3.Connection, directory: Path = _DEFAULT_MIGRATIONS_DIR) -> None:
        self._conn = conn
        self._directory = directory

    def ensure_metadata_table(self) -> None:
        """Create ``schema_migrations`` and read ``user_version`` if needed."""
        self._conn.execute(
            "CREATE TABLE IF NOT EXISTS schema_migrations ("
            "    version    INTEGER PRIMARY KEY,"
            "    applied_at TEXT    NOT NULL"
            ")"
        )

    def applied_versions(self) -> list[int]:
        self.ensure_metadata_table()
        rows = self._conn.execute(
            "SELECT version FROM schema_migrations ORDER BY version"
        ).fetchall()
        return [int(row[0]) for row in rows]

    def user_version(self) -> int:
        row = self._conn.execute("PRAGMA user_version").fetchone()
        return int(row[0]) if row else 0

    def pending(self) -> list[Migration]:
        applied = set(self.applied_versions())
        return [m for m in discover_migrations(self._directory) if m.version not in applied]

    def apply(self) -> list[int]:
        """Apply pending migrations. Returns the list of versions newly applied."""
        self.ensure_metadata_table()
        applied_now: list[int] = []
        for migration in self.pending():
            self._apply_one(migration)
            applied_now.append(migration.version)
        if applied_now:
            self._conn.execute(f"PRAGMA user_version = {max(applied_now)}")
        return applied_now

    def _apply_one(self, migration: Migration) -> None:
        """Apply a single migration script.

        The script is split on top-level ``;`` separators (which is
        sufficient for our hand-written DDL) and executed inside an
        explicit ``BEGIN IMMEDIATE`` transaction. On success the
        transaction is committed; on failure the transaction is rolled
        back and the original ``sqlite3`` error is wrapped in
        :class:`ConfigError`.
        """
        sql_text = migration.path.read_text(encoding="utf-8")
        statements = [s.strip() for s in _split_sql(sql_text) if s.strip()]
        try:
            self._conn.execute("BEGIN IMMEDIATE")
            for stmt in statements:
                self._conn.execute(stmt)
            self._conn.execute(
                "INSERT INTO schema_migrations (version, applied_at) VALUES (?, ?)",
                (migration.version, _iso_utc_now()),
            )
            self._conn.execute(f"PRAGMA user_version = {migration.version}")
            self._conn.execute("COMMIT")
        except sqlite3.Error as exc:
            with contextlib.suppress(sqlite3.OperationalError):
                self._conn.execute("ROLLBACK")
            raise ConfigError(
                f"migration {migration.label} failed",
                context={"path": str(migration.path), "sqlite_error": str(exc)},
            ) from exc


def _iso_utc_now() -> str:
    from datetime import UTC, datetime

    return datetime.now(UTC).isoformat()


__all__ = [
    "Migration",
    "MigrationRunner",
    "discover_migrations",
]
