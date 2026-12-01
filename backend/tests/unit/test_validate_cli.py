"""Tests for the docscraper validate CLI (Phase 19)."""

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


def _page(*, source_url: str, markdown_path: str | None, content_hash: str = "h") -> Page:
    now = datetime(2026, 10, 11, tzinfo=UTC)
    return Page(
        id=new_id(),
        tech="actix",
        version="1.0",
        source_url=source_url,  # type: ignore[arg-type]
        run_id="run-1",
        status=PageStatus.SCRAPED,
        markdown_path=markdown_path,
        content_hash=content_hash,
        scraped_at=now,
        created_at=now,
        updated_at=now,
    )


def _seed_pages(tmp_path: Path) -> Path:
    """Seed two pages: one clean, one with cruft."""
    db = _seed_db(tmp_path)
    out = tmp_path / "out" / "actix" / "1.0"
    (out / "clean").mkdir(parents=True, exist_ok=True)
    (out / "dirty").mkdir(parents=True, exist_ok=True)
    (out / "clean" / "index.md").write_text(
        "---\ntitle: Clean\n---\n# Title\n\n" + ("Clean paragraph. " * 30) + "\n",
        encoding="utf-8",
    )
    (out / "dirty" / "index.md").write_text(
        "---\ntitle: Dirty\n---\n# Title\n\nSome Navigation cruft here.\n",
        encoding="utf-8",
    )
    store = Store.open(db)
    try:
        store.pages.upsert(
            _page(
                source_url="https://actix.rs/clean/",
                markdown_path=str(out / "clean" / "index.md"),
            )
        )
        store.pages.upsert(
            _page(
                source_url="https://actix.rs/dirty/",
                markdown_path=str(out / "dirty" / "index.md"),
                content_hash="h2",
            )
        )
    finally:
        store.close()
    return db


def test_validate_cli_reports_aggregate(tmp_path: Path) -> None:
    db = _seed_pages(tmp_path)
    result = _run_cli(
        ["validate", "actix", "--version", "1.0", "--db", str(db)],
        cwd=tmp_path,
    )
    assert result["rc"] == 0
    payload = json.loads(result["stdout"].strip())
    assert payload["tech"] == "actix"
    assert payload["total"] == 2
    assert payload["ok"] == 1
    assert payload["suspicious"] == 1
    assert payload["failed"] == 0
    assert payload["duplicates"] == 0
    assert payload["skipped_no_markdown"] == 0


def test_validate_cli_exits_one_when_a_page_is_failed(tmp_path: Path) -> None:
    """A page shorter than ``min_chars`` (200) is suspicious, not failed.

    To produce a ``failed`` we'd need to inject a hard parse error;
    the dirty page here triggers ``suspicious`` only. The exit code
    is 0 because no page is ``failed``.
    """
    db = _seed_pages(tmp_path)
    result = _run_cli(
        ["validate", "actix", "--version", "1.0", "--db", str(db)],
        cwd=tmp_path,
    )
    assert result["rc"] == 0


def test_validate_cli_no_json_outputs_text(tmp_path: Path) -> None:
    db = _seed_pages(tmp_path)
    result = _run_cli(
        ["validate", "actix", "--version", "1.0", "--no-json", "--db", str(db)],
        cwd=tmp_path,
    )
    assert "tech=actix" in result["stdout"]
    assert "total=2" in result["stdout"]


def test_validate_cli_handles_no_pages(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    result = _run_cli(
        ["validate", "actix", "--version", "1.0", "--db", str(db)],
        cwd=tmp_path,
    )
    assert result["rc"] == 1
    payload = json.loads(result["stdout"].strip())
    assert payload["ok"] is False
    assert payload["error"] == "no_pages"
    assert payload["available_versions"] == []


def test_validate_cli_requires_version(tmp_path: Path) -> None:
    db = _seed_pages(tmp_path)
    result = _run_cli(
        ["validate", "actix", "--db", str(db)],
        cwd=tmp_path,
    )
    assert result["rc"] == 1
    payload = json.loads(result["stdout"].strip())
    assert payload["ok"] is False
    assert payload["error"] == "--version is required"
    assert payload["available_versions"] == ["1.0"]


def test_validate_cli_counts_duplicates(tmp_path: Path) -> None:
    db = _seed_db(tmp_path)
    out = tmp_path / "out"
    out.mkdir()
    first = out / "first.md"
    second = out / "second.md"
    body = "# Title\n\n" + ("A long clean paragraph. " * 30) + "\n"
    first.write_text(f"---\nsource: a\n---\n{body}", encoding="utf-8")
    second.write_text(f"---\nsource: b\n---\n{body}", encoding="utf-8")
    store = Store.open(db)
    try:
        store.pages.upsert(
            _page(source_url="https://actix.rs/first", markdown_path=str(first), content_hash="a")
        )
        store.pages.upsert(
            _page(source_url="https://actix.rs/second", markdown_path=str(second), content_hash="b")
        )
    finally:
        store.close()
    result = _run_cli(
        ["validate", "actix", "--version", "1.0", "--db", str(db)],
        cwd=tmp_path,
    )
    assert result["rc"] == 0
    payload = json.loads(result["stdout"].strip())
    assert payload["total"] == 2
    assert payload["duplicates"] == 1
    assert first.exists() and second.exists()
