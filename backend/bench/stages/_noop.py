"""Placeholder for stages that are not yet implemented (extract/notion).

These stages are tracked in :mod:`bench.thresholds` with ``status =
"pending"`` and a ``phase`` pointing to the roadmap phase that will
implement them. ``BenchRunner`` skips them at run time.
"""

from __future__ import annotations

PENDING_STAGES: dict[str, int] = {
    "extract": 9,
    "notion": 33,
}


__all__ = ["PENDING_STAGES"]
