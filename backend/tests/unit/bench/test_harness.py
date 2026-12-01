"""Tests for the BenchRunner orchestration."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from bench.harness import BenchRunner
from bench.thresholds import StageThreshold, write_thresholds


def test_runner_run_writes_results(tmp_fixtures_root: Path, tmp_path: Path) -> None:
    runner = BenchRunner(fixtures_root=tmp_fixtures_root)
    report = runner.run(stages=["parse"], reps=1, warmup=0)
    assert report.results
    out = tmp_path / "report.json"
    runner.save(report, out)
    assert out.exists()
    data = json.loads(out.read_text(encoding="utf-8"))
    assert "results" in data
    assert "platform" in data


def test_runner_save_latest_writes_json_and_md(
    tmp_fixtures_root: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from bench import harness

    monkeypatch.setattr(harness, "LATEST_JSON", tmp_path / "latest.json")
    monkeypatch.setattr(harness, "LATEST_MD", tmp_path / "latest.md")
    runner = BenchRunner(fixtures_root=tmp_fixtures_root)
    report = runner.run(stages=["parse"], reps=1, warmup=0)
    runner.save_latest(report)
    assert (tmp_path / "latest.json").exists()
    assert (tmp_path / "latest.md").exists()
    md = (tmp_path / "latest.md").read_text(encoding="utf-8")
    assert "## parse" in md


def test_promote_baseline_copies_latest_and_updates_thresholds(
    tmp_fixtures_root: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from bench import harness
    from bench import thresholds as thr

    monkeypatch.setattr(harness, "LATEST_JSON", tmp_path / "latest.json")
    monkeypatch.setattr(harness, "BASELINE_JSON", tmp_path / "baseline.json")
    monkeypatch.setattr(thr, "DEFAULT_THRESHOLDS_PATH", tmp_path / "thresholds.toml")
    runner = BenchRunner(fixtures_root=tmp_fixtures_root)
    report = runner.run(stages=["parse", "write"], reps=1, warmup=0)
    runner.save_latest(report)
    runner.promote_baseline()
    assert (tmp_path / "baseline.json").exists()
    reloaded = json.loads((tmp_path / "baseline.json").read_text(encoding="utf-8"))
    assert reloaded == json.loads((tmp_path / "latest.json").read_text(encoding="utf-8"))


def test_check_against_baseline_detects_regression(
    tmp_fixtures_root: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from bench import harness
    from bench import thresholds as thr

    monkeypatch.setattr(harness, "LATEST_JSON", tmp_path / "latest.json")
    monkeypatch.setattr(harness, "BASELINE_JSON", tmp_path / "baseline.json")
    monkeypatch.setattr(thr, "DEFAULT_THRESHOLDS_PATH", tmp_path / "thresholds.toml")
    runner = BenchRunner(fixtures_root=tmp_fixtures_root)
    report = runner.run(stages=["fetch"], reps=1, warmup=0)
    runner.save_latest(report)
    # Promote the original run to baseline
    runner.promote_baseline()
    # Now set the baseline to 10x the measured → guaranteed regression
    runner.thresholds["fetch"].baseline_items_per_s = report.results[0].items_per_s * 10

    write_thresholds(runner.thresholds, tmp_path / "thresholds.toml")
    regr = runner.check_against_baseline()
    assert any("fetch" in r for r in regr)


def test_check_no_baseline_returns_empty(
    tmp_fixtures_root: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from bench import harness

    monkeypatch.setattr(harness, "LATEST_JSON", tmp_path / "latest.json")
    monkeypatch.setattr(harness, "BASELINE_JSON", tmp_path / "missing.json")
    runner = BenchRunner(fixtures_root=tmp_fixtures_root)
    report = runner.run(stages=["parse"], reps=1, warmup=0)
    runner.save_latest(report)
    assert runner.check_against_baseline() == []


def test_run_no_fixtures_raises(tmp_path: Path) -> None:
    runner = BenchRunner(fixtures_root=tmp_path)
    with pytest.raises(RuntimeError, match="no fixtures"):
        runner.run(stages=["parse"], reps=1, warmup=0)
