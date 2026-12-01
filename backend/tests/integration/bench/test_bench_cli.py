"""End-to-end integration tests for the bench CLI."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest


def _run(args: list[str], *, cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "bench", *args],
        capture_output=True,
        text=True,
        check=False,
        cwd=cwd,
        env={
            "PYTHONPATH": str(cwd / "src") if (cwd / "src").exists() else str(cwd),
            **__import__("os").environ,
        },
    )


def test_bench_fixtures_subcommand(tmp_path: Path) -> None:
    backend = Path(__file__).resolve().parents[3]
    # Generate into tmp_path
    result = _run(["fixtures", "--out", str(tmp_path)], cwd=backend)
    assert result.returncode == 0, result.stderr
    for p in (
        "static_small",
        "static_medium",
        "spa_shell",
        "multi_version",
        "api_reference",
        "giant_single",
    ):
        assert (tmp_path / p).exists()


def test_bench_run_writes_results(tmp_path: Path) -> None:
    backend = Path(__file__).resolve().parents[3]
    fixtures = tmp_path / "fx"
    # First generate fixtures
    r0 = _run(["fixtures", "--out", str(fixtures)], cwd=backend)
    assert r0.returncode == 0, r0.stderr
    # Then run the smallest stage
    r1 = _run(
        [
            "run",
            "--fixtures",
            str(fixtures),
            "--stages",
            "parse",
            "--reps",
            "1",
            "--warmup",
            "0",
        ],
        cwd=backend,
    )
    assert r1.returncode == 0, r1.stderr
    results = backend / "bench" / "results" / "latest.json"
    assert results.exists()
    data = json.loads(results.read_text(encoding="utf-8"))
    assert data["results"]
    assert all(r["stage"] == "parse" for r in data["results"])


def test_bench_check_exit_code_on_regression(tmp_path: Path) -> None:
    backend = Path(__file__).resolve().parents[3]
    fixtures = tmp_path / "fx"
    r0 = _run(["fixtures", "--out", str(fixtures)], cwd=backend)
    assert r0.returncode == 0
    r1 = _run(
        [
            "run",
            "--fixtures",
            str(fixtures),
            "--stages",
            "parse",
            "--reps",
            "1",
            "--warmup",
            "0",
        ],
        cwd=backend,
    )
    assert r1.returncode == 0
    r2 = _run(["baseline"], cwd=backend)
    assert r2.returncode == 0
    # First check should pass
    r3 = _run(["check"], cwd=backend)
    assert r3.returncode == 0, r3.stderr
    # Now inflate the baseline and check should fail
    from bench.thresholds import load_thresholds, write_thresholds

    th = load_thresholds()
    th["parse"].baseline_mb_per_s = 10000.0
    write_thresholds(th)
    r4 = _run(["check"], cwd=backend)
    assert r4.returncode == 1
    assert "REGRESSIONS" in r4.stderr or "REGRESSIONS" in r4.stdout
    # Restore
    th["parse"].baseline_mb_per_s = 0.0
    write_thresholds(th)
