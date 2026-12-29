"""Tests for the export writer (atomic writes, manifest, prune)."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

from docscraper.core.config import Settings
from docscraper.core.models import Page
from docscraper.export.options import ExportOptions
from docscraper.export.tree import build_export_tree
from docscraper.export.writer import MANIFEST_NAME, materialize


def _options() -> ExportOptions:
    return ExportOptions(target="obsidian", tech="demo", version="adhoc")


def _tree(
    settings: Settings,
    pages: list[Page],
    root: Path,
    options: ExportOptions,
):
    return build_export_tree(
        settings,
        "demo",
        "adhoc",
        pages,
        options=options,
        export_root=root,
    )


def test_materialize_is_idempotent_and_prunes(
    settings: Settings, make_page: Callable[..., Page], tmp_path: Path
) -> None:
    first = make_page("a/index.md", "# A\n")
    second = make_page("b/index.md", "# B\n")
    root = tmp_path / "vault"

    report = materialize(_tree(settings, [first, second], root, _options()), root)
    assert report.written == 3  # a.md, b.md, _MOC.md
    assert (root / "a.md").is_file()
    assert (root / "b.md").is_file()
    assert (root / MANIFEST_NAME).is_file()

    again = materialize(_tree(settings, [first, second], root, _options()), root)
    assert again.written == 0
    assert again.skipped == 3

    pruned = materialize(
        _tree(settings, [first], root, _options()),
        root,
        prune=True,
    )
    assert pruned.pruned == 1
    assert not (root / "b.md").exists()
    assert (root / "a.md").is_file()

    manifest = json.loads((root / MANIFEST_NAME).read_text(encoding="utf-8"))
    assert manifest["target"] == "obsidian"
    assert set(manifest["files"]) == {"a.md", "_MOC.md"}


def test_manifest_is_written_last_and_valid(
    settings: Settings, make_page: Callable[..., Page], tmp_path: Path
) -> None:
    page = make_page("guia/routing/index.md", "# R\n")
    root = tmp_path / "vault"
    materialize(_tree(settings, [page], root, _options()), root)
    data = json.loads((root / MANIFEST_NAME).read_text(encoding="utf-8"))
    assert data["tech"] == "demo"
    assert data["version"] == "adhoc"
    assert "guia/routing.md" in data["files"]
