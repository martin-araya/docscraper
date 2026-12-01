"""Tests for the paths, logs and new-adapter CLI helpers."""

from __future__ import annotations

import json
import os
from pathlib import Path

import pytest
from typer.testing import CliRunner

from docscraper.cli import app

runner = CliRunner()

pytestmark = pytest.mark.usefixtures("_isolate_core_state")


def _env(tmp_path: Path) -> dict[str, str]:
    env = os.environ.copy()
    env.update(
        {
            "DOCSCRAPER_SKIP_LOG_CONFIG": "1",
            "DOCSCRAPER_OUTPUT_DIR": str(tmp_path / "out"),
            "DOCSCRAPER_DATA_DIR": str(tmp_path / "data"),
            "DOCSCRAPER_DB_PATH": str(tmp_path / "data" / "store.sqlite"),
            "DOCSCRAPER_CONFIG_DIR": str(tmp_path / "configs"),
        }
    )
    return env


def test_paths_json_resolves_output_and_db(tmp_path: Path) -> None:
    result = runner.invoke(app, ["paths", "--json"], env=_env(tmp_path))
    assert result.exit_code == 0, result.stdout
    data = json.loads(result.stdout)
    assert data["output_dir"] == str((tmp_path / "out").resolve())
    assert data["db_path"] == str((tmp_path / "data" / "store.sqlite").resolve())
    assert data["logs_dir"] == str((tmp_path / "out" / "runs").resolve())
    assert data["latest_runs"] == []


def test_paths_human_lists_key_paths(tmp_path: Path) -> None:
    result = runner.invoke(app, ["paths"], env=_env(tmp_path))
    assert result.exit_code == 0, result.stdout
    assert "output_dir:" in result.stdout
    assert "db_path:" in result.stdout


def test_logs_uses_output_dir_by_default(tmp_path: Path) -> None:
    out = tmp_path / "out"
    log_dir = out / "runs" / "run-abc"
    log_dir.mkdir(parents=True)
    (log_dir / "log.txt").write_text("line one\nline two\n", encoding="utf-8")
    result = runner.invoke(app, ["logs", "run-abc", "--lines", "10"], env=_env(tmp_path))
    assert result.exit_code == 0, result.stdout
    assert "line one" in result.stdout
    assert "line two" in result.stdout


def test_new_adapter_creates_scaffold(tmp_path: Path) -> None:
    output_dir = tmp_path / "configs" / "sites"
    fixtures = tmp_path / "fixtures"
    tests = tmp_path / "tests"
    args = [
        "new-adapter",
        "demo",
        "--output-dir",
        str(output_dir),
        "--fixtures-dir",
        str(fixtures),
        "--tests-dir",
        str(tests),
        "--name",
        "Demo",
        "--base-url",
        "https://demo.example.com/",
    ]
    result = runner.invoke(app, args, env=_env(tmp_path))
    assert result.exit_code == 0, result.stdout
    data = json.loads(result.stdout)
    assert data["ok"] is True
    assert Path(data["config_path"]).is_file()
    assert Path(data["fixture_path"]).is_file()
    assert Path(data["unit_test_path"]).is_file()
    assert Path(data["integration_test_path"]).is_file()

    second = runner.invoke(app, args, env=_env(tmp_path))
    assert second.exit_code == 0, second.stdout
    second_data = json.loads(second.stdout)
    assert len(second_data["skipped_existing"]) == 4

    forced = runner.invoke(app, [*args, "--force"], env=_env(tmp_path))
    assert forced.exit_code == 0, forced.stdout
    forced_data = json.loads(forced.stdout)
    assert forced_data["skipped_existing"] == []
