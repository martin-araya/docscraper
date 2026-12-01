"""Tests for the threshold loader and regression checker."""

from __future__ import annotations

from pathlib import Path

import pytest
from bench.thresholds import (
    StageThreshold,
    aggregate_stage_results,
    check_regression,
    load_thresholds,
    write_thresholds,
)


def test_load_thresholds_from_default(tmp_path: Path) -> None:
    # Use the default file shipped with the repo
    data = load_thresholds()
    assert "fetch" in data
    assert "parse" in data
    fetch = data["fetch"]
    assert fetch.status == "active"
    assert fetch.metric == "items_per_s"


def test_load_thresholds_missing_returns_empty(tmp_path: Path) -> None:
    assert load_thresholds(tmp_path / "absent.toml") == {}


def test_check_regression_below_floor() -> None:
    t = StageThreshold(
        name="fetch",
        status="active",
        phase=None,
        baseline_items_per_s=100.0,
        baseline_mb_per_s=0.0,
        regression_pct=20.0,
        min_samples=3,
        metric="items_per_s",
    )
    msg = check_regression(t, measured_items_per_s=70.0, measured_mb_per_s=0.0)
    assert msg is not None
    assert "items_per_s=70.00" in msg
    assert "floor=80.00" in msg


def test_check_regression_at_floor_ok() -> None:
    t = StageThreshold(
        name="fetch",
        status="active",
        phase=None,
        baseline_items_per_s=100.0,
        baseline_mb_per_s=0.0,
        regression_pct=20.0,
        min_samples=3,
        metric="items_per_s",
    )
    msg = check_regression(t, measured_items_per_s=80.0, measured_mb_per_s=0.0)
    assert msg is None


def test_check_regression_pending_ignored() -> None:
    t = StageThreshold(
        name="extract",
        status="pending",
        phase=9,
        baseline_items_per_s=0.0,
        baseline_mb_per_s=0.0,
        regression_pct=20.0,
        min_samples=3,
        metric="items_per_s",
    )
    msg = check_regression(t, measured_items_per_s=0.0, measured_mb_per_s=0.0)
    assert msg is None


def test_check_regression_uses_mb_for_parse() -> None:
    t = StageThreshold(
        name="parse",
        status="active",
        phase=None,
        baseline_items_per_s=0.0,
        baseline_mb_per_s=100.0,
        regression_pct=20.0,
        min_samples=3,
        metric="mb_per_s",
    )
    msg = check_regression(t, measured_items_per_s=0.0, measured_mb_per_s=70.0)
    assert msg is not None
    assert "mb_per_s=70.00" in msg


def test_aggregate_stage_results() -> None:
    results = [
        {
            "stage": "fetch",
            "fixture": "a",
            "items": 1,
            "bytes": 1024,
            "duration_s": 0.5,
            "items_per_s": 0,
            "mb_per_s": 0,
        },
        {
            "stage": "fetch",
            "fixture": "b",
            "items": 1,
            "bytes": 2048,
            "duration_s": 0.5,
            "items_per_s": 0,
            "mb_per_s": 0,
        },
    ]
    agg = aggregate_stage_results(results)
    fetch_agg = agg["fetch"]
    assert fetch_agg["items"] == 2
    assert fetch_agg["bytes"] == 3072
    assert fetch_agg["duration_s"] == 1.0
    assert fetch_agg["items_per_s"] == pytest.approx(2.0)
    # 3 KB in 1 s ≈ 0.003 MB/s
    assert fetch_agg["mb_per_s"] > 0


def test_round_trip_thresholds(tmp_path: Path) -> None:
    path = tmp_path / "thresh.toml"
    data = {
        "fetch": StageThreshold(
            name="fetch",
            status="active",
            phase=None,
            baseline_items_per_s=12.5,
            baseline_mb_per_s=0.0,
            regression_pct=20.0,
            min_samples=3,
            metric="items_per_s",
        ),
    }
    write_thresholds(data, path)
    reloaded = load_thresholds(path)
    assert reloaded["fetch"].baseline_items_per_s == pytest.approx(12.5)
    assert reloaded["fetch"].regression_pct == 20.0
