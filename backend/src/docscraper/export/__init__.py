"""File-based export targets (Obsidian, AppFlowy) on top of the shared tree."""

from docscraper.export.appflowy import appflowy_options, export_appflowy
from docscraper.export.obsidian import (
    export_obsidian_zip,
    export_to_vault,
    validate_vault,
    vault_export_root,
)
from docscraper.export.options import ExportNote, ExportOptions, ExportTree
from docscraper.export.tree import build_export_tree
from docscraper.export.writer import MaterializeReport, materialize

__all__ = [
    "ExportNote",
    "ExportOptions",
    "ExportTree",
    "MaterializeReport",
    "appflowy_options",
    "build_export_tree",
    "export_appflowy",
    "export_obsidian_zip",
    "export_to_vault",
    "materialize",
    "validate_vault",
    "vault_export_root",
]
