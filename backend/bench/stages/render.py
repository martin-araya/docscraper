"""Bench stage: render each fixture with Playwright.

Gated by the bench CLI: pass ``--stages render`` to include it. The
stage requires a real Chromium installation (``playwright install
chromium``); on machines without it the runner skips the stage.

To avoid coupling the rest of the bench to Playwright, the import is
deferred and the stage returns an empty list if the browser cannot
start.
"""

from __future__ import annotations

import time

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
    reps = max(1, len(samples_ms))
    per_fixture_duration_s = duration_s / reps
    lat = LatencyStats.from_samples(samples_ms)
    tp = ThroughputStats.from_work(
        items=1,
        bytes_total=fixture.size_bytes,
        duration_s=per_fixture_duration_s,
    )
    return StageResult(
        stage="render",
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
) -> list[StageResult]:
    """Render each fixture ``reps`` times and record per-call latency.

    Skips the stage silently if the Playwright browser binary is not
    installed — the bench runner treats an empty result list as a no-op
    when the stage is requested but unavailable.
    """
    if not fixtures:
        return []
    try:
        from docscraper.render import RenderClient, RenderConfig
    except Exception:
        return []

    config = RenderConfig()
    samples: dict[str, list[float]] = {f.name: [] for f in fixtures}
    rss_start = rss_kb()
    total_start = time.perf_counter()
    try:
        client = RenderClient(config)
        async with client:
            # Warmup
            for _ in range(warmup):
                for fix in fixtures:
                    try:
                        await client.render(server.url_for(fix.url_path))
                    except Exception:
                        return []
            # Measured
            for _ in range(reps):
                for fix in fixtures:
                    t0 = time.perf_counter()
                    try:
                        await client.render(server.url_for(fix.url_path))
                    except Exception:
                        return []
                    dt_ms = (time.perf_counter() - t0) * 1000
                    samples[fix.name].append(dt_ms)
    except Exception:
        return []
    total_s = time.perf_counter() - total_start
    rss_end = rss_kb()

    out: list[StageResult] = []
    for fix in fixtures:
        out.append(
            _make_result(
                fix,
                samples[fix.name],
                duration_s=total_s,
                rss_start_kb=rss_start,
                rss_end_kb=rss_end,
            )
        )
    return out


__all__ = ["run"]
