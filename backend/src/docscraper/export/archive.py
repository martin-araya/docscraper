"""ZIP helpers for the file-based export targets."""

from __future__ import annotations

import zipfile
from collections.abc import Iterator
from pathlib import Path


def iter_files(root: Path, *, exclude: frozenset[str] = frozenset()) -> Iterator[tuple[str, Path]]:
    """Yield ``(arcname, path)`` for every file below ``root`` (sorted)."""
    root = root.resolve()
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        arcname = path.relative_to(root).as_posix()
        if arcname in exclude:
            continue
        yield arcname, path


def zip_directory(root: Path, out_path: Path, *, exclude: frozenset[str] = frozenset()) -> int:
    """Write every file below ``root`` into ``out_path``; return its size."""
    out_path = out_path.expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for arcname, path in iter_files(root, exclude=exclude):
            zf.write(path, arcname=arcname)
    return out_path.stat().st_size


__all__ = ["iter_files", "zip_directory"]
