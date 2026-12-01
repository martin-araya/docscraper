"""Tests for the CLI surface (Fase 2 acceptance: all subcommands have --help)."""

from __future__ import annotations

import pytest
from typer.testing import CliRunner

from docscraper import __version__
from docscraper.cli import app

runner = CliRunner()

pytestmark = pytest.mark.usefixtures("_isolate_core_state")


@pytest.fixture
def cli_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DOCSCRAPER_SKIP_LOG_CONFIG", "1")


def _result(result) -> None:
    if result.exit_code != 0:
        raise AssertionError(f"unexpected exit {result.exit_code}; stdout={result.stdout!r}")


def test_root_help_lists_all_subcommands(cli_env: None) -> None:
    result = runner.invoke(app, ["--help"], env={"DOCSCRAPER_SKIP_LOG_CONFIG": "1"})
    _result(result)
    for name in ("version", "discover", "fetch", "convert", "export", "run", "worker", "serve"):
        assert name in result.stdout


def test_root_version_flag(cli_env: None) -> None:
    # The root --version flag is provided by the ``version`` subcommand.
    # Typer auto-generates ``--help`` and ``--install-completion``; the
    # version subcommand is the canonical entry point.
    result = runner.invoke(app, ["version"], env={"DOCSCRAPER_SKIP_LOG_CONFIG": "1"})
    _result(result)
    assert __version__ in result.stdout


def test_version_subcommand(cli_env: None) -> None:
    result = runner.invoke(app, ["version"], env={"DOCSCRAPER_SKIP_LOG_CONFIG": "1"})
    _result(result)
    assert result.stdout.strip() == __version__


def test_discover_help(cli_env: None) -> None:
    result = runner.invoke(app, ["discover", "--help"], env={"DOCSCRAPER_SKIP_LOG_CONFIG": "1"})
    _result(result)
    assert "--version" in result.stdout
    assert "--config" in result.stdout
    assert "--full" in result.stdout


def test_fetch_help(cli_env: None) -> None:
    result = runner.invoke(app, ["fetch", "--help"], env={"DOCSCRAPER_SKIP_LOG_CONFIG": "1"})
    _result(result)
    assert "--version" in result.stdout
    assert "--force" in result.stdout
    assert "--no-robots" in result.stdout


def test_convert_help(cli_env: None) -> None:
    result = runner.invoke(app, ["convert", "--help"], env={"DOCSCRAPER_SKIP_LOG_CONFIG": "1"})
    _result(result)
    assert "--version" in result.stdout
    assert "--limit" in result.stdout


def test_export_help(cli_env: None) -> None:
    result = runner.invoke(app, ["export", "--help"], env={"DOCSCRAPER_SKIP_LOG_CONFIG": "1"})
    _result(result)
    assert "--version" in result.stdout
    assert "--target" in result.stdout


def test_run_help(cli_env: None) -> None:
    result = runner.invoke(app, ["run", "--help"], env={"DOCSCRAPER_SKIP_LOG_CONFIG": "1"})
    _result(result)
    assert "--stages" in result.stdout
    assert "--force" in result.stdout
    assert "--limit" in result.stdout
    assert "--idempotency-key" in result.stdout


def test_worker_help(cli_env: None) -> None:
    result = runner.invoke(app, ["worker", "--help"], env={"DOCSCRAPER_SKIP_LOG_CONFIG": "1"})
    _result(result)
    assert "--concurrency" in result.stdout
    assert "--max-jobs" in result.stdout


def test_serve_help(cli_env: None) -> None:
    result = runner.invoke(app, ["serve", "--help"], env={"DOCSCRAPER_SKIP_LOG_CONFIG": "1"})
    _result(result)
    assert "--host" in result.stdout
    assert "--port" in result.stdout
    assert "--workers" in result.stdout
    assert "--processes" in result.stdout


def test_stub_subcommand_prints_not_implemented(cli_env: None) -> None:
    # discover, fetch, convert and export are real subcommands.
    # ``export`` is now a real implementation (Fases 32-34): the
    # default target is ``notion-zip`` and it requires a populated
    # store, so a run with no pages exits 1 with a JSON error. The
    # JSON output is the new contract; the old "not implemented"
    # stub was removed in Bloque I.
    import json

    result = runner.invoke(
        app,
        ["export", "rust", "--target", "notion-zip"],
        env={"DOCSCRAPER_SKIP_LOG_CONFIG": "1"},
    )
    assert result.exit_code != 0
    payload = json.loads(result.stdout.splitlines()[-1])
    assert payload["ok"] is False
    assert "no pages" in payload["error"]


def test_run_subcommand_with_idempotency_key(cli_env: None, tmp_path) -> None:
    import json
    import os

    monkey = os.environ.copy()
    monkey["DOCSCRAPER_DB_PATH"] = str(tmp_path / "store.sqlite")
    monkey["DOCSCRAPER_OUTPUT_DIR"] = str(tmp_path / "out")
    monkey["DOCSCRAPER_DATA_DIR"] = str(tmp_path / "data")
    result = runner.invoke(
        app,
        [
            "run",
            "actix",
            "--version",
            "1.0",
            "--idempotency-key",
            "abc-123",
            "--force",
            "--limit",
            "10",
        ],
        env=monkey,
    )
    _result(result)
    payload = json.loads(result.stdout.strip().splitlines()[-1])
    assert "run_id" in payload
    assert payload["status"] == "queued"


def test_fetch_requires_version(cli_env: None, tmp_path) -> None:
    import json

    monkey = {
        "DOCSCRAPER_SKIP_LOG_CONFIG": "1",
        "DOCSCRAPER_DB_PATH": str(tmp_path / "store.sqlite"),
        "DOCSCRAPER_OUTPUT_DIR": str(tmp_path / "out"),
    }
    result = runner.invoke(app, ["fetch", "actix", "https://example.com"], env=monkey)
    assert result.exit_code == 1
    assert json.loads(result.stdout.strip()) == {"ok": False, "error": "--version is required"}


def test_convert_requires_version(cli_env: None, tmp_path) -> None:
    import json

    src = tmp_path / "out"
    src.mkdir()
    monkey = {
        "DOCSCRAPER_SKIP_LOG_CONFIG": "1",
        "DOCSCRAPER_DB_PATH": str(tmp_path / "store.sqlite"),
        "DOCSCRAPER_OUTPUT_DIR": str(src),
    }
    result = runner.invoke(app, ["convert", "actix"], env=monkey)
    assert result.exit_code == 1
    assert json.loads(result.stdout.strip()) == {"ok": False, "error": "--version is required"}


def test_run_requires_version(cli_env: None, tmp_path) -> None:
    import json

    monkey = {
        "DOCSCRAPER_SKIP_LOG_CONFIG": "1",
        "DOCSCRAPER_DB_PATH": str(tmp_path / "store.sqlite"),
        "DOCSCRAPER_OUTPUT_DIR": str(tmp_path / "out"),
    }
    result = runner.invoke(app, ["run", "actix"], env=monkey)
    assert result.exit_code == 1
    assert json.loads(result.stdout.strip()) == {"ok": False, "error": "--version is required"}


def test_required_argument_missing(cli_env: None) -> None:
    result = runner.invoke(app, ["discover"], env={"DOCSCRAPER_SKIP_LOG_CONFIG": "1"})
    assert result.exit_code != 0
