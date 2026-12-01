"""Per-request dependencies for the docscraper API (Phase 20).

The Robyn control plane uses per-process connection state: every
handler opens a fresh ``Store`` from the configured path, runs its
query, and closes the connection. This is simple, safe, and fast
enough for the Fase 22 endpoint load (the ``p95`` of ``/v1/runs`` is
well under 50 ms in our local benchmarks). Phase 27 (tuning) can
introduce a per-process connection pool if needed.
"""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager

from docscraper.core.config import Settings
from docscraper.store.connection import Store


@contextmanager
def open_store(settings: Settings) -> Iterator[Store]:
    """Open the SQLite store from ``settings.db_path`` for the duration
    of a ``with`` block.

    The store is closed automatically at exit (success or exception).
    """
    store = Store.open(settings.db_path)
    try:
        yield store
    finally:
        store.close()


__all__ = ["open_store"]
