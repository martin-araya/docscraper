"""Pick the directory the TUI works in.

docscraper resolves ``./out``, ``./.data`` and ``./configs`` against the
current directory. That suits a project checkout, but an installed app may
be opened anywhere, so outside a project the TUI moves to ``~/docscraper``
instead of scattering folders around.
"""

from __future__ import annotations

import os
from pathlib import Path

_ENV_OVERRIDES = ("DOCSCRAPER_DB_PATH", "DOCSCRAPER_OUTPUT_DIR", "DOCSCRAPER_DATA_DIR")


def is_workspace(directory: Path) -> bool:
    """Whether ``directory`` already holds docscraper data or configs."""
    return (directory / "configs" / "sites").is_dir() or (directory / ".data").is_dir()


def choose_workspace(cwd: Path, home: Path) -> Path:
    """Return the directory to work in, without creating anything."""
    if is_workspace(cwd) or any(os.environ.get(name) for name in _ENV_OVERRIDES):
        return cwd
    return home / "docscraper"


__all__ = ["choose_workspace", "is_workspace"]
