"""Unit tests for enhanced CLI surface, flags, interactive menu, and layout options."""

from __future__ import annotations

from importlib.metadata import entry_points
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest
from typer.testing import CliRunner

from docscraper import __version__
from docscraper.cli import app
from docscraper.crawl.bundle import generate_documentation_bundle
from docscraper.crawl.plan import build_crawl_plan

runner = CliRunner()


def test_cli_version_flags() -> None:
    """Verify --version, -v, and -V flags output version and exit 0."""
    res_long = runner.invoke(app, ["--version"])
    assert res_long.exit_code == 0
    assert __version__ in res_long.stdout

    res_short_v = runner.invoke(app, ["-v"])
    assert res_short_v.exit_code == 0
    assert __version__ in res_short_v.stdout

    res_upper_v = runner.invoke(app, ["-V"])
    assert res_upper_v.exit_code == 0
    assert __version__ in res_upper_v.stdout


def test_cli_help_panels() -> None:
    """Verify --help and -h produce structured Rich panels."""
    res = runner.invoke(app, ["--help"])
    assert res.exit_code == 0
    assert "🚀 Scraping & Rastreo Principal" in res.stdout
    assert "💻 Interactivo & Utilidades" in res.stdout
    assert "⚙️ Pipeline & Conversión" in res.stdout
    assert "📊 Gestión de Corridas" in res.stdout
    assert "🌐 API & Infraestructura" in res.stdout
    assert "crawl-links" in res.stdout
    assert "crawl-link" in res.stdout
    assert "menu" in res.stdout

    # Test short -h
    res_h = runner.invoke(app, ["-h"])
    assert res_h.exit_code == 0
    assert "🚀 Scraping & Rastreo Principal" in res_h.stdout


def test_cli_no_args_non_interactive() -> None:
    """In non-interactive environments, running with no args prints help and exits cleanly."""
    res = runner.invoke(app, [])
    assert res.exit_code == 0
    assert "Usage: " in res.stdout
    assert "crawl-links" in res.stdout


@pytest.mark.parametrize("command", ["init", "menu"])
def test_cli_commands_that_open_the_app(command: str) -> None:
    with patch("docscraper.tui.run_tui") as mock_menu:
        res = runner.invoke(app, [command])
        assert res.exit_code == 0
        mock_menu.assert_called_once()


def test_both_spellings_are_installed() -> None:
    scripts = {e.name: e.value for e in entry_points(group="console_scripts")}
    assert scripts["docscraper"] == scripts["docscrapper"] == "docscraper.cli:app"


def test_crawl_links_help_layout_options() -> None:
    """Verify crawl-links and crawl-link expose layout, flat, and bundle options."""
    res = runner.invoke(app, ["crawl-links", "--help"])
    assert res.exit_code == 0
    assert "--layout" in res.stdout
    assert "--flat" in res.stdout
    assert "--bundle" in res.stdout


def test_documentation_bundle_generation(tmp_path: Path) -> None:
    """Verify that generate_documentation_bundle compiles pages with a TOC."""
    seed = "https://example.com/docs"
    urls = [
        "https://example.com/docs",
        "https://example.com/docs/guide",
        "https://example.com/docs/api",
    ]
    plan = build_crawl_plan(seed, urls, layout_mode="flat")

    # Create dummy markdown files in tmp_path
    for p in plan.pages:
        target_file = tmp_path / p.target_file
        target_file.parent.mkdir(parents=True, exist_ok=True)
        target_file.write_text(
            f"# Page Title for {p.relative_path or 'index'}\n\nContent for {p.url}.\n",
            encoding="utf-8",
        )

    bundle_path = generate_documentation_bundle(tmp_path, plan, output_filename="test_bundle.md")
    assert bundle_path.is_file()

    content = bundle_path.read_text(encoding="utf-8")
    assert "# Example Documentation" in content
    assert "## Table of Contents" in content
    assert "[Page Title for index](#" in content
    assert "[Page Title for guide](#" in content
    assert "Content for https://example.com/docs/guide." in content
