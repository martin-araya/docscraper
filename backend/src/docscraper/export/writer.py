"""Materialise an :class:`~docscraper.export.options.ExportTree` on disk.

Writes are atomic (temp file in the destination directory + ``os.replace``)
and idempotent: a sidecar manifest (``.docscraper-export.json``) stores the
SHA-256 of every file produced by the previous export, so unchanged notes
are skipped. ``prune=True`` removes only files listed in the previous
manifest that are no longer part of the export, and never escapes the
export root.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import os
import tempfile
from dataclasses import dataclass
from pathlib import Path

from docscraper.core.models import utcnow
from docscraper.export.options import ExportNote, ExportTree

MANIFEST_NAME = ".docscraper-export.json"


@dataclass
class MaterializeReport:
    root: Path
    notes: int
    written: int
    skipped: int
    pruned: int
    bytes_written: int


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(64 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _is_under(root: Path, path: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def _atomic_write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    tmp = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.replace(tmp, path)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise


def _read_manifest(root: Path) -> dict[str, str]:
    path = root / MANIFEST_NAME
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    files = data.get("files") if isinstance(data, dict) else None
    if not isinstance(files, dict):
        return {}
    return {str(k): str(v) for k, v in files.items()}


def _write_manifest(root: Path, tree: ExportTree, files: dict[str, str]) -> None:
    payload = {
        "target": tree.options.target,
        "tech": tree.options.tech,
        "version": tree.options.version,
        "generated_at": utcnow().isoformat(),
        "files": files,
    }
    _atomic_write(
        root / MANIFEST_NAME,
        (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8"),
    )


def _remove_empty_dirs(root: Path) -> None:
    for current, _dirs, _files in os.walk(root, topdown=False):
        path = Path(current)
        if path == root:
            continue
        with contextlib.suppress(OSError):
            path.rmdir()


def _write_note(
    root: Path,
    note: ExportNote,
    previous: dict[str, str],
    *,
    written: int,
    skipped: int,
    bytes_written: int,
) -> tuple[int, int, int]:
    target = (root / note.export_rel).resolve()
    if not _is_under(root, target):
        raise ValueError(f"export path escapes the root: {note.export_rel}")
    digest = _sha256_bytes(note.content)
    rel = note.export_rel.as_posix()
    if previous.get(rel) == digest and target.is_file():
        return written, skipped + 1, bytes_written
    _atomic_write(target, note.content)
    return written + 1, skipped, bytes_written + len(note.content)


def materialize(
    tree: ExportTree,
    root: Path,
    *,
    prune: bool = False,
) -> MaterializeReport:
    """Write ``tree`` below ``root`` and return a report."""
    root = root.expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)
    previous = _read_manifest(root)

    files: dict[str, str] = {}
    written = skipped = bytes_written = 0
    notes = [*tree.notes, *([tree.moc] if tree.moc is not None else [])]
    for note in notes:
        written, skipped, bytes_written = _write_note(
            root,
            note,
            previous,
            written=written,
            skipped=skipped,
            bytes_written=bytes_written,
        )
        files[note.export_rel.as_posix()] = _sha256_bytes(note.content)

    for asset in tree.assets:
        asset_path = asset.resolve()
        if not _is_under(root, asset_path):
            raise ValueError(f"asset escapes the export root: {asset}")
        rel = asset_path.relative_to(root).as_posix()
        digest = _sha256_file(asset_path)
        if previous.get(rel) != digest:
            # Assets are written by the renderer; only bookkeeping here.
            pass
        files[rel] = digest

    _write_manifest(root, tree, files)

    pruned = 0
    if prune:
        current = set(files)
        for rel in previous:
            if rel in current:
                continue
            victim = (root / rel).resolve()
            if _is_under(root, victim) and victim.is_file():
                victim.unlink()
                pruned += 1
        _remove_empty_dirs(root)

    return MaterializeReport(
        root=root,
        notes=len(tree.notes),
        written=written,
        skipped=skipped,
        pruned=pruned,
        bytes_written=bytes_written,
    )


__all__ = ["MANIFEST_NAME", "MaterializeReport", "materialize"]
