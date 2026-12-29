"""Tests for the AppFlowy export (ZIP/folder layout)."""

from __future__ import annotations

import zipfile
from collections.abc import Callable
from pathlib import Path

from docscraper.core.config import Settings
from docscraper.core.models import Page
from docscraper.export.appflowy import export_appflowy


def test_export_appflowy_zip_layout(
    settings: Settings, make_page: Callable[..., Page], tmp_path: Path
) -> None:
    page = make_page(
        "guia/routing/index.md",
        "---\ntitle: Routing\n---\n\n# Routing\n\nbody\n",
        title="Routing",
    )
    out = tmp_path / "demo.appflowy.zip"

    report, zip_path, size = export_appflowy(
        settings,
        "demo",
        "adhoc",
        [page],
        out_path=out,
    )

    assert report.notes == 1
    assert zip_path == out.resolve()
    assert size > 0
    with zipfile.ZipFile(out) as zf:
        names = set(zf.namelist())
        assert "demo-adhoc/guia/routing.md" in names
        assert "demo-adhoc/_MOC.md" in names
        assert "demo-adhoc/.docscraper-export.json" not in names
        body = zf.read("demo-adhoc/guia/routing.md").decode()
        moc = zf.read("demo-adhoc/_MOC.md").decode()
    assert not body.startswith("---")
    assert body.lstrip().startswith("# Routing")
    assert not moc.startswith("---")


def test_export_appflowy_folder(
    settings: Settings, make_page: Callable[..., Page], tmp_path: Path
) -> None:
    page = make_page("intro/index.md", "# Intro\n")
    out_dir = tmp_path / "appflowy"

    report, zip_path, size = export_appflowy(
        settings,
        "demo",
        "adhoc",
        [page],
        out_dir=out_dir,
    )

    assert zip_path is None and size == 0
    assert (out_dir / "intro.md").is_file()
    assert (out_dir / "_MOC.md").is_file()
    assert not (out_dir / ".docscraper-export.json").exists()
    assert report.written >= 2
