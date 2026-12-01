"""I/O helpers for the converter (Phase 29 B.6).

The :func:`read_html` helper loads an HTML file from disk and decodes
it as UTF-8. For files larger than ``mmap_threshold_bytes`` (default
64 KiB) it uses :mod:`mmap` to avoid the full copy that
``Path.read_text()`` does; small files still go through
``read_text()`` to keep startup cost low.
"""

from __future__ import annotations

import mmap
from pathlib import Path

# Threshold below which the mmap path costs more than it saves (the
# mmap syscall + page-fault setup dominates for tiny files). 64 KiB
# matches a typical memory page and is the lower bound where the
# page-cache-friendly mmap read starts to win.
DEFAULT_MMAP_THRESHOLD_BYTES = 64 * 1024


def read_html(path: Path, *, mmap_threshold_bytes: int = DEFAULT_MMAP_THRESHOLD_BYTES) -> str:
    """Read ``path`` as UTF-8 text.

    Files at or above ``mmap_threshold_bytes`` use :mod:`mmap`; smaller
    files fall back to :func:`Path.read_text` because the syscall +
    page-fault setup of mmap is more expensive than a single read for
    tiny inputs.
    """
    if mmap_threshold_bytes <= 0:
        return path.read_text(encoding="utf-8")
    size = path.stat().st_size
    if size < mmap_threshold_bytes:
        return path.read_text(encoding="utf-8")
    with path.open("rb") as fh, mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ) as mm:
        return mm.read().decode("utf-8")


__all__ = ["read_html", "DEFAULT_MMAP_THRESHOLD_BYTES"]
