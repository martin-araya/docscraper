"""Bench stage: convert each fixture's HTML to Markdown (Phase 10).

Two sub-stages are exposed:

* ``convert_prop`` — the project's own :mod:`docscraper.convert`.
* ``convert_baseline_markdownify`` — :mod:`markdownify` used as the
  competitive baseline. The two stages are kept separate so the
  thresholds table can compare them.

The corpus is the same set of HTML fixtures used by the other stages
(``static_small``, ``static_medium``, ``spa_shell``, ``multi_version``,
``api_reference``, ``giant_single``); for pages that are not full HTML
documents (e.g. ``api_reference/fn-001.html``) we wrap them in a
minimal ``<html><body>`` shell so both converters can run on identical
input.
"""

from __future__ import annotations

import time
from typing import Literal

from bench.metrics import LatencyStats, ThroughputStats, rss_kb
from bench.types import FixtureRef, StageResult

_BASELINE_MODES: tuple[str, ...] = ("docscraper", "markdownify")


def _make_result(
    fixture: FixtureRef,
    samples_ms: list[float],
    duration_s: float,
    rss_start_kb: int,
    rss_end_kb: int,
    stage: str,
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
        stage=stage,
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


def _convert(mode: Literal["docscraper", "markdownify"], body: str) -> str:
    if mode == "docscraper":
        from docscraper.convert import convert

        return convert(body).markdown
    if mode == "markdownify":
        from markdownify import markdownify

        return str(markdownify(body, heading_style="ATX", bullets="-"))
    raise ValueError(f"unknown mode: {mode!r}")


def _wrap_if_fragment(html: str) -> str:
    """If the body is an HTML fragment (no <html> root), wrap it.

    Some fixtures in :mod:`bench.fixtures` are bare ``<div>`` fragments
    used by the parse stage. We wrap them so both converters see a
    proper document and produce comparable output.
    """
    lower = html.lstrip().lower()
    if lower.startswith("<html") or lower.startswith("<!doctype"):
        return html
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'></head><body>{html}</body></html>"


def run(
    fixtures: list[FixtureRef],
    mode: Literal["docscraper", "markdownify"] = "docscraper",
    reps: int = 3,
    warmup: int = 1,
) -> list[StageResult]:
    """Convert each fixture ``reps`` times with the chosen backend."""
    if not fixtures:
        return []
    if mode not in _BASELINE_MODES:
        raise ValueError(f"mode must be one of {_BASELINE_MODES!r}, got {mode!r}")

    stage_name = "convert_prop" if mode == "docscraper" else "convert_baseline_markdownify"

    bodies: dict[str, str] = {
        f.name: _wrap_if_fragment(f.local_path.read_text("utf-8")) for f in fixtures
    }

    # Warmup
    for _ in range(warmup):
        for fix in fixtures:
            _convert(mode, bodies[fix.name])

    rss_start = rss_kb()
    total_start = time.perf_counter()
    samples: dict[str, list[float]] = {f.name: [] for f in fixtures}
    for _ in range(reps):
        for fix in fixtures:
            t0 = time.perf_counter()
            _convert(mode, bodies[fix.name])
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
                stage=stage_name,
            )
        )
    return out


__all__ = ["run"]
