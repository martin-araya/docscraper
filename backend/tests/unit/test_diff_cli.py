"""Tests for the docscraper diff CLI (Phase 18)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

from docscraper.core.models import Page, PageStatus, new_id
from docscraper.store import Store


def _seed_db(tmp_path: Path) -> Path:
    """Create a fresh DB with migrations applied."""
    db = tmp_path / "store.sqlite"
    db.parent.mkdir(parents=True, exist_ok=True)
    from docscraper.store.migrations import MigrationRunner

    conn = __import__("sqlite3").connect(str(db))
    try:
        MigrationRunner(conn).apply()
    finally:
        conn.close()
    return db


def _run_cli(args: list[str], cwd: Path) -> dict[str, object]:
    env = os.environ.copy()
    env["DOCSCRAPER_SKIP_LOG_CONFIG"] = "1"
    proc = subprocess.run(
        [sys.executable, "-m", "docscraper", *args],
        cwd=cwd,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    return {
        "rc": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
    }


def _seed_two_runs(tmp_path: Path) -> Path:
    db = _seed_db(tmp_path)
    store = Store.open(db)
    now = datetime(2026, 10, 11, tzinfo=UTC)
    try:
        # Run A: 2 pages with one common content_hash
        a1 = Page(
            id=new_id(),
            tech="actix",
            version="1.0",
            source_url="https://actix.rs/a/",  # type: ignore[arg-type]
            run_id="run-a",
            status=PageStatus.SCRAPED,
            content_hash="hash-a1",
            scraped_at=now,
            created_at=now,
            updated_at=now,
        )
        a2 = Page(
            id=new_id(),
            tech="actix",
            version="1.0",
            source_url="https://actix.rs/b/",  # type: ignore[arg-type]
            run_id="run-a",
            status=PageStatus.SCRAPED,
            content_hash="hash-b",
            scraped_at=now,
            created_at=now,
            updated_at=now,
        )
        # Run B: a1 same hash, a2 changed, c added, d removed (b not in B)
        b1 = Page(
            id=new_id(),
            tech="actix",
            version="1.0",
            source_url="https://actix.rs/a/",  # type: ignore[arg-type]
            run_id="run-b",
            status=PageStatus.SCRAPED,
            content_hash="hash-a1",
            scraped_at=now,
            created_at=now,
            updated_at=now,
        )
        b2 = Page(
            id=new_id(),
            tech="actix",
            version="1.0",
            source_url="https://actix.rs/b/",  # type: ignore[arg-type]
            run_id="run-b",
            status=PageStatus.SCRAPED,
            content_hash="hash-b-changed",
            scraped_at=now,
            created_at=now,
            updated_at=now,
        )
        c = Page(
            id=new_id(),
            tech="actix",
            version="1.0",
            source_url="https://actix.rs/c/",  # type: ignore[arg-type]
            run_id="run-b",
            status=PageStatus.SCRAPED,
            content_hash="hash-c",
            scraped_at=now,
            created_at=now,
            updated_at=now,
        )
        store.pages.upsert(a1)
        store.pages.upsert(a2)
        store.pages.upsert(b1)
        store.pages.upsert(b2)
        store.pages.upsert(c)
    finally:
        store.close()
    return db


def test_diff_cli_reports_changed_pages(tmp_path: Path) -> None:
    db = _seed_two_runs(tmp_path)
    result = _run_cli(
        ["diff", "--db", str(db), "run-a", "run-b"],
        cwd=tmp_path,
    )
    assert result["rc"] == 1, f"expected exit 1, got {result['rc']}: {result['stderr']}"
    payload = json.loads(result["stdout"].strip())
    assert payload["run_a"] == "run-a"
    assert payload["run_b"] == "run-b"
    # a1 is unchanged (hash-a1 == hash-a1).
    # a2 → b2 is modified.
    # c is added.
    # d is removed.
    assert len(payload["added"]) == 1
    assert payload["added"][0]["source_url"] == "https://actix.rs/c/"
    assert len(payload["modified"]) == 1
    assert payload["modified"][0]["source_url"] == "https://actix.rs/b/"
    assert payload["unchanged"] == 1


def test_diff_cli_empty_diff_exits_zero(tmp_path: Path) -> None:
    """Two runs with identical content exit 0."""
    db = _seed_db(tmp_path)
    store = Store.open(db)
    now = datetime(2026, 10, 11, tzinfo=UTC)
    try:
        for run_id in ("run-a", "run-b"):
            store.pages.upsert(
                Page(
                    id=new_id(),
                    tech="actix",
                    version="1.0",
                    source_url="https://actix.rs/x/",  # type: ignore[arg-type]
                    run_id=run_id,
                    status=PageStatus.SCRAPED,
                    content_hash="h",
                    scraped_at=now,
                    created_at=now,
                    updated_at=now,
                )
            )
    finally:
        store.close()
    result = _run_cli(
        ["diff", "--db", str(db), "run-a", "run-b"],
        cwd=tmp_path,
    )
    assert result["rc"] == 0
    payload = json.loads(result["stdout"].strip())
    assert payload["added"] == []
    assert payload["removed"] == []
    assert payload["modified"] == []
    assert payload["unchanged"] == 1


def test_diff_cli_no_json_outputs_text(tmp_path: Path) -> None:
    db = _seed_two_runs(tmp_path)
    result = _run_cli(
        ["diff", "--db", str(db), "run-a", "run-b", "--no-json"],
        cwd=tmp_path,
    )
    assert "added=" in result["stdout"]
    assert "run_a=" in result["stdout"]
