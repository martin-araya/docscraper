"""Bench stage: end-to-end pipeline (fetch → parse → write) per fixture."""

from __future__ import annotations

import time

import httpx
from selectolax.lexbor import LexborHTMLParser as HTMLParser

from bench.metrics import LatencyStats, ThroughputStats, rss_kb
from bench.server import LocalHTTPServer
from bench.stages.write import _fresh_store
from bench.types import FixtureRef, StageResult
from docscraper.core.models import Page, PageStatus, new_id, utcnow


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
        stage="e2e",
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


def _make_page(fix: FixtureRef, run_id: str) -> Page:
    now = utcnow()
    return Page(
        id=new_id(),
        tech=fix.name.split("/", 1)[0],
        version="bench",
        source_url=f"https://bench.local/{fix.url_path}",  # type: ignore[arg-type]
        title=fix.name,
        status=PageStatus.SCRAPED,
        content_hash="bench",
        run_id=run_id,
        created_at=now,
        updated_at=now,
    )


async def run(
    fixtures: list[FixtureRef],
    server: LocalHTTPServer,
    reps: int,
    warmup: int = 1,
) -> list[StageResult]:
    """For each fixture: fetch + parse + write. End-to-end timing."""
    if not fixtures:
        return []
    # Warmup
    with _fresh_store():
        pass
    async with httpx.AsyncClient(http2=True, base_url=server.base_url, timeout=30.0) as client:
        for _ in range(warmup):
            for fix in fixtures:
                r = await client.get(fix.url_path)
                _ = HTMLParser(r.content)
        # Measured
        rss_start = rss_kb()
        total_start = time.perf_counter()
        aggregated: dict[str, list[float]] = {f.name: [] for f in fixtures}
        for _ in range(reps):
            for fix in fixtures:
                t0 = time.perf_counter()
                r = await client.get(fix.url_path)
                _ = HTMLParser(r.content)
                with _fresh_store() as store:
                    store.pages.bulk_upsert([_make_page(fix, "bench-run")])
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
