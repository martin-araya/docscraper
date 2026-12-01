"""Tests for the ``resolve-version`` CLI subcommand."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from docscraper.cli import app

runner = CliRunner()


def test_resolve_version_help() -> None:
    result = runner.invoke(
        app, ["resolve-version", "--help"], env={"DOCSCRAPER_SKIP_LOG_CONFIG": "1"}
    )
    assert result.exit_code == 0
    assert "--config" in result.stdout


def test_resolve_version_missing_config(tmp_path: Path) -> None:
    result = runner.invoke(
        app,
        ["resolve-version", "react", "--config", str(tmp_path / "missing.yaml")],
        env={"DOCSCRAPER_SKIP_LOG_CONFIG": "1"},
    )
    assert result.exit_code == 1
    payload = json.loads(result.stdout.strip())
    assert payload["ok"] is False
    assert "config not found" in payload["error"]
