"""Unit tests for docscraper top command and SSL CLI options."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

from typer.testing import CliRunner

from docscraper.cli import app
from docscraper.store import Store

runner = CliRunner()


def test_cli_top_help() -> None:
    """Verify docscraper top --help renders options properly."""
    res = runner.invoke(app, ["top", "--help"])
    assert res.exit_code == 0
    assert "--rate" in res.stdout
    assert "--once" in res.stdout
    assert "--db" in res.stdout


def test_cli_top_once_execution(tmp_path: Path) -> None:
    """Verify docscraper top --once executes a single snapshot cleanly."""
    db_file = tmp_path / "top_test.sqlite"
    store = Store.open(db_file)
    store.close()

    res = runner.invoke(app, ["top", "--db", str(db_file), "--once"])
    assert res.exit_code == 0
    assert "docscraper" in res.stdout or "Monitor" in res.stdout


def test_cli_crawl_links_ssl_options_help() -> None:
    """Verify crawl-links has --insecure and --ca-bundle."""
    res = runner.invoke(app, ["crawl-links", "--help"])
    assert res.exit_code == 0
    assert "--insecure" in res.stdout
    assert "--ca-bundle" in res.stdout


def test_cli_run_links_ssl_options_help() -> None:
    """Verify run-links has --insecure and --ca-bundle."""
    res = runner.invoke(app, ["run-links", "--help"])
    assert res.exit_code == 0
    assert "--insecure" in res.stdout
    assert "--ca-bundle" in res.stdout
