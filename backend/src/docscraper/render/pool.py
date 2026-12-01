"""Per-process Playwright browser pool.

Owns a single ``Browser`` instance and a fixed-size pool of reusable
``Page`` objects. Allocation blocks (with a timeout) when the pool is
exhausted. Designed to be cheap to mock in unit tests: every operation
on a Page (goto, content, title, close, route) is just an attribute
access on the Playwright handle.

The pool accepts an optional ``playwright_factory`` callable. When
provided, the factory must return a list of *already-created* pages
that the pool will use to fill its queue at start time. This keeps the
production path (real Playwright) and the test path (stubbed pages)
fully decoupled.

Phase 31 additions:

* **Recycling** — each :class:`TrackedPage` tracks the number of
  requests and bytes served. Once either threshold is exceeded, the
  context is closed and replaced with a fresh one on the next
  ``acquire``. This caps the long-tail memory growth of crawls that
  visit the same site thousands of times (Playwright contexts leak
  ~50 KB per page otherwise).
* **Queue priority** — the pool exposes two queues
  (``static`` and ``spa``) with a scheduler that prefers
  ``static`` when both have work, unless the ``spa`` queue has
  been waiting longer than the starvation threshold. Falls back
  to a single FIFO when ``config.queue_priority=False``.
"""

from __future__ import annotations

import asyncio
import time
from collections.abc import Awaitable, Callable
from contextlib import asynccontextmanager, suppress
from typing import TYPE_CHECKING, Any

from docscraper.render.config import RenderConfig

if TYPE_CHECKING:
    pass


class TrackedPage:
    """Wrapper around a Playwright ``Page`` that tracks per-context stats.

    The :attr:`page` attribute is the raw Playwright handle. The
    caller interacts with ``tracked.page.goto(...)`` etc.; the
    tracked wrapper just carries counters so the pool can decide
    when to recycle the underlying context.
    """

    __slots__ = ("_created_at", "context", "page", "stats")

    def __init__(self, page: Any, context: Any) -> None:
        self.page = page
        self.context = context
        self.stats = _ContextStats()
        self._created_at = time.monotonic()

    def record(self, bytes_count: int = 0) -> None:
        """Update the per-context counters after a render."""
        self.stats.requests += 1
        self.stats.bytes_downloaded += bytes_count

    def needs_recycle(self, *, after_requests: int, after_bytes: int) -> bool:
        """Return True if this page has hit one of the recycle thresholds."""
        return bool(
            (after_requests > 0 and self.stats.requests >= after_requests)
            or (after_bytes > 0 and self.stats.bytes_downloaded >= after_bytes)
        )


class _ContextStats:
    __slots__ = ("bytes_downloaded", "requests")

    def __init__(self) -> None:
        self.requests = 0
        self.bytes_downloaded = 0


class BrowserPool:
    """Async pool of reusable Playwright ``Page`` objects.

    Designed to be used as an async context manager::

        async with BrowserPool(config) as pool:
            tracked = await pool.acquire()
            try:
                page = tracked.page
                ...
            finally:
                await pool.release(tracked)

    For tests, pass ``playwright_factory`` that returns a list of stub
    pages the pool will use to satisfy :meth:`acquire`.
    """

    def __init__(
        self,
        config: RenderConfig,
        *,
        playwright_factory: Callable[[], Awaitable[list[Any]]] | None = None,
    ) -> None:
        self._config = config
        self._playwright_factory = playwright_factory
        self._browser: Any = None
        self._pw: Any = None
        self._closed = False
        # Phase 31: split into two queues. When queue_priority is
        # disabled, only ``_queue_static`` is used (the spa queue is
        # still drained for backward compatibility but never read from).
        self._queue_static: asyncio.Queue[TrackedPage] = asyncio.Queue(maxsize=config.max_pages)
        self._queue_spa: asyncio.Queue[TrackedPage] = asyncio.Queue(maxsize=config.max_pages)
        # Tracks when each spa request arrived; used by the scheduler
        # to honour the starvation threshold. Keyed by a monotonically
        # increasing id assigned at enqueue time.
        self._spa_wait_starts: dict[int, float] = {}
        self._spa_next_id: int = 0
        # The single-FIFO alias used when queue_priority is False
        # (RenderClient can call either ``acquire(kind="static")`` or
        # ``acquire(kind="spa")``; both pop from the same queue in
        # that mode).

    async def __aenter__(self) -> BrowserPool:
        await self._start()
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self.close()

    async def _start(self) -> None:
        if self._pw is not None or self._browser is not None:
            return
        if self._playwright_factory is not None:
            pages = await self._playwright_factory()
            tracked = [TrackedPage(p, context=None) for p in pages[: self._config.max_pages]]
            for tp in tracked:
                try:
                    self._queue_static.put_nowait(tp)
                except asyncio.QueueFull:
                    await self._safe_close(tp.page)
                    break
            # Close any pages that didn't fit in the pool
            for p in pages[self._config.max_pages :]:
                await self._safe_close(p)
            return

        from playwright.async_api import async_playwright

        self._pw = await async_playwright().start()
        kwargs: dict[str, Any] = {"headless": self._config.headless}
        if self._config.browser == "chromium":
            self._browser = await self._pw.chromium.launch(**kwargs)
        elif self._config.browser == "firefox":
            self._browser = await self._pw.firefox.launch(**kwargs)
        elif self._config.browser == "webkit":
            self._browser = await self._pw.webkit.launch(**kwargs)
        else:
            raise ValueError(f"unsupported browser: {self._config.browser!r}")

        for _ in range(self._config.max_pages):
            ctx = await self._browser.new_context(
                user_agent=self._config.user_agent,
                viewport={
                    "width": self._config.viewport_width,
                    "height": self._config.viewport_height,
                },
                locale=self._config.locale,
                timezone_id=self._config.timezone_id,
            )
            page = await ctx.new_page()
            tp = TrackedPage(page, ctx)
            try:
                self._queue_static.put_nowait(tp)
            except asyncio.QueueFull:  # pragma: no cover
                await self._safe_close(page)
                break

    def _enqueue(
        self,
        queue: asyncio.Queue[TrackedPage],
        tp: TrackedPage,
    ) -> bool:
        """Push ``tp`` back into ``queue``; close it on back-pressure."""
        try:
            queue.put_nowait(tp)
        except asyncio.QueueFull:
            return False
        return True

    async def acquire(self, kind: str = "static") -> TrackedPage:
        """Return a tracked Page from the pool, honouring the priority queue.

        ``kind`` is ``"static"`` or ``"spa"``. With queue priority
        enabled, the scheduler drains the static queue first unless
        the oldest spa request has been waiting more than the
        configured threshold. With queue priority disabled, both
        kinds are served FIFO from the static queue.
        """
        if self._closed:
            raise RuntimeError("BrowserPool is closed")

        if not self._config.queue_priority or kind == "static":
            return await asyncio.wait_for(
                self._queue_static.get(),
                timeout=self._config.pool_acquire_timeout_s,
            )
        # kind == "spa" with priority: pop from spa queue, but if it
        # is empty and a static is available, hand it back later via
        # the starvation rule.
        try:
            return await asyncio.wait_for(
                self._queue_spa.get(),
                timeout=self._wait_for_spa_or_starvation(),
            )
        except TimeoutError:
            # Fall back to the static queue.
            return await asyncio.wait_for(
                self._queue_static.get(),
                timeout=self._config.pool_acquire_timeout_s,
            )

    def _wait_for_spa_or_starvation(self) -> float:
        """How long the spa caller should block before the scheduler
        gives up and serves a static page (Phase 31 starvation rule)."""
        if not self._spa_wait_starts:
            return self._config.pool_acquire_timeout_s
        oldest = min(self._spa_wait_starts.values())
        elapsed = time.monotonic() - oldest
        return max(0.0, self._config.spa_starvation_threshold_s - elapsed)

    async def request_spa(self) -> int:
        """Mark a SPA request as pending; returns an opaque ticket id.

        Called by :class:`RenderClient` to register interest in the
        SPA queue before :meth:`acquire` blocks on it. The id is used
        to compute starvation in :meth:`acquire`.
        """
        ticket = self._spa_next_id
        self._spa_next_id += 1
        self._spa_wait_starts[ticket] = time.monotonic()
        return ticket

    async def release(self, tracked: TrackedPage) -> None:
        """Return ``tracked`` to the pool.

        If the tracked page has hit a recycle threshold, the
        underlying context is closed and a fresh one is created
        (when the pool is not closing). The fresh context replaces
        the tracked page in the queue.

        On back-pressure (queue full and the page does not need
        recycling), the page is closed instead.
        """
        if self._closed:
            await self._safe_close(tracked.page)
            return

        # Recycling check.
        if tracked.needs_recycle(
            after_requests=self._config.recycle_after_requests,
            after_bytes=self._config.recycle_after_bytes,
        ):
            await self._recycle(tracked)
            return

        target = self._queue_static
        if self._enqueue(target, tracked):
            return
        # Back-pressure: close the page.
        await self._safe_close(tracked.page)

    async def submit_spa(self, tracked: TrackedPage, ticket: int) -> None:
        """Variant of :meth:`release` for SPA requests. The tracked
        page is enqueued in the SPA queue and the starvation ticket
        is cleared."""
        self._spa_wait_starts.pop(ticket, None)
        if self._closed:
            await self._safe_close(tracked.page)
            return
        if tracked.needs_recycle(
            after_requests=self._config.recycle_after_requests,
            after_bytes=self._config.recycle_after_bytes,
        ):
            await self._recycle(tracked)
            return
        if not self._enqueue(self._queue_spa, tracked):
            await self._safe_close(tracked.page)

    async def _recycle(self, tracked: TrackedPage) -> None:
        """Close the underlying context and create a fresh tracked page.

        Used by :meth:`release` / :meth:`submit_spa` when the
        thresholds are hit. The fresh tracked page goes back to the
        static queue (the assumption is that recycled pages start
        with a clean slate; the SPA queue is a separate work stream).
        """
        # Close the old context/page. In the test path there is no
        # real context; we just close the page.
        await self._safe_close(tracked.page)
        if tracked.context is not None:
            with suppress(Exception):
                await tracked.context.close()

        if self._browser is None:
            # Test mode: nothing to replace with.
            return
        try:
            ctx = await self._browser.new_context(
                user_agent=self._config.user_agent,
                viewport={
                    "width": self._config.viewport_width,
                    "height": self._config.viewport_height,
                },
                locale=self._config.locale,
                timezone_id=self._config.timezone_id,
            )
            page = await ctx.new_page()
        except Exception:  # pragma: no cover - browser may be gone
            return
        fresh = TrackedPage(page, ctx)
        if not self._enqueue(self._queue_static, fresh):
            await self._safe_close(fresh.page)

    async def close(self) -> None:
        if self._closed:
            return
        self._closed = True
        await self._drain_queue(self._queue_static)
        await self._drain_queue(self._queue_spa)
        if self._browser is not None:
            with suppress(Exception):
                await self._browser.close()
            self._browser = None
        if self._pw is not None:
            with suppress(Exception):
                await self._pw.stop()
            self._pw = None

    async def _drain_queue(self, queue: asyncio.Queue[TrackedPage]) -> None:
        while not queue.empty():
            try:
                tp = queue.get_nowait()
            except asyncio.QueueEmpty:  # pragma: no cover
                break
            await self._safe_close(tp.page)
            if tp.context is not None:
                with suppress(Exception):
                    await tp.context.close()

    @staticmethod
    async def _safe_close(page: Any) -> None:
        with suppress(Exception):
            await page.close()

    @property
    def config(self) -> RenderConfig:
        return self._config

    def stats(self) -> dict[str, int]:
        return {
            "max_pages": self._config.max_pages,
            "pages_idle": self._queue_static.qsize() + self._queue_spa.qsize(),
        }


@asynccontextmanager
async def browser_pool(
    config: RenderConfig,
    *,
    playwright_factory: Callable[[], Awaitable[list[Any]]] | None = None,
) -> Any:
    """Async context manager shorthand for :class:`BrowserPool`."""
    pool = BrowserPool(config, playwright_factory=playwright_factory)
    try:
        await pool._start()
        yield pool
    finally:
        await pool.close()


__all__ = ["BrowserPool", "TrackedPage", "browser_pool"]
