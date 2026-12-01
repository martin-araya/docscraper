"""Tests for BrowserPool with a stub playwright factory (Phase 31 update).

The pool now returns :class:`TrackedPage` objects (which wrap the raw
Page in ``.page``). The tests access ``acquired.page`` to compare
against the factory output. Recycling and queue-priority behaviour
have their own test modules.
"""

from __future__ import annotations

import asyncio
from queue import Full as QueueFull

import pytest

from docscraper.render.config import RenderConfig
from docscraper.render.pool import BrowserPool

from .conftest import _StubPage


def _pages(*pages: _StubPage) -> list[_StubPage]:
    return list(pages)


async def test_pool_acquire_release_round_trip() -> None:
    page = _StubPage()
    config = RenderConfig(max_pages=2)

    async def factory() -> list[_StubPage]:
        return _pages(page)

    pool = BrowserPool(config, playwright_factory=factory)
    await pool._start()
    try:
        acquired = await pool.acquire()
        assert acquired.page is page
        assert pool.stats() == {"max_pages": 2, "pages_idle": 0}
        await pool.release(acquired)
        assert pool.stats() == {"max_pages": 2, "pages_idle": 1}
    finally:
        await pool.close()


async def test_pool_acquire_times_out_when_empty() -> None:
    config = RenderConfig(max_pages=1, pool_acquire_timeout_s=0.1)

    async def factory() -> list[_StubPage]:
        return _pages(_StubPage())

    pool = BrowserPool(config, playwright_factory=factory)
    await pool._start()
    try:
        first = await pool.acquire()
        with pytest.raises(asyncio.TimeoutError):
            await pool.acquire()
        await pool.release(first)
    finally:
        await pool.close()


async def test_pool_release_drops_when_full() -> None:
    config = RenderConfig(max_pages=1)
    p1 = _StubPage()
    p2 = _StubPage()

    async def factory() -> list[_StubPage]:
        # Return 2 pages; only p1 fits in the queue, p2 is closed at start.
        return _pages(p1, p2)

    pool = BrowserPool(config, playwright_factory=factory)
    await pool._start()
    try:
        # p1 is in the queue, p2 was already closed during start.
        assert p2.closed is True
        first = await pool.acquire()
        try:
            pool._queue_static.put_nowait(first)
        except QueueFull:
            pass
        await pool.release(first)
        assert first.page.closed is True
    finally:
        await pool.close()


async def test_pool_factory_extra_pages_are_closed() -> None:
    p1 = _StubPage()
    p2 = _StubPage()
    p3 = _StubPage()
    config = RenderConfig(max_pages=2)

    async def factory() -> list[_StubPage]:
        return _pages(p1, p2, p3)

    pool = BrowserPool(config, playwright_factory=factory)
    await pool._start()
    try:
        assert pool.stats()["pages_idle"] == 2
        assert p3.closed is True
    finally:
        await pool.close()


async def test_pool_close_drains_and_closes_browser() -> None:
    config = RenderConfig(max_pages=1)

    class _Browser:
        def __init__(self) -> None:
            self.closed = False

        async def close(self) -> None:
            self.closed = True

    class _PW:
        def __init__(self) -> None:
            self._browser = _Browser()
            self.stopped = False

        async def stop(self) -> None:
            self.stopped = True

    pw = _PW()

    async def factory() -> list[_StubPage]:
        return _pages(_StubPage())  # ignored — we set _pw directly

    pool = BrowserPool(config, playwright_factory=factory)
    pool._pw = pw  # bypass the factory for the close test
    pool._browser = pw._browser
    await pool.close()
    assert pw.stopped is True


async def test_pool_rejects_acquire_after_close() -> None:
    config = RenderConfig(max_pages=1)

    async def factory() -> list[_StubPage]:
        return _pages(_StubPage())

    pool = BrowserPool(config, playwright_factory=factory)
    await pool._start()
    await pool.close()
    with pytest.raises(RuntimeError, match="closed"):
        await pool.acquire()


def test_pool_imports_browser_pool_helper() -> None:
    from docscraper.render.pool import browser_pool
