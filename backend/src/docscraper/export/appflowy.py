"""AppFlowy export: a Markdown tree (ZIP or folder) for its importer.

AppFlowy has no stable public API for creating pages (the open-source
cloud server is archived and the current one is closed-source), but its
app imports Markdown pages. The export therefore mirrors the corpus as
``{tech}-{version}/<section>/<slug>.md`` with the YAML frontmatter
removed and images under ``images/``.
"""

from __future__ import annotations

import shutil
import tempfile
from pathlib import Path
from typing import TYPE_CHECKING

from docscraper.core.config import Settings
from docscraper.core.models import Page
from docscraper.export.archive import zip_directory
from docscraper.export.options import ExportOptions
from docscraper.export.tree import build_export_tree
from docscraper.export.writer import MANIFEST_NAME, MaterializeReport, materialize

if TYPE_CHECKING:  # pragma: no cover - typing only
    from docscraper.http.client import HttpClient
    from docscraper.store.assets import AssetRepository


def appflowy_options(
    tech: str,
    version: str,
    *,
    download_images: bool = False,
    prune: bool = False,
) -> ExportOptions:
    return ExportOptions(
        target="appflowy",
        tech=tech,
        version=version,
        keep_frontmatter=False,
        attachment_dir="images",
        wikilinks=False,
        download_images=download_images,
        include_moc=True,
        prune=prune,
    )


def export_appflowy(
    settings: Settings,
    tech: str,
    version: str,
    pages: list[Page],
    *,
    out_dir: Path | None = None,
    out_path: Path | None = None,
    download_images: bool = False,
    prune: bool = False,
    http: HttpClient | None = None,
    assets: AssetRepository | None = None,
) -> tuple[MaterializeReport, Path | None, int]:
    """Write the AppFlowy tree to ``out_dir`` or to a ZIP at ``out_path``.

    Returns ``(report, zip_path_or_none, zip_bytes)``.
    """
    options = appflowy_options(
        tech,
        version,
        download_images=download_images,
        prune=prune,
    )
    if out_dir is not None:
        root = Path(out_dir).expanduser().resolve()
        tree = build_export_tree(
            settings,
            tech,
            version,
            pages,
            options=options,
            export_root=root,
            http=http,
            assets=assets,
        )
        report = materialize(tree, root, prune=prune)
        # AppFlowy imports every file as a page; the idempotency
        # manifest is docscraper bookkeeping, not content.
        (root / MANIFEST_NAME).unlink(missing_ok=True)
        return report, None, 0

    tmp = Path(tempfile.mkdtemp(prefix="docscraper-appflowy-"))
    try:
        root = tmp / f"{tech}-{version}"
        tree = build_export_tree(
            settings,
            tech,
            version,
            pages,
            options=options,
            export_root=root,
            http=http,
            assets=assets,
        )
        report = materialize(tree, root, prune=False)
        target = out_path or (settings.output_dir / f"{tech}-{version}.appflowy.zip")
        target = Path(target).expanduser().resolve()
        size = zip_directory(
            tmp,
            target,
            exclude=frozenset({f"{tech}-{version}/{MANIFEST_NAME}"}),
        )
        return report, target, size
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


__all__ = ["appflowy_options", "export_appflowy"]
