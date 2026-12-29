"""Smoke test for Phase 1 acceptance."""

from __future__ import annotations

from importlib.metadata import metadata, version
from pathlib import Path

import docscraper
from docscraper import cli


def test_package_version_is_string() -> None:
    assert isinstance(docscraper.__version__, str)
    assert docscraper.__version__ == version("docscraper")


def test_cli_module_exposes_typer_app() -> None:
    assert hasattr(cli, "app")
    assert cli.app.info.help is not None


def test_the_package_ships_the_repository_license() -> None:
    backend = Path(__file__).resolve().parents[1]
    shipped = (backend / "LICENSE").read_text(encoding="utf-8")
    assert shipped == (backend.parent / "LICENSE").read_text(encoding="utf-8")
    assert metadata("docscraper")["License-Expression"] == "PolyForm-Noncommercial-1.0.0"
