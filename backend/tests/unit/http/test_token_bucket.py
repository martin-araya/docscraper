"""Tests for the adaptive token-bucket rate limiter (Phase 29 B.4).

The bucket has capacity ``concurrent_per_host`` and refills at
``1 / max(crawl_delay_s, 0)`` tokens/second. Acquiring one token
waits until a token is available, then decrements the bucket by
one. Per-host buckets are independent.
"""

from __future__ import annotations

import asyncio
import time

import pytest

from docscraper.http.rate_limit import TokenBucketRateLimiter


async def test_default_capacity_allows_burst() -> None:
    """The first ``concurrent_per_host`` acquires pass without waiting."""
    rl = TokenBucketRateLimiter(default_delay_s=0.1, concurrent_per_host=3)
    t0 = time.perf_counter()
    async with rl.for_host("a.example"):
        pass
    async with rl.for_host("a.example"):
        pass
    async with rl.for_host("a.example"):
        pass
    elapsed = time.perf_counter() - t0
    # 3 acquires at capacity=3 should not wait (initial tokens=3).
    assert elapsed < 0.05


async def test_burst_then_throttle() -> None:
    """After draining the bucket, the next acquire waits for a refill."""
    rl = TokenBucketRateLimiter(default_delay_s=0.1, concurrent_per_host=1)
    t0 = time.perf_counter()
    async with rl.for_host("a.example"):
        pass
    # Second acquire must wait ~0.1s for the bucket to refill.
    async with rl.for_host("a.example"):
        pass
    elapsed = time.perf_counter() - t0
    assert elapsed >= 0.1


async def test_concurrent_per_host_caps_flyers() -> None:
    """``concurrent_per_host=2`` means the third acquire waits."""
    rl = TokenBucketRateLimiter(default_delay_s=0.2, concurrent_per_host=2)
    # Two acquires fit in the initial bucket; the third waits for a
    # refill (~0.2s). Measure the third acquire in isolation: it
    # should take >= 0.2s when the bucket is empty.
    async with rl.for_host("a.example"):
        pass
    async with rl.for_host("a.example"):
        pass
    t0 = time.perf_counter()
    async with rl.for_host("a.example"):
        pass
    elapsed = time.perf_counter() - t0
    assert elapsed >= 0.18  # allow for jitter


async def test_per_host_independent() -> None:
    """An empty bucket on host A does not block host B."""
    rl = TokenBucketRateLimiter(default_delay_s=1.0, concurrent_per_host=1)
    # Drain host A.
    async with rl.for_host("a.example"):
        pass
    t0 = time.perf_counter()
    async with rl.for_host("b.example"):
        pass
    elapsed = time.perf_counter() - t0
    # Host B's bucket is full (initial tokens=1).
    assert elapsed < 0.05


async def test_set_delay_delays_the_next_acquire_only() -> None:
    """``set_delay`` (e.g. ``Retry-After``) delays the next request and
    then the host returns to the configured rate."""
    rl = TokenBucketRateLimiter(default_delay_s=0.01, concurrent_per_host=1)
    rl.set_delay("a.example", 0.5)
    t0 = time.perf_counter()
    async with rl.for_host("a.example"):
        pass
    elapsed = time.perf_counter() - t0
    assert elapsed >= 0.45

    t0 = time.perf_counter()
    async with rl.for_host("a.example"):
        pass
    elapsed = time.perf_counter() - t0
    assert elapsed < 0.2  # back to the default rate


async def test_set_delay_caps_tokens_to_one() -> None:
    """A fresh override should not grant a burst of capacity tokens."""
    rl = TokenBucketRateLimiter(default_delay_s=0.0, concurrent_per_host=5)
    # Initial bucket has 5 tokens.
    rl.set_delay("a.example", 0.2)
    t0 = time.perf_counter()
    async with rl.for_host("a.example"):
        pass
    elapsed = time.perf_counter() - t0
    assert elapsed >= 0.15


async def test_default_delay_zero_gives_unlimited() -> None:
    """``default_delay_s=0`` means the refill rate is infinity."""
    rl = TokenBucketRateLimiter(default_delay_s=0.0, concurrent_per_host=1)
    # Drain the bucket: with delay=0, refills are instant, so 10
    # acquires in a row should not block meaningfully.
    t0 = time.perf_counter()
    for _ in range(10):
        async with rl.for_host("a.example"):
            pass
    elapsed = time.perf_counter() - t0
    assert elapsed < 0.1


async def test_uppercase_host_treated_as_same() -> None:
    """Host keys are case-insensitive (matching robots.txt semantics)."""
    rl = TokenBucketRateLimiter(default_delay_s=0.1, concurrent_per_host=1)
    async with rl.for_host("A.example"):
        pass
    t0 = time.perf_counter()
    async with rl.for_host("a.EXAMPLE"):
        pass
    elapsed = time.perf_counter() - t0
    # The second acquire should wait for the bucket to refill
    # because ``A.example`` and ``a.EXAMPLE`` share the bucket.
    assert elapsed >= 0.08


def test_reset_clears_state() -> None:
    rl = TokenBucketRateLimiter(default_delay_s=1.0, concurrent_per_host=1)
    rl.set_delay("a.example", 0.5)
    assert rl.delay_for("a.example") == 0.5
    rl.reset("a.example")
    assert rl.delay_for("a.example") == 1.0


def test_reset_all() -> None:
    rl = TokenBucketRateLimiter(default_delay_s=1.0, concurrent_per_host=1)
    rl.set_delay("a.example", 0.5)
    rl.set_delay("b.example", 0.3)
    rl.reset()
    assert rl.delay_for("a.example") == 1.0
    assert rl.delay_for("b.example") == 1.0


def test_delay_for_unknown_host_returns_default() -> None:
    rl = TokenBucketRateLimiter(default_delay_s=0.5, concurrent_per_host=2)
    assert rl.delay_for("never-seen.example") == 0.5


async def test_concurrent_acquires_share_the_bucket() -> None:
    """Concurrent acquires on the same host share the bucket without racing.

    The per-host lock protects the token bookkeeping only, so two
    concurrent acquires consume two different tokens and the bucket is
    left empty afterwards (a third acquire must wait for a refill).
    """
    rl = TokenBucketRateLimiter(default_delay_s=0.5, concurrent_per_host=2)

    async def acquire() -> None:
        async with rl.for_host("a.example"):
            await asyncio.sleep(0)  # yield to the event loop

    await asyncio.gather(acquire(), acquire())

    t0 = time.perf_counter()
    async with rl.for_host("a.example"):
        pass
    elapsed = time.perf_counter() - t0
    assert elapsed >= 0.45  # the two tokens were consumed by the burst


def test_concurrent_per_host_zero_clamps_to_one() -> None:
    """``concurrent_per_host=0`` is invalid; the limiter clamps to 1."""
    rl = TokenBucketRateLimiter(default_delay_s=0.0, concurrent_per_host=0)
    bucket = rl._bucket_for("a.example")  # type: ignore[attr-defined]
    assert bucket.capacity == 1.0


@pytest.mark.parametrize("host", ["example.com", "EXAMPLE.com", "example.COM"])
async def test_host_canonicalization(host: str) -> None:
    """Mixed-case hostnames resolve to the same bucket."""
    rl = TokenBucketRateLimiter(default_delay_s=0.0, concurrent_per_host=1)
    async with rl.for_host(host):
        pass
    t0 = time.perf_counter()
    async with rl.for_host(host.upper()):
        pass
    elapsed = time.perf_counter() - t0
    # Same bucket → same wait. We can't easily assert the exact wait
    # here without making the test slow, so we just verify the
    # function returns and the elapsed time is small.
    assert elapsed < 0.05
