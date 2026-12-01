"""BenchRunner: orchestrates the bench stages and produces a BenchReport."""

from __future__ import annotations

import asyncio
import json
import os
import platform
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

from bench.server import LocalHTTPServer
from bench.stages import _noop, e2e, fetch, parse, write
from bench.stages import api as api_stage
from bench.stages import convert as convert_stage
from bench.stages import convert_rust as convert_rust_stage
from bench.stages import link as link_stage
from bench.stages import render_long as render_long_stage
from bench.stages import streaming as streaming_stage
from bench.thresholds import (
    StageThreshold,
    check_regression,
    load_thresholds,
)
from bench.types import BenchReport, FixtureRef, StageResult, discover_fixtures

FIXTURES_ROOT = Path(__file__).resolve().parent / "fixtures"
RESULTS_DIR = Path(__file__).resolve().parent / "results"
LATEST_JSON = RESULTS_DIR / "latest.json"
LATEST_MD = RESULTS_DIR / "latest.md"
BASELINE_JSON = RESULTS_DIR / "baseline.json"


class BenchRegressionError(RuntimeError):
    """Raised by :meth:`BenchRunner.check_baseline` when a stage regressed."""


class BenchRunner:
    def __init__(self, fixtures_root: Path = FIXTURES_ROOT) -> None:
        self.fixtures_root = fixtures_root
        self.thresholds = load_thresholds()

    def discover(self) -> list[FixtureRef]:
        return discover_fixtures(self.fixtures_root)

    async def _run_async_stages(
        self,
        fixtures: list[FixtureRef],
        stages: list[str],
        reps: int,
        warmup: int,
    ) -> list[StageResult]:
        results: list[StageResult] = []
        needs_server = any(s in stages for s in ("fetch", "e2e"))
        if needs_server:
            with LocalHTTPServer(self.fixtures_root) as server:
                if "fetch" in stages:
                    results.extend(await fetch.run(fixtures, server, reps, warmup))
                if "e2e" in stages:
                    results.extend(await e2e.run(fixtures, server, reps, warmup))
        else:
            if "fetch" in stages:
                # Should not happen since needs_server gates this
                raise RuntimeError("fetch stage requires a local server")
            if "e2e" in stages:
                raise RuntimeError("e2e stage requires a local server")
        return results

    def run(
        self,
        stages: list[str] | None = None,
        reps: int = 3,
        warmup: int = 1,
        skip_pending: bool = True,
    ) -> BenchReport:
        """Run the requested stages and return a :class:`BenchReport`."""
        fixtures = self.discover()
        if not fixtures:
            raise RuntimeError(
                f"no fixtures found under {self.fixtures_root} — run `python -m bench fixtures` first"
            )
        stages = stages or ["fetch", "parse", "write", "e2e"]
        # Drop pending stages unless explicitly requested
        if skip_pending:
            stages = [
                s
                for s in stages
                if s not in _noop.PENDING_STAGES
                or self.thresholds.get(s, StageThreshold(s, "active", None, 0, 0, 20, 3)).status
                == "active"
            ]
        sync_stages = [
            s
            for s in stages
            if s
            in (
                "parse",
                "write",
                "convert_prop",
                "convert_baseline_markdownify",
                "convert_rust",
                "link",
            )
        ]
        async_stages = [s for s in stages if s in ("fetch", "e2e")]
        render_stage = "render" in stages
        render_long_stage_flag = "render_long" in stages
        api_stage_flag = "api" in stages
        streaming_stage_flag = "streaming" in stages
        results: list[StageResult] = []
        t0 = time.perf_counter()
        # Sync stages (sequential)
        for stage in sync_stages:
            if stage == "parse":
                results.extend(parse.run(fixtures, reps, warmup))
            elif stage == "write":
                results.extend(write.run(fixtures, reps, warmup))
            elif stage == "convert_prop":
                results.extend(
                    convert_stage.run(fixtures, mode="docscraper", reps=reps, warmup=warmup)
                )
            elif stage == "convert_baseline_markdownify":
                results.extend(
                    convert_stage.run(fixtures, mode="markdownify", reps=reps, warmup=warmup)
                )
            elif stage == "convert_rust":
                results.extend(convert_rust_stage.run(fixtures, reps=reps, warmup=warmup))
            elif stage == "link":
                results.extend(link_stage.run(fixtures, reps=reps, warmup=warmup))
        # Async stages (one event loop for both fetch + e2e so the server
        # is shared)
        if async_stages:
            results.extend(
                asyncio.run(self._run_async_stages(fixtures, async_stages, reps, warmup))
            )
        # Render stage (its own loop; uses its own server connection through
        # the Playwright browser)
        if render_stage or render_long_stage_flag:
            from bench.server import local_http_server
            from bench.stages import render as render_stage_mod

            with local_http_server(self.fixtures_root) as render_server:
                if render_stage:
                    render_results = asyncio.run(
                        render_stage_mod.run(fixtures, render_server, reps, warmup)
                    )
                    results.extend(render_results)
                if render_long_stage_flag:
                    render_long_results = asyncio.run(
                        render_long_stage.run(fixtures, render_server, reps, warmup)
                    )
                    results.extend(render_long_results)
        # API stage (Fase 27) — opt-in; spawns its own server per
        # combination, no shared state with the other stages.
        if api_stage_flag:
            results.extend(api_stage.run(fixtures, server=None, reps=reps, warmup=warmup))
        # Streaming stage (Fase 49) — opt-in; spawns a real server,
        # seeds a synthetic corpus, and measures the three streaming
        # endpoints. Skipped by ``bench-check`` because it takes
        # several seconds and needs ≥ 256 MB of free disk.
        if streaming_stage_flag:
            results.extend(streaming_stage.run(fixtures, server=None))
        duration_s = time.perf_counter() - t0
        return BenchReport(
            started_at=datetime.now(UTC).isoformat(timespec="seconds"),
            duration_s=duration_s,
            python_version=f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}",
            platform=f"{platform.system()} {platform.machine()}",
            cpu_count=os.cpu_count() or 1,
            results=results,
        )

    def save(self, report: BenchReport, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(report.to_dict(), indent=2) + "\n", encoding="utf-8")

    def save_latest(self, report: BenchReport) -> None:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        self.save(report, LATEST_JSON)
        LATEST_MD.write_text(self.render_markdown(report), encoding="utf-8")

    def render_markdown(self, report: BenchReport) -> str:
        """Render a human-readable markdown table grouped by stage."""
        lines: list[str] = [
            f"# Bench report — {report.started_at}",
            "",
            f"Python {report.python_version} on {report.platform} ({report.cpu_count} CPUs)",
            "",
        ]
        current_stage: str | None = None
        for r in report.results:
            if r.stage != current_stage:
                current_stage = r.stage
                lines.append(f"## {current_stage}")
                lines.append("")
                lines.append(
                    "| fixture | items/s | MB/s | p50 ms | p95 ms | p99 ms | RSS peak KB |"
                )
                lines.append("|---|---|---|---|---|---|---|")
            lines.append(
                f"| {r.fixture} | {r.items_per_s:.2f} | {r.mb_per_s:.2f} | "
                f"{r.p50_ms:.2f} | {r.p95_ms:.2f} | {r.p99_ms:.2f} | "
                f"{r.rss_end_kb} |"
            )
        lines.append("")
        return "\n".join(lines)

    def promote_baseline(self) -> None:
        """Copy ``latest.json`` to ``baseline.json`` and update thresholds.toml."""
        if not LATEST_JSON.exists():
            raise FileNotFoundError(f"{LATEST_JSON} not found — run `python -m bench run` first")
        BASELINE_JSON.write_text(LATEST_JSON.read_text(encoding="utf-8"), encoding="utf-8")
        # Update thresholds.toml with the measured aggregate per stage.
        from bench.thresholds import aggregate_stage_results, write_thresholds

        report_data = json.loads(LATEST_JSON.read_text(encoding="utf-8"))
        by_stage = aggregate_stage_results(report_data["results"])
        for stage, vals in by_stage.items():
            if stage in self.thresholds:
                self.thresholds[stage].baseline_items_per_s = vals["items_per_s"]
                self.thresholds[stage].baseline_mb_per_s = vals["mb_per_s"]
        write_thresholds(self.thresholds)

    def check_against_baseline(self) -> list[str]:
        """Compare ``latest.json`` to ``baseline.json``; return list of regressions.

        The check is per-stage: each stage's aggregate (totals across all
        fixtures) is compared against the baseline aggregate, with the
        canonical metric (``items_per_s`` or ``mb_per_s``). Each
        regression message is followed by a hint pointing at
        :mod:`bench.profiling` so the user can diagnose the slowdown
        with py-spy/scalene/tracemalloc.
        """
        if not LATEST_JSON.exists():
            raise FileNotFoundError(f"{LATEST_JSON} not found — run `python -m bench run` first")
        if not BASELINE_JSON.exists():
            return []  # no baseline yet → cannot check
        from bench.thresholds import aggregate_stage_results

        report = json.loads(LATEST_JSON.read_text(encoding="utf-8"))
        by_stage = aggregate_stage_results(report["results"])
        regressions: list[str] = []
        for stage, vals in by_stage.items():
            threshold = self.thresholds.get(stage)
            if threshold is None:
                continue
            msg = check_regression(threshold, vals["items_per_s"], vals["mb_per_s"])
            if msg is not None:
                regressions.append(
                    f"{msg}\n  → diagnostic: python -m bench profile --stages {stage} --reps 3"
                )
        return regressions


__all__ = [
    "BenchRunner",
    "BenchRegressionError",
    "FIXTURES_ROOT",
    "RESULTS_DIR",
    "LATEST_JSON",
    "LATEST_MD",
    "BASELINE_JSON",
]
