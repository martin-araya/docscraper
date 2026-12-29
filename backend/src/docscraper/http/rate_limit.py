"""Per-host rate limiter for the HTTP client (Phase 29 B.4).

Two implementations are provided:

* :class:`RateLimiter` — the original per-host gap-and-lock. Kept as
  an alias for tests and external callers that pin the old behaviour.
* :class:`TokenBucketRateLimiter` — the new adaptive token-bucket
  used by :class:`docscraper.http.client.HttpClient`. Each host has a
  bucket of capacity ``concurrent_per_host`` that refills at
  ``1 / max(crawl_delay_s, 0)`` tokens/second. ``concurrent_per_host``
  in-flight requests can run at once; further requests wait until a
  token is available.

The bucket model is preferred over the gap-and-lock for two reasons:

1. **Adaptive:** the bucket refills smoothly, so a burst of 4
   requests at t=0 is followed by a steady ~1 request/second when
   ``crawl_delay_s = 1``. The old gap-and-lock would serialize
   everything, costing a full 1s per request after the first.

2. **Per-host concurrency:** ``concurrent_per_host=4`` lets 4
   requests to ``example.com`` fly in parallel, then waits. CDNs
   routinely handle 4 concurrent connections per client.
"""

from __future__ import annotations

import asyncio
import time
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from dataclasses import dataclass


class RateLimiter:
    """Backwards-compatible alias for the original gap-and-lock limiter.

    New code should use :class:`TokenBucketRateLimiter`. The original
    is kept for tests that exercise the serial behaviour explicitly
    and for any third-party caller that imports the symbol by name.
    """

    def __init__(self, default_delay_s: float) -> None:
        self._default_delay_s = max(0.0, default_delay_s)
        self._per_host_delay: dict[str, float] = {}
        self._locks: dict[str, asyncio.Lock] = {}
        self._last_request: dict[str, float] = {}

    def set_delay(self, host: str, delay_s: float) -> None:
        """Override the delay for ``host`` (e.g. from ``Retry-After``)."""
        self._per_host_delay[host.lower()] = max(0.0, delay_s)

    def delay_for(self, host: str) -> float:
        return self._per_host_delay.get(host.lower(), self._default_delay_s)

    def _lock_for(self, host: str) -> asyncio.Lock:
        host = host.lower()
        lock = self._locks.get(host)
        if lock is None:
            lock = asyncio.Lock()
            self._locks[host] = lock
        return lock

    @asynccontextmanager
    async def for_host(self, host: str) -> AsyncIterator[None]:
        """Hold the lock for ``host`` and sleep so the minimum interval
        between successive releases is respected.
        """
        host = host.lower()
        lock = self._lock_for(host)
        async with lock:
            delay = self.delay_for(host)
            if delay > 0:
                now = time.monotonic()
                last = self._last_request.get(host, 0.0)
                wait = delay - (now - last)
                if wait > 0:
                    await asyncio.sleep(wait)
            yield
            self._last_request[host] = time.monotonic()


@dataclass
class _HostBucket:
    """Per-host state for the token bucket."""

    capacity: float
    refill_rate: float
    tokens: float
    last_refill: float
    # Temporary overrides applied via ``set_delay`` (e.g. ``Retry-After``).
    # The next ``acquire`` consumes them and the host returns to the
    # configured refill rate.
    delay_override: float | None = None
    delay_until: float = 0.0
    capacity_override: float | None = None


class TokenBucketRateLimiter:
    """Adaptive per-host token-bucket limiter.

    Each host gets an independent bucket of capacity
    ``concurrent_per_host`` that refills at ``1 / max(crawl_delay_s, 0)``
    tokens per second. Acquiring one token waits until a token is
    available, then decrements the bucket by one. Refill is computed
    lazily on each ``acquire`` so an idle host does not pay the
    syscall cost.

    Concurrency model: the bucket counter is a plain float mutated
    under no lock. ``asyncio`` is single-threaded so the
    read-refill-decrement sequence is atomic from the event loop's
    point of view. Multiple coroutines waiting on the same host are
    served in FIFO order (Python's ``asyncio.Lock`` fairness).

    ``set_delay(host, delay_s)`` applies a minimum delay (in seconds)
    between tokens, used to honour ``Retry-After`` headers. The
    override is consumed on the next ``acquire`` and the bucket
    capacity is rebuilt to match the new rate.
    """

    def __init__(
        self,
        default_delay_s: float,
        *,
        concurrent_per_host: int = 4,
    ) -> None:
        self._default_delay_s = max(0.0, default_delay_s)
        self._default_concurrent = max(1, int(concurrent_per_host))
        self._hosts: dict[str, _HostBucket] = {}
        self._locks: dict[str, asyncio.Lock] = {}

    def _lock_for(self, host: str) -> asyncio.Lock:
        host = host.lower()
        lock = self._locks.get(host)
        if lock is None:
            lock = asyncio.Lock()
            self._locks[host] = lock
        return lock

    def _bucket_for(self, host: str) -> _HostBucket:
        host = host.lower()
        bucket = self._hosts.get(host)
        if bucket is None:
            capacity = float(self._default_concurrent)
            rate = 1.0 / self._default_delay_s if self._default_delay_s > 0 else float("inf")
            bucket = _HostBucket(
                capacity=capacity,
                refill_rate=rate,
                tokens=capacity,
                last_refill=time.monotonic(),
            )
            self._hosts[host] = bucket
        return bucket

    def set_delay(self, host: str, delay_s: float) -> None:
        """Apply a temporary delay for ``host`` (e.g. ``Retry-After``).

        The next acquire on that host waits at least ``delay_s`` seconds.
        The override is consumed by that acquire: afterwards the host goes
        back to the configured ``crawl_delay_s`` rate. A permanent override
        would penalise the whole run for a single transient error.
        """
        host = host.lower()
        delay_s = max(0.0, delay_s)
        bucket = self._bucket_for(host)
        bucket.delay_override = delay_s
        bucket.delay_until = time.monotonic() + delay_s
        bucket.tokens = min(bucket.tokens, 1.0 if delay_s > 0 else bucket.capacity)
        bucket.last_refill = time.monotonic()

    def delay_for(self, host: str) -> float:
        """Return the effective per-token delay for ``host`` (seconds)."""
        host = host.lower()
        bucket = self._hosts.get(host)
        if bucket is None:
            return self._default_delay_s
        if bucket.delay_override is not None:
            return bucket.delay_override
        if bucket.refill_rate == float("inf") or bucket.refill_rate <= 0:
            return 0.0
        return 1.0 / bucket.refill_rate

    def reset(self, host: str | None = None) -> None:
        """Forget all bucket state. Test helper; not used at runtime."""
        if host is None:
            self._hosts.clear()
        else:
            self._hosts.pop(host.lower(), None)

    @asynccontextmanager
    async def for_host(self, host: str) -> AsyncIterator[None]:
        """Acquire a token for ``host`` and yield while the request runs.

        The per-host lock only protects the token bookkeeping: it is
        released once the token is granted, so ``concurrent_per_host``
        requests may be in flight at the same time. The bucket keeps the
        *start rate* at ``1 / crawl_delay_s``.
        """
        host = host.lower()
        lock = self._lock_for(host)
        async with lock:
            await self._acquire(host)
        yield

    async def _acquire(self, host: str) -> None:
        bucket = self._bucket_for(host)
        while True:
            now = time.monotonic()
            elapsed = now - bucket.last_refill
            if bucket.refill_rate == float("inf") or bucket.refill_rate <= 0:
                # Infinite refill (delay=0) or degenerate rate: the
                # bucket tops up immediately. We still need to yield to
                # the event loop so other coroutines can run, but the
                # wait is microseconds, not a fraction of the period.
                bucket.tokens = bucket.capacity
            else:
                bucket.tokens = min(
                    bucket.capacity,
                    bucket.tokens + elapsed * bucket.refill_rate,
                )
            bucket.last_refill = now
            if bucket.tokens >= 1.0:
                bucket.tokens -= 1.0
                override_until = bucket.delay_until
                bucket.delay_override = None
                bucket.delay_until = 0.0
                if override_until > time.monotonic():
                    await asyncio.sleep(override_until - time.monotonic())
                return
            # Wait until the next token is available.
            if bucket.refill_rate == float("inf") or bucket.refill_rate <= 0:
                # Should be unreachable now (tokens == capacity at
                # this point). Sleep a tiny amount and retry to be
                # defensive.
                await asyncio.sleep(0.001)
                continue
            wait = (1.0 - bucket.tokens) / bucket.refill_rate
            await asyncio.sleep(wait)


__all__ = [
    "RateLimiter",
    "TokenBucketRateLimiter",
]
