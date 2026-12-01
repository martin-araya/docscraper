"""Bench stage: convert each fixture with the Rust backend (Phase 30).

The Python equivalent is :mod:`bench.stages.convert`. This stage
runs only when the optional ``docscraper-html2md`` wheel is
installed (``uv add docscraper-html2md`` or ``uv sync --extra rust``);
otherwise the stage emits an empty result list and the bench runner
treats it as a no-op (the threshold remains ``status="active"`` but
is skipped because the stage produced no samples).
"""

from __future__ import annotations

import time

from bench.metrics import LatencyStats, ThroughputStats, rss_kb
from bench.types import FixtureRef, StageResult

_BASELINE_MODES: tuple[str, ...] = ("rust",)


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
        stage="convert_rust",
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


def _wrap_if_fragment(html: str) -> str:
    """Same wrapping rule as :mod:`bench.stages.convert`."""
    lower = html.lstrip().lower()
    if lower.startswith("<html") or lower.startswith("<!doctype"):
        return html
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'></head><body>{html}</body></html>"


def is_available() -> bool:
    """Return True if the Rust wheel is installed in the current env."""
    try:
        import docscraper_html2md  # type: ignore[import-not-found]  # noqa: F401

        return True
    except ImportError:
        return False


def run(
    fixtures: list[FixtureRef],
    reps: int = 3,
    warmup: int = 1,
) -> list[StageResult]:
    """Convert each fixture with the Rust backend ``reps`` times."""
    if not fixtures or not is_available():
        return []
    import docscraper_html2md

    bodies: dict[str, str] = {
        f.name: _wrap_if_fragment(f.local_path.read_text("utf-8")) for f in fixtures
    }

    for _ in range(warmup):
        for body in bodies.values():
            docscraper_html2md.convert_md(body, None)

    rss_start = rss_kb()
    total_start = time.perf_counter()
    samples: dict[str, list[float]] = {f.name: [] for f in fixtures}
    for _ in range(reps):
        for fix in fixtures:
            t0 = time.perf_counter()
            docscraper_html2md.convert_md(bodies[fix.name], None)
            dt_ms = (time.perf_counter() - t0) * 1000
            samples[fix.name].append(dt_ms)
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


__all__ = ["run", "is_available"]
