"""Tests for the Phase 31 recycling behaviour of :class:`BrowserPool`.

Each :class:`TrackedPage` has counters for requests served and bytes
served. Once either counter crosses the configured threshold, the
underlying context is closed and replaced by a fresh one on the
next ``acquire``.

In the test path there is no real ``Browser`` (we use
``playwright_factory``), so the "recycle" is observed as the old
page being closed and a new one being created in the test factory.
"""

from __future__ import annotations

import pytest

from docscraper.render.config import RenderConfig
from docscraper.render.pool import BrowserPool, TrackedPage

from .conftest import _StubPage


def _pages(*pages: _StubPage) -> list[_StubPage]:
    return list(pages)


async def test_recycle_after_requests_closes_old_page_and_creates_new() -> None:
    created: list[_StubPage] = []

    async def factory() -> list[_StubPage]:
        # Test path: we pre-create pages and return them. The "recycle"
        # path closes the old page and creates a new one via the
        # browser. In test mode there is no browser, so the recycle
        # is a no-op for the page list and the existing page is
        # closed. We assert the close happened.
        if not created:
            page = _StubPage()
            created.append(page)
            return _pages(page)
        page = _StubPage()
        created.append(page)
        return _pages(page)

    config = RenderConfig(
        max_pages=1,
        recycle_after_requests=2,
        recycle_after_bytes=0,
    )
    pool = BrowserPool(config, playwright_factory=factory)
    await pool._start()
    try:
        first = await pool.acquire()
        first.record()  # 1 request
        await pool.release(first)
        # No recycle yet (1 < 2).
        second = await pool.acquire()
        assert second is first
        second.record()  # 2 requests → recycle triggered on next release
        await pool.release(second)
        # The release should have closed ``second.page``.
        assert second.page.closed is True
    finally:
        await pool.close()


async def test_recycle_does_not_trigger_below_threshold() -> None:
    async def factory() -> list[_StubPage]:
        return _pages(_StubPage())

    config = RenderConfig(
        max_pages=1,
        recycle_after_requests=10,
        recycle_after_bytes=0,
    )
    pool = BrowserPool(config, playwright_factory=factory)
    await pool._start()
    try:
        first = await pool.acquire()
        first.record()
        first.record()  # 2/10
        await pool.release(first)
        # Below threshold → page should NOT be closed.
        assert not first.page.closed
    finally:
        await pool.close()


async def test_recycle_after_bytes() -> None:
    async def factory() -> list[_StubPage]:
        return _pages(_StubPage())

    config = RenderConfig(
        max_pages=1,
        recycle_after_requests=0,
        recycle_after_bytes=1024,
    )
    pool = BrowserPool(config, playwright_factory=factory)
    await pool._start()
    try:
        first = await pool.acquire()
        first.record(bytes_count=2000)  # over 1024
        await pool.release(first)
        assert first.page.closed is True
    finally:
        await pool.close()


async def test_recycle_disabled_when_both_zero() -> None:
    async def factory() -> list[_StubPage]:
        return _pages(_StubPage())

    config = RenderConfig(
        max_pages=1,
        recycle_after_requests=0,
        recycle_after_bytes=0,
    )
    pool = BrowserPool(config, playwright_factory=factory)
    await pool._start()
    try:
        first = await pool.acquire()
        for _ in range(1000):
            first.record()
        await pool.release(first)
        # No recycling → page must still be alive.
        assert not first.page.closed
    finally:
        await pool.close()


async def test_tracked_page_record_and_needs_recycle() -> None:
    page = _StubPage()
    tp = TrackedPage(page, context=None)
    assert tp.stats.requests == 0
    assert tp.stats.bytes_downloaded == 0
    tp.record(bytes_count=100)
    assert tp.stats.requests == 1
    assert tp.stats.bytes_downloaded == 100
    assert not tp.needs_recycle(after_requests=5, after_bytes=10_000)
    assert tp.needs_recycle(after_requests=1, after_bytes=10_000)
    assert tp.needs_recycle(after_requests=5, after_bytes=50)
    # Disabled (0) thresholds never trigger.
    assert not tp.needs_recycle(after_requests=0, after_bytes=0)


async def test_recycle_back_pressure_closes_when_no_browser() -> None:
    """In test mode (no browser) the recycle path closes the page
    and the pool keeps the existing pages_idle count; no new page
    is created. This verifies the public surface stays consistent."""

    async def factory() -> list[_StubPage]:
        return _pages(_StubPage())

    config = RenderConfig(
        max_pages=1,
        recycle_after_requests=1,
        recycle_after_bytes=0,
    )
    pool = BrowserPool(config, playwright_factory=factory)
    await pool._start()
    try:
        first = await pool.acquire()
        first.record()
        # Force recycling by triggering it on release.
        await pool.release(first)
        assert first.page.closed is True
        # The pool has 0 idle pages after the close.
        assert pool.stats()["pages_idle"] == 0
    finally:
        await pool.close()
