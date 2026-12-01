"""Tests for the ``api`` bench stage (Fase 27).

These tests don't spin up a full server. They verify the helpers
(``is_available``, ``_parse_oha_output``) work on canned output,
and that ``run`` emits a single ``StageResult`` with a skip hint
when no load generator is installed (which is the case in CI).
"""

from __future__ import annotations

import pytest
from bench.stages import api


def test_is_available_returns_bool() -> None:
    # We don't assert the value (depends on the host), only that
    # the helper doesn't raise and returns a real bool.
    assert isinstance(api.is_available(), bool)


def test_run_emits_skip_result_when_no_load_generator(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(api, "is_available", lambda: False)
    monkeypatch.setattr(api, "_load_generator", lambda: [])
    results = api.run(fixtures=[], server=None, reps=1, warmup=0)
    assert len(results) == 1
    r = results[0]
    assert r.stage == "api"
    assert r.extra.get("skipped") is True
    assert "install" in r.extra.get("reason", "").lower()


def test_parse_oha_output_extracts_rps_and_percentiles() -> None:
    """oha prints a ``Response time distribution`` table; we parse it."""
    sample = """
Summary:
  Success rate:	100.00%
  Total:	1.234 secs
  Slowest:	0.012 secs
  Fastest:	0.001 secs
  Average:	0.001 secs
  Requests/sec:	1234.56
  Total data:	123.45 KiB
  Size/request:	100 bytes

Response time distribution:
  10.00% in 0.500 ms
  25.00% in 0.700 ms
  50.00% in 1.000 ms
  75.00% in 1.500 ms
  90.00% in 2.000 ms
  95.00% in 3.000 ms
  99.00% in 5.000 ms
  99.90% in 9.000 ms
"""
    out = api._parse_oha_output(sample)
    assert out["rps"] == pytest.approx(1234.56, rel=0.01)
    assert out["p50_ms"] == pytest.approx(1.0, rel=0.01)
    assert out["p95_ms"] == pytest.approx(3.0, rel=0.01)
    assert out["p99_ms"] == pytest.approx(5.0, rel=0.01)
    assert out["error_rate"] == 0.0


def test_parse_oha_output_handles_nan_and_us() -> None:
    """oha sometimes uses ``us`` and may emit ``NaN`` for low-traffic runs."""
    sample = """
Summary:
  Success rate:	0.00%
  Requests/sec:	0.00
  Average:	NaN ns

Response time distribution:
  50.00% in NaN ms
  95.00% in 150.00 us
  99.00% in 1.20 ms
"""
    out = api._parse_oha_output(sample)
    # NaN entries should be ignored (0.0 by default).
    assert out["p50_ms"] == 0.0
    # Microseconds are converted to ms.
    assert out["p95_ms"] == pytest.approx(0.150, rel=0.01)
    assert out["p99_ms"] == pytest.approx(1.20, rel=0.01)
    assert out["error_rate"] == 100.0
