"""Tests for the error-sample pruning used by ``docscraper prune-errors``."""

from __future__ import annotations

import os
import time
from datetime import UTC, datetime
from pathlib import Path

from docscraper.core.capture import prune_error_samples
from docscraper.core.config import Settings
from docscraper.store import Store


def _settings(tmp_path: Path) -> Settings:
    return Settings(
        db_path=tmp_path / "db.sqlite",
        data_dir=tmp_path / "data",
        output_dir=tmp_path / "out",
        error_samples_dir=tmp_path / "errors",
        config_dir=tmp_path / "configs",
    )


def _write_sample(path: Path, payload: bytes, *, age_days: float) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)
    ts = time.time() - age_days * 86400
    os.utime(path, (ts, ts))


def _seed_error(settings: Settings, *, sample_path: Path) -> None:
    store = Store.open(settings.db_path)
    try:
        store.errors.upsert_by_fingerprint(
            fingerprint="fp-kept",
            category="fetch",
            stage="fetch",
            severity="error",
            exception_type="SyntheticError",
            message="synthetic",
            ts=datetime.now(UTC),
            sample_path=str(sample_path),
            new_id="err-1",
        )
    finally:
        store.close()


def test_prune_removes_expired_and_orphan_samples(tmp_path: Path) -> None:
    settings = _settings(tmp_path)
    settings.ensure_paths()
    old = settings.error_samples_dir / "fp-kept" / "old.html.gz"
    new = settings.error_samples_dir / "fp-kept" / "new.html.gz"
    orphan = settings.error_samples_dir / "fp-orphan" / "old.html.gz"
    _write_sample(old, b"old", age_days=40)
    _write_sample(new, b"new", age_days=0)
    _write_sample(orphan, b"orphan", age_days=40)
    _seed_error(settings, sample_path=old)

    report = prune_error_samples(settings, older_than_days=30, dry_run=False)

    assert report["files_deleted"] == 2
    assert report["rows_unlinked"] == 1
    assert not old.exists()
    assert new.exists()
    assert not orphan.exists()
    assert not orphan.parent.exists()

    store = Store.open(settings.db_path)
    try:
        row = store.fetchone("SELECT sample_path FROM errors WHERE id = 'err-1'")
        assert row is not None
        assert row["sample_path"] is None
    finally:
        store.close()


def test_prune_dry_run_keeps_files_and_rows(tmp_path: Path) -> None:
    settings = _settings(tmp_path)
    settings.ensure_paths()
    old = settings.error_samples_dir / "fp-kept" / "old.html.gz"
    _write_sample(old, b"old", age_days=40)
    _seed_error(settings, sample_path=old)

    report = prune_error_samples(settings, older_than_days=30, dry_run=True)

    assert report["files_deleted"] == 1
    assert old.exists()

    store = Store.open(settings.db_path)
    try:
        row = store.fetchone("SELECT sample_path FROM errors WHERE id = 'err-1'")
        assert row is not None
        assert row["sample_path"] == str(old)
    finally:
        store.close()
