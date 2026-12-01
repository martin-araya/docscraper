"""Statistics helpers for the bench harness.

Provides:

* :class:`LatencyStats` — percentiles and aggregates for a list of samples.
* :func:`percentiles` — pure helper that returns a ``{p: value}`` mapping.
* :func:`elapsed_per_call` — context-manager-style timer.
* :func:`rss_kb` — current resident memory in KB (via :mod:`psutil`).
"""

from __future__ import annotations

import statistics
import time
from collections.abc import Callable
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Any, TypeVar

import psutil

_T = TypeVar("_T")


@dataclass
class LatencyStats:
    samples_ms: list[float] = field(default_factory=list)
    p50_ms: float = 0.0
    p95_ms: float = 0.0
    p99_ms: float = 0.0
    min_ms: float = 0.0
    median_ms: float = 0.0
    max_ms: float = 0.0

    @classmethod
    def from_samples(cls, samples_ms: list[float]) -> LatencyStats:
        if not samples_ms:
            return cls(samples_ms=[])
        pcts = percentiles(samples_ms, (50.0, 95.0, 99.0))
        return cls(
            samples_ms=list(samples_ms),
            p50_ms=pcts[50.0],
            p95_ms=pcts[95.0],
            p99_ms=pcts[99.0],
            min_ms=min(samples_ms),
            median_ms=statistics.median(samples_ms),
            max_ms=max(samples_ms),
        )

    def worst_latency_ms(self) -> float:
        """Return the most conservative single-sample latency (max)."""
        return self.max_ms


@dataclass
class ThroughputStats:
    items: int = 0
    bytes: int = 0
    duration_s: float = 0.0
    items_per_s: float = 0.0
    mb_per_s: float = 0.0

    @classmethod
    def from_work(cls, *, items: int, bytes_total: int, duration_s: float) -> ThroughputStats:
        if duration_s <= 0:
            return cls(items=items, bytes=bytes_total, duration_s=duration_s)
        return cls(
            items=items,
            bytes=bytes_total,
            duration_s=duration_s,
            items_per_s=items / duration_s,
            mb_per_s=(bytes_total / (1024 * 1024)) / duration_s,
        )


def percentiles(samples: list[float], percentiles_: tuple[float, ...]) -> dict[float, float]:
    """Return a mapping ``{p: value}`` for the requested percentiles.

    Uses linear interpolation between sorted samples (the "C=1" estimator
    in R / numpy's ``method='linear'``). For p in [0, 100].
    """
    if not samples:
        return {p: 0.0 for p in percentiles_}
    if len(samples) == 1:
        return {p: samples[0] for p in percentiles_}
    sorted_samples = sorted(samples)
    out: dict[float, float] = {}
    n = len(sorted_samples)
    for p in percentiles_:
        if p <= 0:
            out[p] = sorted_samples[0]
            continue
        if p >= 100:
            out[p] = sorted_samples[-1]
            continue
        rank = (p / 100.0) * (n - 1)
        lo = int(rank)
        hi = min(lo + 1, n - 1)
        frac = rank - lo
        out[p] = sorted_samples[lo] * (1 - frac) + sorted_samples[hi] * frac
    return out


@contextmanager
def elapsed_per_call():
    """Context manager that yields elapsed seconds as a float (callable to read)."""
    start = time.perf_counter()
    end: list[float] = []

    def _read() -> float:
        if end:
            return end[0] - start
        return time.perf_counter() - start

    yield _read
    end.append(time.perf_counter())


def timed[T](call: Callable[..., _T], *args: Any, **kwargs: Any) -> tuple[float, _T]:
    """Run ``call(*args, **kwargs)`` and return ``(elapsed_seconds, result)``."""
    start = time.perf_counter()
    result = call(*args, **kwargs)
    return time.perf_counter() - start, result


_process: psutil.Process | None = None


def rss_kb() -> int:
    """Return the current process's RSS in kilobytes."""
    global _process
    if _process is None:
        _process = psutil.Process()
    return int(_process.memory_info().rss / 1024)


def rss_delta_kb(start_kb: int) -> int:
    """Return the RSS delta (KB) since the start sample."""
    return rss_kb() - start_kb


__all__ = [
    "LatencyStats",
    "ThroughputStats",
    "percentiles",
    "elapsed_per_call",
    "timed",
    "rss_kb",
    "rss_delta_kb",
]
