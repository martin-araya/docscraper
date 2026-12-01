"""Tests for the SQLite store connection and pragmas."""

from __future__ import annotations

from pathlib import Path

from docscraper.store import Store
from docscraper.store.migrations import discover_migrations


def _expected_versions() -> list[int]:
    return sorted(m.version for m in discover_migrations() if m.path.exists())


def test_in_memory_applies_migrations(store: Store) -> None:
    versions = store.applied_migration_versions()
    assert versions == _expected_versions()


def test_open_creates_file_and_applies_migrations(tmp_path: Path) -> None:
    db = tmp_path / "store.sqlite"
    assert not db.exists()
    s = Store.open(db)
    try:
        assert db.exists()
        assert s.applied_migration_versions() == _expected_versions()
    finally:
        s.close()


def test_open_is_idempotent(tmp_path: Path) -> None:
    db = tmp_path / "store.sqlite"
    s1 = Store.open(db)
    s1.close()
    s2 = Store.open(db)
    try:
        assert s2.applied_migration_versions() == _expected_versions()
    finally:
        s2.close()


def test_wal_mode_is_active(tmp_store: Store) -> None:
    mode = tmp_store.fetchone("PRAGMA journal_mode")
    assert mode["journal_mode"].lower() == "wal"


def test_foreign_keys_enabled(tmp_store: Store) -> None:
    fk = tmp_store.fetchone("PRAGMA foreign_keys")
    assert fk["foreign_keys"] == 1


def test_close_closes_connection(tmp_store: Store) -> None:
    conn = tmp_store.conn
    tmp_store.close()
    import pytest

    with pytest.raises(Exception):
        conn.execute("SELECT 1")


def test_transaction_commit_and_rollback(tmp_store: Store) -> None:
    with tmp_store.transaction():
        tmp_store.execute("CREATE TABLE tmp_test (id INTEGER PRIMARY KEY, value TEXT)")
        tmp_store.execute("INSERT INTO tmp_test (value) VALUES ('a')")
    rows = tmp_store.fetchall("SELECT * FROM tmp_test")
    assert [r["value"] for r in rows] == ["a"]

    try:
        with tmp_store.transaction():
            tmp_store.execute("INSERT INTO tmp_test (value) VALUES ('b')")
            raise RuntimeError("boom")
    except RuntimeError:
        pass
    rows = tmp_store.fetchall("SELECT * FROM tmp_test")
    assert [r["value"] for r in rows] == ["a"]


def test_append_event_helper(tmp_store: Store) -> None:
    event = tmp_store.append_event(run_id="r1", type="run_started", message="hello", extra=1)
    fetched = tmp_store.events.get(event.id)
    assert fetched.message == "hello"
    assert fetched.context == {"extra": 1}
    assert fetched.type.value == "run_started"
