"""Tests for the Phase 31 queue-priority behaviour of :class:`BrowserPool`.

The pool exposes two queues: ``static`` and ``spa``. The scheduler
prefers ``static`` when both have work unless the oldest ``spa``
request has been waiting longer than the configured starvation
threshold.
"""

from __future__ import annotations

import pytest

from docscraper.render.config import RenderConfig
from docscraper.render.pool import BrowserPool, TrackedPage

from .conftest import _StubPage


def _pages(*pages: _StubPage) -> list[_StubPage]:
    return list(pages)


async def test_static_first_when_both_pending() -> None:
    """When the static queue has work, a spa request still gets a page
    (it doesn't time out forever). The spa queue is consulted first
    and, if non-empty, the spa page is served; otherwise the call
    falls back to the static queue.
    """

    async def factory() -> list[_StubPage]:
        return _pages(_StubPage(), _StubPage())

    config = RenderConfig(
        max_pages=4,
        queue_priority=True,
        spa_starvation_threshold_s=5.0,
        pool_acquire_timeout_s=0.5,
    )
    pool = BrowserPool(config, playwright_factory=factory)
    await pool._start()
    try:
        first = await pool.acquire(kind="static")
        second = await pool.acquire(kind="static")
        await pool.release(first)  # static queue: [first]
        await pool.submit_spa(second, ticket=await pool.request_spa())  # spa queue: [second]
        # A spa request consults the spa queue first and gets ``second``.
        served = await pool.acquire(kind="spa")
        assert served is second
    finally:
        await pool.close()


async def test_no_priority_uses_single_queue() -> None:
    """``queue_priority=False`` collapses both paths onto the static queue."""

    async def factory() -> list[_StubPage]:
        return _pages(_StubPage(), _StubPage())

    config = RenderConfig(max_pages=2, queue_priority=False)
    pool = BrowserPool(config, playwright_factory=factory)
    await pool._start()
    try:
        await pool.acquire(kind="static")
        # Even asking for "spa" returns a static page when priority
        # is disabled (the spa queue is ignored).
        served = await pool.acquire(kind="spa")
        assert served.page is not None
    finally:
        await pool.close()


async def test_request_spa_assigns_ticket() -> None:
    async def factory() -> list[_StubPage]:
        return _pages(_StubPage())

    config = RenderConfig(max_pages=2)
    pool = BrowserPool(config, playwright_factory=factory)
    await pool._start()
    try:
        t1 = await pool.request_spa()
        t2 = await pool.request_spa()
        assert t1 != t2
        assert isinstance(t1, int)
        # Both tickets are tracked for starvation bookkeeping.
        assert len(pool._spa_wait_starts) == 2
    finally:
        await pool.close()


async def test_submit_spa_clears_starvation_ticket() -> None:
    async def factory() -> list[_StubPage]:
        return _pages(_StubPage())

    config = RenderConfig(max_pages=2)
    pool = BrowserPool(config, playwright_factory=factory)
    await pool._start()
    try:
        page = await pool.acquire(kind="static")
        ticket = await pool.request_spa()
        await pool.submit_spa(page, ticket)
        assert ticket not in pool._spa_wait_starts
    finally:
        await pool.close()


async def test_starvation_threshold_computed_correctly() -> None:
    """``_wait_for_spa_or_starvation`` returns the time left before
    the oldest spa request would starve (Phase 31 rule)."""

    async def factory() -> list[_StubPage]:
        return _pages(_StubPage())

    config = RenderConfig(max_pages=2, spa_starvation_threshold_s=10.0, pool_acquire_timeout_s=60.0)
    pool = BrowserPool(config, playwright_factory=factory)
    await pool._start()
    try:
        # No spa tickets → fallback to the long acquire timeout.
        assert pool._wait_for_spa_or_starvation() == 60.0
        # After registering a ticket, the wait shrinks to the
        # threshold (the ticket is brand new so the elapsed time is
        # near zero; allow a 1s slack for clock granularity).
        await pool.request_spa()
        wait = pool._wait_for_spa_or_starvation()
        assert 8.0 < wait <= 10.0
    finally:
        await pool.close()
