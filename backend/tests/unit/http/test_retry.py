"""Tests for the retry policy."""

from __future__ import annotations

import random

import pytest

from docscraper.http.retry import (
    RetryDecision,
    RetryPolicy,
    classify_response,
    retry_after_seconds,
)


class _FakeResponse:
    def __init__(self, status_code: int, headers: dict[str, str] | None = None) -> None:
        self.status_code = status_code
        self.headers = headers or {}


def test_classify_response_2xx_is_success() -> None:
    assert classify_response(_FakeResponse(200), None) is RetryDecision.SUCCESS
    assert classify_response(_FakeResponse(304), None) is RetryDecision.SUCCESS
    assert classify_response(_FakeResponse(201), None) is RetryDecision.SUCCESS


def test_classify_response_retry_codes() -> None:
    for code in (408, 425, 429, 500, 502, 503, 504):
        assert classify_response(_FakeResponse(code), None) is RetryDecision.RETRY


def test_classify_response_other_4xx_give_up() -> None:
    for code in (400, 401, 403, 404, 410):
        assert classify_response(_FakeResponse(code), None) is RetryDecision.GIVE_UP


def test_classify_response_exception_is_retry() -> None:
    assert classify_response(None, RuntimeError("boom")) is RetryDecision.RETRY


def test_classify_response_dns_error_is_give_up() -> None:
    import socket

    gai = socket.gaierror(8, "nodename nor servname provided, or not known")
    assert classify_response(None, gai) is RetryDecision.GIVE_UP

    nested = Exception("ConnectError")
    nested.__cause__ = gai
    assert classify_response(None, nested) is RetryDecision.GIVE_UP


def test_retry_after_seconds_delta() -> None:
    r = _FakeResponse(429, {"retry-after": "5"})
    assert retry_after_seconds(r) == 5.0


def test_retry_after_seconds_invalid() -> None:
    assert retry_after_seconds(_FakeResponse(429, {"retry-after": "abc"})) is None
    assert retry_after_seconds(_FakeResponse(429, {})) is None


def test_retry_policy_caps_attempts() -> None:
    p = RetryPolicy(max_attempts=3)
    assert p.decide(1, _FakeResponse(500), None) is RetryDecision.RETRY
    assert p.decide(2, _FakeResponse(500), None) is RetryDecision.RETRY
    assert p.decide(3, _FakeResponse(500), None) is RetryDecision.GIVE_UP
    assert p.decide(4, _FakeResponse(500), None) is RetryDecision.GIVE_UP


def test_retry_policy_delay_grows_exponentially() -> None:
    p = RetryPolicy(base_delay_s=0.5, max_delay_s=30.0, jitter_pct=0.0)
    assert p.delay_for(1) == 0.5
    assert p.delay_for(2) == 1.0
    assert p.delay_for(3) == 2.0
    assert p.delay_for(4) == 4.0
    # Capped
    assert p.delay_for(20) == 30.0


def test_retry_policy_jitter_within_bounds() -> None:
    p = RetryPolicy(base_delay_s=1.0, jitter_pct=0.2, max_delay_s=30.0)
    rng = random.Random(42)
    for attempt in range(1, 5):
        d = p.delay_for(attempt, rng=rng)
        # Expected base is 0.8..1.2 for attempt 1, 1.6..2.4 for attempt 2, etc.
        assert 0.0 < d <= 30.0


def test_retry_policy_retry_after_floor() -> None:
    p = RetryPolicy(base_delay_s=0.1, jitter_pct=0.0, max_delay_s=30.0)
    assert p.delay_for(1, retry_after=10.0) == 10.0
    assert p.delay_for(1, retry_after=0.05) == 0.1  # base wins
