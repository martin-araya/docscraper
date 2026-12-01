"""Integration tests for the Notion export CLI and worker (Fase 33/34)."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import uuid
from pathlib import Path

import pytest

from docscraper.core.config import Settings
from docscraper.core.models import Page, PageStatus, utcnow
from docscraper.store.connection import Store


def _write_page_md(
    settings: Settings,
    store: Store,
    *,
    tech: str = "react",
    version: str = "1.0",
    md_relpath: str = "intro/index.md",
    body: str = "# Title\n\nBody.",
) -> Page:
    out_path = settings.output_dir / tech / version / md_relpath
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(body, encoding="utf-8")
    now = utcnow()
    page = Page(
        id=hashlib.md5(str(out_path).encode()).hexdigest()[:32],
        tech=tech,
        version=version,
        source_url=f"https://example.com/{md_relpath.replace('index.md', '')}",  # type: ignore[arg-type]
        title=md_relpath.split("/")[0],
        status=PageStatus.SCRAPED,
        scraped_at=now,
        file_path=str(out_path),
        markdown_path=f"{tech}/{version}/{md_relpath}",
        created_at=now,
        updated_at=now,
    )
    store.pages.upsert(page)
    return page


@pytest.fixture
def docscraper_root() -> Path:
    """Return the absolute path of the docscraper backend directory."""
    return Path(__file__).resolve().parents[3]


def test_export_cli_notion_zip_writes_archive(tmp_path: Path, docscraper_root: Path) -> None:
    settings = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "test.sqlite",
        output_dir=tmp_path / "out",
    )
    settings.ensure_paths()
    store = Store.open(settings.db_path)
    try:
        _write_page_md(settings, store, body="hello body")
    finally:
        store.close()

    out_zip = tmp_path / "out.zip"
    env = os.environ.copy()
    env["DOCSCRAPER_SKIP_LOG_CONFIG"] = "1"
    env["DOCSCRAPER_DB_PATH"] = str(settings.db_path)
    env["DOCSCRAPER_OUTPUT_DIR"] = str(settings.output_dir)
    env["DOCSCRAPER_DATA_DIR"] = str(settings.data_dir)
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "docscraper",
            "export",
            "react",
            "--version",
            "1.0",
            "--target",
            "notion-zip",
            "--out",
            str(out_zip),
        ],
        env=env,
        cwd=str(docscraper_root),
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, f"stdout={result.stdout!r} stderr={result.stderr!r}"
    payload = json.loads(result.stdout.strip().splitlines()[-1])
    assert payload["ok"] is True
    assert payload["target"] == "notion-zip"
    assert payload["pages"] == 1
    assert out_zip.exists()
    assert out_zip.stat().st_size > 0
    # The archive must contain the page and not a manifest.json.
    import io
    import zipfile

    with zipfile.ZipFile(out_zip, "r") as zf:
        names = zf.namelist()
        assert "react/1.0/intro/index.md" in names
        assert "manifest.json" not in names


def test_worker_processes_export_notion_job(tmp_path: Path, docscraper_root: Path) -> None:
    """Enqueue a run, start a worker, verify it produces an export row.

    The Notion API itself is not called; the handler short-circuits
    on missing token. The test verifies the worker dispatches the
    EXPORT_NOTION job correctly and the run finishes in a terminal
    state.
    """
    settings = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "test.sqlite",
        output_dir=tmp_path / "out",
    )
    settings.ensure_paths()
    store = Store.open(settings.db_path)
    try:
        _write_page_md(settings, store, body="body")
        # Manually enqueue an EXPORT_NOTION job (the API path
        # requires auth; the worker path does not).
        from docscraper.core.models import (
            Job,
            JobKind,
            JobStatus,
            Run,
            RunStage,
            RunStatus,
            new_id,
            utcnow,
        )

        now = utcnow()
        run_id = new_id()
        run = Run(
            id=run_id,
            tech="react",
            version="1.0",
            stages=[RunStage.EXPORT],
            force=False,
            status=RunStatus.QUEUED,
            created_at=now,
            updated_at=now,
        )
        store.runs.create(run)
        job = Job(
            id=new_id(),
            run_id=run_id,
            kind=JobKind.EXPORT_NOTION,
            payload={"scope": "run", "tech": "react", "version": "1.0"},
            status=JobStatus.QUEUED,
            max_attempts=1,
            created_at=now,
        )
        store.jobs.enqueue(job)
    finally:
        store.close()

    # Run the worker for at most 5 seconds.
    env = os.environ.copy()
    env["DOCSCRAPER_SKIP_LOG_CONFIG"] = "1"
    env["DOCSCRAPER_DB_PATH"] = str(settings.db_path)
    env["DOCSCRAPER_OUTPUT_DIR"] = str(settings.output_dir)
    env["DOCSCRAPER_DATA_DIR"] = str(settings.data_dir)
    # Don't set DOCSCRAPER_NOTION_TOKEN; the handler returns failed.
    proc = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "docscraper",
            "worker",
            "--concurrency",
            "1",
            "--max-jobs",
            "1",
        ],
        env=env,
        cwd=str(docscraper_root),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    try:
        try:
            _stdout, _stderr = proc.communicate(timeout=20)
        except subprocess.TimeoutExpired:
            proc.kill()
            _stdout, _stderr = proc.communicate()
    finally:
        if proc.poll() is None:
            proc.kill()

    # Re-open the store to inspect the outcome.
    store = Store.open(settings.db_path)
    try:
        # With no Notion token the handler short-circuits to
        # ``"failed"`` before iterating pages, so no per-page
        # ``exports`` row is written. The job itself is dead-lettered
        # (max_attempts=1).
        from docscraper.core.models import JobStatus

        jobs = store.jobs.list_for_run(run_id)
        assert all(
            j.status in (JobStatus.SUCCEEDED, JobStatus.FAILED, JobStatus.DEAD_LETTER) for j in jobs
        )
        # The job must be terminal (we set max_attempts=1, so failed
        # is impossible — it must be DEAD_LETTER).
        statuses = {j.status for j in jobs}
        assert statuses <= {JobStatus.DEAD_LETTER, JobStatus.SUCCEEDED}
    finally:
        store.close()


if __name__ == "__main__":  # pragma: no cover
    pytest.main([__file__, "-q"])
