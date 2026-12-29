"""Data types shared by the export targets.

The export pipeline is split in three steps:

1. :mod:`docscraper.export.tree` plans the destination layout and
   renders each page (frontmatter policy, link rewriting, assets).
2. :mod:`docscraper.export.writer` materialises the tree into a
   directory with atomic writes and an idempotency manifest.
3. The target modules (:mod:`~docscraper.export.obsidian`,
   :mod:`~docscraper.export.appflowy`) choose the destination
   (vault directory, ZIP or folder).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class ExportOptions:
    """Target-independent knobs for one corpus export."""

    target: str
    tech: str
    version: str
    keep_frontmatter: bool = True
    attachment_dir: str = "_attachments"
    wikilinks: bool = False
    download_images: bool = False
    include_moc: bool = True
    base_url: str | None = None
    prune: bool = False


@dataclass(frozen=True)
class ExportNote:
    """One rendered Markdown file of the export tree."""

    source_url: str
    title: str
    source_path: Path
    export_rel: Path
    content: bytes


@dataclass
class ExportTree:
    """The fully planned export, ready to be materialised."""

    options: ExportOptions
    export_root: Path
    notes: list[ExportNote] = field(default_factory=list)
    moc: ExportNote | None = None
    assets: list[Path] = field(default_factory=list)
    skipped_sources: list[str] = field(default_factory=list)


__all__ = ["ExportOptions", "ExportNote", "ExportTree"]
