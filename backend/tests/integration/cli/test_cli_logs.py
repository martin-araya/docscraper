"""Integration tests for the 'docscraper logs' command."""

from __future__ import annotations

import json
from pathlib import Path

from typer.testing import CliRunner

from docscraper.cli import app


def test_cli_logs_direct_file(tmp_path: Path) -> None:
    log_file = tmp_path / "custom.log"
    log_file.write_text("line1\nline2\nline3\nline4\n", encoding="utf-8")

    runner = CliRunner()
    result = runner.invoke(app, ["logs", str(log_file), "-n", "2"])
    assert result.exit_code == 0
    lines = [item.strip() for item in result.stdout.strip().splitlines() if item.strip()]
    assert lines == ["line3", "line4"]


def test_cli_logs_target_folder(tmp_path: Path) -> None:
    folder = tmp_path / "nextjs"
    folder.mkdir(parents=True)
    log_file = folder / "crawl.log"
    log_file.write_text("[START] Scraping nextjs\n[DONE] Finished\n", encoding="utf-8")

    runner = CliRunner()
    result = runner.invoke(app, ["logs", "nextjs", "-o", str(tmp_path)])
    assert result.exit_code == 0
    assert "[START] Scraping nextjs" in result.stdout
    assert "[DONE] Finished" in result.stdout


def test_cli_logs_ndjson_mode(tmp_path: Path) -> None:
    folder = tmp_path / "actix"
    folder.mkdir(parents=True)
    ndjson_file = folder / "crawl.ndjson"
    entry1 = {"event": "start", "tech": "actix"}
    entry2 = {"event": "fetch", "url": "https://actix.rs"}
    ndjson_file.write_text(f"{json.dumps(entry1)}\n{json.dumps(entry2)}\n", encoding="utf-8")

    runner = CliRunner()
    result = runner.invoke(app, ["logs", "actix", "--json", "-o", str(tmp_path)])
    assert result.exit_code == 0
    lines = [item.strip() for item in result.stdout.strip().splitlines() if item.strip()]
    assert len(lines) == 2
    assert json.loads(lines[0])["event"] == "start"
    assert json.loads(lines[1])["url"] == "https://actix.rs"


def test_cli_logs_missing_target(tmp_path: Path) -> None:
    runner = CliRunner()
    result = runner.invoke(app, ["logs", "nonexistent_tech_xyz", "-o", str(tmp_path)])
    assert result.exit_code == 1
    assert "No log file found" in result.stderr or "No log file found" in result.stdout
