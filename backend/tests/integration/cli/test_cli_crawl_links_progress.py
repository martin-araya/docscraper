"""Integration test for crawl-links progress reporting and artifacts."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from bench.server import local_http_server
from typer.testing import CliRunner

from docscraper.cli import app
from docscraper.core import reset_settings_cache


@pytest.fixture(autouse=True)
def _own_store(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """Crawls are recorded as runs: keep them out of the real store."""
    monkeypatch.setenv("DOCSCRAPER_DB_PATH", str(tmp_path / "store.sqlite"))
    reset_settings_cache()
    yield
    reset_settings_cache()


@pytest.fixture
def mini_docs_server(tmp_path: Path):
    site_dir = tmp_path / "web_root"
    site_dir.mkdir(parents=True, exist_ok=True)

    (site_dir / "index.html").write_text(
        """<!DOCTYPE html>
        <html>
        <head><title>Docs Home</title></head>
        <body>
            <main>
                <h1>Welcome to FastDocs</h1>
                <p>Overview of the system architecture.</p>
                <a href="/guide.html">Getting Started</a>
            </main>
        </body>
        </html>
        """,
        encoding="utf-8",
    )
    (site_dir / "guide.html").write_text(
        """<!DOCTYPE html>
        <html>
        <head><title>Getting Started Guide</title></head>
        <body>
            <main>
                <h1>Getting Started</h1>
                <p>Steps to configure and install.</p>
            </main>
        </body>
        </html>
        """,
        encoding="utf-8",
    )
    with local_http_server(site_dir) as server:
        yield server


def test_cli_crawl_links_progress_and_artifacts(mini_docs_server, tmp_path: Path) -> None:
    out_dir = tmp_path / "out_crawl"
    seed = f"{mini_docs_server.base_url}/index.html"

    runner = CliRunner()
    result = runner.invoke(
        app,
        [
            "crawl-links",
            seed,
            "--output-dir",
            str(out_dir),
            "--scrape",
            "--concurrency",
            "1",
        ],
    )
    assert result.exit_code == 0, f"CLI error: {result.stdout}"
    assert "Initiating concurrent scraping" in result.stdout
    assert "Scraping Summary" in result.stdout
    assert "Log file:" in result.stdout
    assert "Summary (MD):" in result.stdout
    assert "Duration:" in result.stdout

    # Verify artifacts on disk. crawl-links writes directly into out_dir
    # when its name matches the root folder name.
    crawl_folder = (
        out_dir
        if (out_dir / "plan.md").is_file()
        else next(d for d in out_dir.iterdir() if d.is_dir() and d.name != "discovered")
    )

    assert (crawl_folder / "crawl.log").is_file()
    assert (crawl_folder / "crawl.ndjson").is_file()
    assert (crawl_folder / "summary.md").is_file()
    assert (crawl_folder / "summary.json").is_file()
    assert (crawl_folder / "plan.md").is_file()

    # Verify structured summary JSON
    summary_data = json.loads((crawl_folder / "summary.json").read_text(encoding="utf-8"))
    assert "total_planned" in summary_data
    assert summary_data["total_planned"] >= 1
    assert "speed_pages_per_sec" in summary_data


def test_cli_crawl_links_json_summary(mini_docs_server, tmp_path: Path) -> None:
    out_dir = tmp_path / "out_crawl_json"
    seed = f"{mini_docs_server.base_url}/index.html"

    runner = CliRunner()
    result = runner.invoke(
        app,
        [
            "crawl-links",
            seed,
            "--output-dir",
            str(out_dir),
            "--scrape",
            "--concurrency",
            "1",
            "--json",
        ],
    )
    assert result.exit_code == 0
    # Locate JSON block in stdout
    stdout = result.stdout.strip()
    idx = stdout.find("{")
    assert idx != -1
    data = json.loads(stdout[idx:])
    assert data["ok"] is True
    assert "executions" in data
    assert len(data["executions"]) >= 1
    exec0 = data["executions"][0]
    assert "duration_seconds" in exec0
    assert "log_path" in exec0
    assert "summary_md_path" in exec0
    assert "summary_json_path" in exec0
