"""Sync SQLite connection wrapper for the docscraper store.

The store is a thin layer over :class:`sqlite3.Connection`. Each process
or worker owns one ``Store`` instance. The store is **not** a singleton
and **not** thread-safe; share neither ``Store`` nor its connection
across threads.

Pragmas applied on every connection (per the Fase 3 plan):

* ``journal_mode = WAL`` (concurrent readers, single writer)
* ``synchronous = NORMAL`` (durable enough, ~2x faster than FULL)
* ``busy_timeout = 5000`` (block up to 5 s when the file is locked)
* ``foreign_keys = ON`` (SQLite ignores them by default)
* ``temp_store = MEMORY`` (temp tables live in RAM)
* ``row_factory = sqlite3.Row`` (column access by name)
"""

from __future__ import annotations

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import TYPE_CHECKING, Any

from docscraper.core.errors import InternalError
from docscraper.store.migrations import MigrationRunner
from docscraper.store.row_mapping import row_to_model

if TYPE_CHECKING:
    from docscraper.core.models import Event
    from docscraper.store.diff import RunDiff
    from docscraper.store.errors import ErrorRepository
    from docscraper.store.events import EventRepository
    from docscraper.store.exports import ExportRepository
    from docscraper.store.jobs import JobRepository, Queue
    from docscraper.store.link_checks import LinkCheckRepository
    from docscraper.store.pages import PageRepository
    from docscraper.store.quality import QualityResultRepository
    from docscraper.store.runs import RunRepository


class Store:
    """Thin wrapper around an open :class:`sqlite3.Connection`."""

    def __init__(self, conn: sqlite3.Connection) -> None:
        self._conn = conn
        self._closed = False
        # Repositories are constructed lazily on first access.
        self._runs: RunRepository | None = None
        self._pages: PageRepository | None = None
        self._jobs: JobRepository | None = None
        self._queue: Queue | None = None
        self._events: EventRepository | None = None
        self._exports: ExportRepository | None = None
        self._quality: QualityResultRepository | None = None
        self._assets = None
        self._errors: ErrorRepository | None = None
        self._link_checks: LinkCheckRepository | None = None

    @classmethod
    def open(cls, path: Path, *, ensure_migrations: bool = True) -> Store:
        """Open (or create) the database at ``path`` and apply pending migrations.

        Creates the parent directory if needed.
        """
        path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(str(path), isolation_level=None, check_same_thread=True)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode = WAL")
        conn.execute("PRAGMA synchronous = NORMAL")
        conn.execute("PRAGMA busy_timeout = 5000")
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("PRAGMA temp_store = MEMORY")
        store = cls(conn)
        if ensure_migrations:
            store.migrate()
        return store

    @classmethod
    def in_memory(cls) -> Store:
        """Open a temporary in-memory database with the schema applied."""
        conn = sqlite3.connect(":memory:", isolation_level=None, check_same_thread=True)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        store = cls(conn)
        store.migrate()
        return store

    @property
    def conn(self) -> sqlite3.Connection:
        if self._closed:
            raise InternalError("store is closed")
        return self._conn

    @property
    def runs(self) -> RunRepository:
        from docscraper.store.runs import RunRepository

        if self._runs is None:
            self._runs = RunRepository(self)
        return self._runs

    @property
    def pages(self) -> PageRepository:
        from docscraper.store.pages import PageRepository

        if self._pages is None:
            self._pages = PageRepository(self)
        return self._pages

    @property
    def jobs(self) -> JobRepository:
        from docscraper.store.jobs import JobRepository

        if self._jobs is None:
            self._jobs = JobRepository(self)
        return self._jobs

    @property
    def queue(self) -> Queue:
        from docscraper.store.jobs import Queue

        if self._queue is None:
            self._queue = Queue(self)
        return self._queue

    @property
    def events(self) -> EventRepository:
        from docscraper.store.events import EventRepository

        if self._events is None:
            self._events = EventRepository(self)
        return self._events

    @property
    def exports(self) -> ExportRepository:
        from docscraper.store.exports import ExportRepository

        if self._exports is None:
            self._exports = ExportRepository(self)
        return self._exports

    @property
    def assets(self):  # type: ignore[no-untyped-def]
        from docscraper.store.assets import AssetRepository

        if self._assets is None:
            self._assets = AssetRepository(self)  # type: ignore[assignment]
        return self._assets

    @property
    def quality(self) -> QualityResultRepository:
        from docscraper.store.quality import QualityResultRepository

        if self._quality is None:
            self._quality = QualityResultRepository(self)
        return self._quality

    @property
    def errors(self) -> ErrorRepository:
        from docscraper.store.errors import ErrorRepository

        if self._errors is None:
            self._errors = ErrorRepository(self)
        return self._errors

    @property
    def link_checks(self) -> LinkCheckRepository:
        from docscraper.store.link_checks import LinkCheckRepository

        if self._link_checks is None:
            self._link_checks = LinkCheckRepository(self)
        return self._link_checks

    def migrate(self) -> list[int]:
        """Apply pending migrations. Returns the list of versions applied."""
        runner = MigrationRunner(self._conn)
        return runner.apply()

    def diff_runs(self, run_a: str, run_b: str) -> RunDiff:
        """Return the per-page diff between two runs (delegates to :func:`diff_runs`)."""
        from docscraper.store.diff import diff_runs

        return diff_runs(self, run_a, run_b)

    def applied_migration_versions(self) -> list[int]:
        return MigrationRunner(self._conn).applied_versions()

    def execute(self, sql: str, params: tuple[Any, ...] = ()) -> sqlite3.Cursor:
        return self._conn.execute(sql, params)

    def executemany(self, sql: str, seq_of_params: list[tuple[Any, ...]]) -> sqlite3.Cursor:
        return self._conn.executemany(sql, seq_of_params)

    def fetchone(self, sql: str, params: tuple[Any, ...] = ()) -> sqlite3.Row | None:
        cursor = self._conn.execute(sql, params)
        return cursor.fetchone()  # type: ignore[no-any-return]

    def fetchall(self, sql: str, params: tuple[Any, ...] = ()) -> list[sqlite3.Row]:
        cursor = self._conn.execute(sql, params)
        return cursor.fetchall()

    def last_insert_rowid(self) -> int:
        return int(self._conn.execute("SELECT last_insert_rowid()").fetchone()[0])

    @contextmanager
    def transaction(self) -> Iterator[Store]:
        """Context manager that runs the body inside a SQLite transaction.

        Uses ``BEGIN IMMEDIATE`` to acquire the write lock at the start
        so that the claim/insert sequence cannot race with another
        process.
        """
        self._conn.execute("BEGIN IMMEDIATE")
        try:
            yield self
        except Exception:
            self._conn.execute("ROLLBACK")
            raise
        else:
            self._conn.execute("COMMIT")

    def append_event(
        self,
        *,
        run_id: str | None = None,
        job_id: str | None = None,
        level: str = "info",
        type: str,
        message: str,
        **context: Any,
    ) -> Event:
        """Convenience helper: build an :class:`Event` and persist it."""
        from docscraper.core.models import Event, EventLevel, EventType, new_id, utcnow

        return self.events.append(
            Event(
                id=new_id(),
                run_id=run_id,
                job_id=job_id,
                ts=utcnow(),
                level=EventLevel(level),
                type=EventType(type),
                message=message,
                context=dict(context),
            )
        )

    def rehydrate(self, row: sqlite3.Row, model_cls: type[Any]) -> Any:
        """Convenience: ``row_to_model`` exposed at the store level."""
        return row_to_model(row, model_cls)

    def close(self) -> None:
        if self._closed:
            return
        self._closed = True
        self._conn.close()


__all__ = ["Store"]
