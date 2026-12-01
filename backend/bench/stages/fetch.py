"""Bench stage: fetch each fixture over HTTP/2 via httpx."""

from __future__ import annotations

import time

import httpx

from bench.metrics import LatencyStats, ThroughputStats, rss_kb
from bench.server import LocalHTTPServer
from bench.types import FixtureRef, StageResult


def _make_result(
    fixture: FixtureRef,
    samples_ms: list[float],
    duration_s: float,
    rss_start_kb: int,
    rss_end_kb: int,
) -> StageResult:
    lat = LatencyStats.from_samples(samples_ms)
    reps = max(1, len(samples_ms))
    per_fixture_duration_s = duration_s / reps
    tp = ThroughputStats.from_work(
        items=1,
        bytes_total=fixture.size_bytes,
        duration_s=per_fixture_duration_s,
    )
    return StageResult(
        stage="fetch",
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


async def run(
    fixtures: list[FixtureRef],
    server: LocalHTTPServer,
    reps: int,
    warmup: int = 1,
    *,
    accept_encoding: str = "gzip, br",
) -> list[StageResult]:
    """Fetch each fixture ``reps`` times and record per-call latency.

    ``accept_encoding`` controls the ``Accept-Encoding`` header. Pass
    ``"none"`` to disable compression.
    """
    if not fixtures:
        return []
    headers: dict[str, str] = (
        {"Accept-Encoding": accept_encoding} if accept_encoding != "none" else {}
    )

    # Warmup pass (not measured)
    async with httpx.AsyncClient(
        http2=True, base_url=server.base_url, timeout=30.0, headers=headers
    ) as client:
        for _ in range(warmup):
            for fix in fixtures:
                r = await client.get(fix.url_path)
                r.raise_for_status()

    # Measured passes
    aggregated: dict[str, list[float]] = {f.name: [] for f in fixtures}
    rss_start = rss_kb()
    total_start = time.perf_counter()
    async with httpx.AsyncClient(
        http2=True, base_url=server.base_url, timeout=30.0, headers=headers
    ) as client:
        for _ in range(reps):
            for fix in fixtures:
                t0 = time.perf_counter()
                r = await client.get(fix.url_path)
                r.raise_for_status()
                _ = r.content
                dt_ms = (time.perf_counter() - t0) * 1000
                aggregated[fix.name].append(dt_ms)
    total_s = time.perf_counter() - total_start
    rss_end = rss_kb()

    out: list[StageResult] = []
    for fix in fixtures:
        samples = aggregated[fix.name]
        out.append(
            _make_result(
                fix,
                samples,
                duration_s=total_s,
                rss_start_kb=rss_start,
                rss_end_kb=rss_end,
            )
        )
    return out


__all__ = ["run"]
