"""Tests for bench.metrics."""

from __future__ import annotations

import time

import pytest
from bench.metrics import (
    LatencyStats,
    ThroughputStats,
    elapsed_per_call,
    percentiles,
    rss_kb,
    timed,
)


def test_percentiles_basic() -> None:
    samples = list(range(1, 101))  # 1..100
    pcts = percentiles(samples, (50.0, 95.0, 99.0))
    assert pcts[50.0] == pytest.approx(50.5, abs=0.5)
    assert 94 <= pcts[95.0] <= 96
    assert 98 <= pcts[99.0] <= 100


def test_percentiles_empty() -> None:
    assert percentiles([], (50.0,)) == {50.0: 0.0}


def test_percentiles_single_sample() -> None:
    assert percentiles([42.0], (50.0, 95.0)) == {50.0: 42.0, 95.0: 42.0}


def test_latency_stats_from_samples() -> None:
    stats = LatencyStats.from_samples([1.0, 2.0, 3.0, 4.0, 5.0])
    assert stats.min_ms == 1.0
    assert stats.max_ms == 5.0
    assert stats.median_ms == 3.0
    assert stats.p50_ms == 3.0
    assert stats.p95_ms > 4.0


def test_throughput_stats_from_work() -> None:
    tp = ThroughputStats.from_work(items=10, bytes_total=10 * 1024 * 1024, duration_s=2.0)
    assert tp.items_per_s == 5.0
    assert tp.mb_per_s == pytest.approx(5.0, abs=0.01)


def test_throughput_stats_zero_duration() -> None:
    tp = ThroughputStats.from_work(items=10, bytes_total=0, duration_s=0)
    assert tp.items_per_s == 0


def test_elapsed_per_call() -> None:
    with elapsed_per_call() as elapsed:
        time.sleep(0.01)
        assert elapsed() >= 0.01


def test_timed_helper() -> None:
    elapsed, result = timed(sum, [1, 2, 3])
    assert result == 6
    assert elapsed >= 0


def test_rss_kb_is_positive() -> None:
    assert rss_kb() > 0
