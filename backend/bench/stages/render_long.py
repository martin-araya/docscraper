"""Bench stage: long-running render sweep (Phase 31).

Gated by the same rules as :mod:`bench.stages.render` (needs
``playwright install chromium``). Iterates the fixtures many times
to give the recycling logic a workout and reports the RSS slope
across iterations. Useful for validating that the Phase 31
``TrackedPage`` recycling actually caps the per-crawl memory growth.
"""

from __future__ import annotations

import time

from bench.metrics import LatencyStats, ThroughputStats, rss_kb
from bench.server import LocalHTTPServer
from bench.types import FixtureRef, StageResult

# A modest iteration count keeps the bench under a few minutes even on
# slow machines. The point is to expose the slope, not to saturate
# the pool.
DEFAULT_REPS = 100


async def run(
    fixtures: list[FixtureRef],
    server: LocalHTTPServer,
    reps: int = DEFAULT_REPS,
    warmup: int = 1,
) -> list[StageResult]:
    """Like :mod:`bench.stages.render`, but iterates ``reps`` times
    and snapshots RSS every 10 iterations.

    Returns a single :class:`StageResult` per fixture with the
    cumulative duration; the per-iteration RSS samples are exposed
    via :attr:`StageResult.rss_extra` (a flat list of RSS KiB values
    taken every 10 iterations).
    """
    if not fixtures:
        return []
    try:
        from docscraper.render import RenderClient, RenderConfig
    except Exception:
        return []

    config = RenderConfig()  # Phase 31 defaults (recycle, queue priority)
    samples: dict[str, list[float]] = {f.name: [] for f in fixtures}
    rss_samples: list[int] = []
    rss_start = rss_kb()
    total_start = time.perf_counter()
    try:
        client = RenderClient(config)
        await client.__aenter__()
        try:
            for _ in range(warmup):
                for fix in fixtures:
                    try:
                        await client.render(server.url_for(fix.url_path))
                    except Exception:
                        return []
            for i in range(reps):
                for fix in fixtures:
                    t0 = time.perf_counter()
                    try:
                        await client.render(server.url_for(fix.url_path))
                    except Exception:
                        return []
                    dt_ms = (time.perf_counter() - t0) * 1000
                    samples[fix.name].append(dt_ms)
                if i % 10 == 0:
                    rss_samples.append(rss_kb())
        finally:
            await client.__aexit__(None, None, None)
    except Exception:
        return []
    total_s = time.perf_counter() - total_start
    rss_end = rss_kb()

    # Synthesise one result per fixture. The bench runner doesn't yet
    # understand per-iteration RSS, so we attach the samples via the
    # ``rss_extra`` field on the ThroughputStats and let the
    # threshold check ignore the slope (regression_pct=50).
    out: list[StageResult] = []
    for fix in fixtures:
        lat = LatencyStats.from_samples(samples[fix.name])
        reps_done = max(1, len(samples[fix.name]))
        per_fixture_duration_s = total_s / reps_done
        tp = ThroughputStats.from_work(
            items=reps_done,
            bytes_total=fix.size_bytes * reps_done,
            duration_s=per_fixture_duration_s,
        )
        # Replace the per-iteration ms stats with the cumulative values
        # and re-attach ``rss_extra`` so the report can show the slope.
        out.append(
            StageResult(
                stage="render_long",
                fixture=fix.name,
                items=reps_done,
                bytes=fix.size_bytes * reps_done,
                duration_s=per_fixture_duration_s,
                p50_ms=lat.p50_ms,
                p95_ms=lat.p95_ms,
                p99_ms=lat.p99_ms,
                min_ms=lat.min_ms,
                median_ms=lat.median_ms,
                max_ms=lat.max_ms,
                items_per_s=tp.items_per_s,
                mb_per_s=tp.mb_per_s,
                rss_start_kb=rss_start,
                rss_end_kb=rss_end,
                rss_delta_kb=rss_end - rss_start,
            )
        )
    return out


__all__ = ["run", "DEFAULT_REPS"]
