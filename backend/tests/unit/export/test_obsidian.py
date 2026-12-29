"""Tests for the Obsidian vault export."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from docscraper.core.config import Settings
from docscraper.core.errors import ConfigError
from docscraper.core.models import Page
from docscraper.export.obsidian import export_to_vault, validate_vault
from docscraper.export.options import ExportOptions


def _options(prune: bool = False) -> ExportOptions:
    return ExportOptions(
        target="obsidian",
        tech="demo",
        version="adhoc",
        keep_frontmatter=True,
        attachment_dir="_attachments",
        prune=prune,
    )


def test_validate_vault_rejects_missing_and_files(tmp_path: Path) -> None:
    with pytest.raises(ConfigError):
        validate_vault(tmp_path / "missing")
    file_path = tmp_path / "file"
    file_path.write_text("x", encoding="utf-8")
    with pytest.raises(ConfigError):
        validate_vault(file_path)


def test_export_to_vault_writes_under_subdir(
    settings: Settings, make_page: Callable[..., Page], tmp_path: Path
) -> None:
    page = make_page("guia/routing/index.md", "# Routing\n")
    vault = tmp_path / "vault"
    vault.mkdir()

    report = export_to_vault(
        settings,
        "demo",
        "adhoc",
        [page],
        options=_options(),
        vault=vault,
    )

    root = vault / "docscraper" / "demo" / "adhoc"
    assert report.root == root.resolve()
    assert (root / "guia" / "routing.md").is_file()
    assert (root / "_MOC.md").is_file()
    # The vault root itself must not receive loose notes.
    assert not (vault / "routing.md").exists()


def test_export_to_vault_uses_settings_path(
    settings: Settings, make_page: Callable[..., Page], tmp_path: Path
) -> None:
    vault = tmp_path / "vault"
    vault.mkdir()
    configured = settings.model_copy(update={"obsidian_vault_path": vault})
    page = make_page("intro/index.md", "# Intro\n")

    export_to_vault(configured, "demo", "adhoc", [page], options=_options())

    assert (vault / "docscraper" / "demo" / "adhoc" / "intro.md").is_file()


def test_export_without_vault_raises(settings: Settings, make_page: Callable[..., Page]) -> None:
    page = make_page("intro/index.md", "# Intro\n")
    with pytest.raises(ConfigError):
        export_to_vault(settings, "demo", "adhoc", [page], options=_options())
