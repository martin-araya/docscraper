"""Bench stage: parse each fixture's HTML with selectolax."""

from __future__ import annotations

import time

from selectolax.lexbor import LexborHTMLParser as HTMLParser

from bench.metrics import LatencyStats, ThroughputStats, rss_kb
from bench.types import FixtureRef, StageResult


def _make_result(
    fixture: FixtureRef,
    samples_ms: list[float],
    duration_s: float,
    rss_start_kb: int,
    rss_end_kb: int,
) -> StageResult:
    lat = LatencyStats.from_samples(samples_ms)
    # The caller passes the *total* stage wall-clock in ``duration_s``;
    # the aggregate stage result sums per-fixture ``duration_s`` to
    # reconstruct the total. Convert the total to a per-fixture time
    # by dividing by the number of reps for this fixture.
    reps = max(1, len(samples_ms))
    per_fixture_duration_s = duration_s / reps
    tp = ThroughputStats.from_work(
        items=1,
        bytes_total=fixture.size_bytes,
        duration_s=per_fixture_duration_s,
    )
    return StageResult(
        stage="parse",
        fixture=fixture.name,
        items=1,
        bytes=fixture.size_bytes,
        duration_s=per_fixture_duration_s,
        p50_ms=lat.p50_ms,
        p95_ms=lat.p95_ms,
        p99_ms=lat.p99_ms,
        min_ms=lat.min_ms,
        median_ms=lat.median_ms,
        max_ms=lat.max_ms,
        items_per_s=tp.items_per_s,
        mb_per_s=tp.mb_per_s,
        rss_start_kb=rss_start_kb,
        rss_end_kb=rss_end_kb,
        rss_delta_kb=rss_end_kb - rss_start_kb,
    )


def run(
    fixtures: list[FixtureRef],
    reps: int,
    warmup: int = 1,
) -> list[StageResult]:
    """Parse each fixture with selectolax ``reps`` times and record latency."""
    if not fixtures:
        return []

    # Cache file contents in memory so disk IO doesn't pollute the parse timing
    bodies: dict[str, bytes] = {f.name: f.local_path.read_bytes() for f in fixtures}

    # Warmup
    for _ in range(warmup):
        for fix in fixtures:
            tree = HTMLParser(bodies[fix.name])
            _ = tree.css("a")

    rss_start = rss_kb()
    total_start = time.perf_counter()
    aggregated: dict[str, list[float]] = {f.name: [] for f in fixtures}
    for _ in range(reps):
        for fix in fixtures:
            t0 = time.perf_counter()
            tree = HTMLParser(bodies[fix.name])
            # Representative work: count anchors (similar to what extractors do)
            count = sum(1 for _ in tree.css("a"))
            _ = count
            dt_ms = (time.perf_counter() - t0) * 1000
            aggregated[fix.name].append(dt_ms)
    total_s = time.perf_counter() - total_start
    rss_end = rss_kb()

    out: list[StageResult] = []
    for fix in fixtures:
        out.append(
            _make_result(
                fix,
                aggregated[fix.name],
                duration_s=total_s,
                rss_start_kb=rss_start,
                rss_end_kb=rss_end,
            )
        )
    return out


__all__ = ["run"]
