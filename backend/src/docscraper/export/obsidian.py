"""Obsidian export: write the corpus straight into a local vault.

Obsidian has no official API to create notes in bulk; the native
integration is the vault directory itself (Obsidian indexes any
``.md`` under it). This module validates the vault, keeps docscraper's
notes in their own subtree (``<vault>/<subdir>/<tech>/<version>/``), and
delegates the actual rendering/writing to the shared export pipeline.
"""

from __future__ import annotations

import os
import shutil
import tempfile
from pathlib import Path
from typing import TYPE_CHECKING

from docscraper.core.config import Settings
from docscraper.core.errors import ConfigError
from docscraper.core.models import Page
from docscraper.export.archive import zip_directory
from docscraper.export.options import ExportOptions
from docscraper.export.tree import build_export_tree
from docscraper.export.writer import MaterializeReport, materialize

if TYPE_CHECKING:  # pragma: no cover - typing only
    from docscraper.http.client import HttpClient
    from docscraper.store.assets import AssetRepository


def _is_under(root: Path, path: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def validate_vault(vault: Path) -> Path:
    """Return the resolved vault path or raise :class:`ConfigError`."""
    resolved = Path(vault).expanduser().resolve()
    if not resolved.exists() or not resolved.is_dir():
        raise ConfigError(
            f"Obsidian vault is not a directory: {resolved}",
            context={"vault": str(resolved)},
        )
    if resolved == Path(resolved.anchor):
        raise ConfigError(
            "refusing to export into the filesystem root",
            context={"vault": str(resolved)},
        )
    if not os.access(resolved, os.W_OK):
        raise ConfigError(
            f"Obsidian vault is not writable: {resolved}",
            context={"vault": str(resolved)},
        )
    return resolved


def vault_export_root(vault: Path, subdir: str, tech: str, version: str) -> Path:
    """Return (and validate) ``<vault>/<subdir>/<tech>/<version>``."""
    sub = Path(subdir)
    if sub.is_absolute() or ".." in sub.parts:
        raise ConfigError(f"invalid Obsidian subdir: {subdir!r}")
    root = (vault / sub / tech / version).resolve()
    if not _is_under(vault, root):
        raise ConfigError("Obsidian export root escapes the vault")
    return root


def export_to_vault(
    settings: Settings,
    tech: str,
    version: str,
    pages: list[Page],
    *,
    options: ExportOptions,
    vault: Path | None = None,
    subdir: str | None = None,
    http: HttpClient | None = None,
    assets: AssetRepository | None = None,
) -> MaterializeReport:
    """Render ``pages`` and write them into the configured vault."""
    configured = vault if vault is not None else settings.obsidian_vault_path
    if configured is None:
        raise ConfigError(
            "Obsidian vault is not configured (set DOCSCRAPER_OBSIDIAN_VAULT_PATH or --vault)"
        )
    resolved = validate_vault(configured)
    root = vault_export_root(resolved, subdir or settings.obsidian_subdir, tech, version)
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
    return materialize(tree, root, prune=options.prune)


def export_obsidian_zip(
    settings: Settings,
    tech: str,
    version: str,
    pages: list[Page],
    *,
    options: ExportOptions,
    out_path: Path,
    http: HttpClient | None = None,
    assets: AssetRepository | None = None,
) -> tuple[MaterializeReport, int]:
    """Render ``pages`` into a ZIP whose root is ``{tech}-{version}/``."""
    tmp = Path(tempfile.mkdtemp(prefix="docscraper-obsidian-"))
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
        size = zip_directory(tmp, out_path)
        return report, size
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


__all__ = [
    "export_obsidian_zip",
    "export_to_vault",
    "validate_vault",
    "vault_export_root",
]
