"""Tests for the new CLI subcommands (Fase 35): list, status, cancel."""

from __future__ import annotations

import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path

import pytest

from docscraper.core.models import Run, RunStage, RunStatus, new_id, utcnow
from docscraper.store import Store
from docscraper.store.migrations import MigrationRunner


def _run_cli(
    *args: str,
    db_path: Path,
    output_dir: Path,
    data_dir: Path,
    timeout: int = 30,
) -> subprocess.CompletedProcess[str]:
    env = {
        **os.environ,
        "DOCSCRAPER_SKIP_LOG_CONFIG": "1",
        "DOCSCRAPER_DB_PATH": str(db_path),
        "DOCSCRAPER_OUTPUT_DIR": str(output_dir),
        "DOCSCRAPER_DATA_DIR": str(data_dir),
        "PYTHONPATH": "src",
    }
    return subprocess.run(
        [sys.executable, "-m", "docscraper", *args],
        capture_output=True,
        text=True,
        env=env,
        check=False,
        timeout=timeout,
    )


def _seed_db(tmp_path: Path) -> Path:
    db = tmp_path / "store.sqlite"
    db.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db))
    try:
        MigrationRunner(conn).apply()
    finally:
        conn.close()
    return db


def _make_run(
    store: Store,
    *,
    tech: str = "actix",
    version: str = "1.0",
    status: RunStatus = RunStatus.SUCCEEDED,
) -> Run:
    now = utcnow()
    run = Run(
        id=new_id(),
        tech=tech,
        version=version,
        stages=list(RunStage),
        force=False,
        limit=None,
        status=status,
        created_at=now,
        updated_at=now,
    )
    store.runs.create(run)
    return run


# ---------------------------------------------------------------------------
# list
# ---------------------------------------------------------------------------


def test_list_empty(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    out = tmp_path / "out"
    data = tmp_path / "data"
    r = _run_cli("list", db_path=db, output_dir=out, data_dir=data)
    assert r.returncode == 0, r.stderr
    payload = json.loads(r.stdout.strip())
    assert payload["count"] == 0
    assert payload["items"] == []


def test_list_returns_runs(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        a = _make_run(store, tech="actix")
        b = _make_run(store, tech="react")
    finally:
        store.close()
    r = _run_cli("list", db_path=db, output_dir=tmp_path / "out", data_dir=tmp_path / "data")
    assert r.returncode == 0, r.stderr
    payload = json.loads(r.stdout.strip())
    assert payload["count"] == 2
    ids = {item["id"] for item in payload["items"]}
    assert {a.id, b.id} == ids


def test_list_filters_by_tech(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        a = _make_run(store, tech="actix")
        _make_run(store, tech="react")
    finally:
        store.close()
    r = _run_cli(
        "list",
        "--tech",
        "actix",
        db_path=db,
        output_dir=tmp_path / "out",
        data_dir=tmp_path / "data",
    )
    assert r.returncode == 0
    payload = json.loads(r.stdout.strip())
    assert payload["count"] == 1
    assert payload["items"][0]["id"] == a.id


def test_list_filters_by_status(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        a = _make_run(store, status=RunStatus.QUEUED)
        _make_run(store, status=RunStatus.SUCCEEDED)
    finally:
        store.close()
    r = _run_cli(
        "list",
        "--status",
        "queued",
        db_path=db,
        output_dir=tmp_path / "out",
        data_dir=tmp_path / "data",
    )
    assert r.returncode == 0
    payload = json.loads(r.stdout.strip())
    assert payload["count"] == 1
    assert payload["items"][0]["id"] == a.id


def test_list_invalid_status(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    r = _run_cli(
        "list",
        "--status",
        "bogus",
        db_path=db,
        output_dir=tmp_path / "out",
        data_dir=tmp_path / "data",
    )
    assert r.returncode == 2


def test_list_no_json_table(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        _make_run(store, tech="actix")
    finally:
        store.close()
    r = _run_cli(
        "list", "--no-json", db_path=db, output_dir=tmp_path / "out", data_dir=tmp_path / "data"
    )
    assert r.returncode == 0
    assert "actix" in r.stdout


# ---------------------------------------------------------------------------
# status
# ---------------------------------------------------------------------------


def test_status_json(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        run = _make_run(store, tech="actix", version="2.0")
    finally:
        store.close()
    r = _run_cli(
        "status", run.id, db_path=db, output_dir=tmp_path / "out", data_dir=tmp_path / "data"
    )
    assert r.returncode == 0, r.stderr
    payload = json.loads(r.stdout.strip())
    assert payload["id"] == run.id
    assert payload["tech"] == "actix"
    assert payload["version"] == "2.0"
    assert "pages" in payload
    assert "last_events" in payload


def test_status_not_found(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    r = _run_cli(
        "status", "no-such", db_path=db, output_dir=tmp_path / "out", data_dir=tmp_path / "data"
    )
    assert r.returncode == 1


def test_status_failed_exits_1(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        run = _make_run(store, status=RunStatus.FAILED)
    finally:
        store.close()
    r = _run_cli(
        "status", run.id, db_path=db, output_dir=tmp_path / "out", data_dir=tmp_path / "data"
    )
    assert r.returncode == 1


# ---------------------------------------------------------------------------
# cancel
# ---------------------------------------------------------------------------


def test_cancel_queued(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        run = _make_run(store, status=RunStatus.QUEUED)
    finally:
        store.close()
    r = _run_cli(
        "cancel", run.id, db_path=db, output_dir=tmp_path / "out", data_dir=tmp_path / "data"
    )
    assert r.returncode == 0, r.stderr
    payload = json.loads(r.stdout.strip())
    assert payload["status"] == "cancelled"
    store = Store.open(db)
    try:
        assert store.runs.get(run.id).status is RunStatus.CANCELLED
    finally:
        store.close()


def test_cancel_already_finished(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    try:
        run = _make_run(store, status=RunStatus.SUCCEEDED)
    finally:
        store.close()
    r = _run_cli(
        "cancel", run.id, db_path=db, output_dir=tmp_path / "out", data_dir=tmp_path / "data"
    )
    assert r.returncode == 1


def test_cancel_not_found(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    r = _run_cli(
        "cancel", "no-such", db_path=db, output_dir=tmp_path / "out", data_dir=tmp_path / "data"
    )
    assert r.returncode == 1
