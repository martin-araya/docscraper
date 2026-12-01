"""Smoke test for Phase 1 acceptance."""

from __future__ import annotations

import docscraper
from docscraper import cli


def test_package_version_is_string() -> None:
    assert isinstance(docscraper.__version__, str)
    assert docscraper.__version__ == "0.0.1"


def test_cli_module_exposes_typer_app() -> None:
    assert hasattr(cli, "app")
    assert cli.app.info.help is not None
