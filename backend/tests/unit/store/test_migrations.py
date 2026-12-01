"""Tests for the MigrationRunner."""

from __future__ import annotations

from pathlib import Path

import pytest

from docscraper.store import Store
from docscraper.store.migrations import (
    Migration,
    MigrationRunner,
    discover_migrations,
)


def test_discover_migrations() -> None:
    migrations = discover_migrations()
    assert len(migrations) >= 1
    assert migrations[0].version == 1
    assert migrations[0].slug == "initial"


def test_discover_empty_dir(tmp_path: Path) -> None:
    assert discover_migrations(tmp_path) == []


def test_discover_ignores_non_matching_files(tmp_path: Path) -> None:
    (tmp_path / "001_initial.sql").write_text("CREATE TABLE x (id INT);")
    (tmp_path / "README.md").write_text("notes")
    (tmp_path / "002_bogus.sql.bak").write_text("noop")
    assert len(discover_migrations(tmp_path)) == 1


def test_applied_versions_idempotent(tmp_path: Path) -> None:
    db = tmp_path / "store.sqlite"
    s1 = Store.open(db)
    s1.close()
    s2 = Store.open(db)
    try:
        # The set of applied versions matches the number of shipped
        # migrations (at least the initial one and any subsequent ones
        # like 002_add_page_markdown_path.sql).
        expected = sorted(m.version for m in discover_migrations() if m.path.exists())
        assert MigrationRunner(s2.conn).applied_versions() == expected
    finally:
        s2.close()


def test_failed_migration_rolls_back(tmp_path: Path, tmp_store: Store) -> None:
    bad_dir = tmp_path / "migrations"
    bad_dir.mkdir()
    # Use a version that is not already applied by the shipped migrations
    # (001, 002) so the runner considers it pending.
    bad = bad_dir / "999_bad.sql"
    bad.write_text("CREATE TABLE this is not valid SQL;")
    runner = MigrationRunner(tmp_store.conn, directory=bad_dir)
    assert len(runner.pending()) == 1

    from docscraper.core.errors import ConfigError

    with pytest.raises(ConfigError):
        runner.apply()
    # The shipped migrations (001, 002, …) remain applied; the bogus
    # migration does not.
    expected = sorted(m.version for m in discover_migrations() if m.path.exists())
    assert runner.applied_versions() == expected
    assert runner.user_version() == expected[-1]


def test_migration_label() -> None:
    m = Migration(version=42, slug="foo", path=Path("/tmp/042_foo.sql"))
    assert m.label == "042_foo"
