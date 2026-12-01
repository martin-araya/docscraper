"""Async Playwright-based render client.

The client owns a :class:`BrowserPool` and provides :meth:`render` to
navigate to a URL, optionally wait for a CSS selector, and return the
rendered HTML. Sync callers (the CLI) use :meth:`render_sync` which
wraps :func:`asyncio.run`.

The client is independent of :class:`docscraper.http.client.HttpClient`;
Fase 9 (Adapter) composes both. The :class:`docscraper.render.detector.JsDetector`
decides when to escalate from the HTTP client to a render.
"""

from __future__ import annotations

import asyncio
import time
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from typing import Any

from docscraper.render.config import RenderConfig
from docscraper.render.pool import BrowserPool


@dataclass(frozen=True)
class RenderResult:
    """Result of a single :meth:`RenderClient.render` call."""

    url: str
    final_url: str
    status: int  # 0 if navigation failed
    html: str | None
    title: str | None
    selector_found: str | None
    headers: dict[str, str] = field(default_factory=dict)
    duration_ms: float = 0.0
    attempts: int = 1
    from_browser: bool = True
    error: str | None = None

    @property
    def ok(self) -> bool:
        return self.status in range(200, 400) and self.html is not None and self.error is None


async def _install_route_handler(page: Any, block_resources: tuple[str, ...]) -> None:
    """Abort the configured resource types (image, font, media, ...)."""
    if not block_resources:
        return
    blocked = set(block_resources)

    async def _route(route: Any) -> None:
        try:
            resource_type = route.request.resource_type
        except Exception:
            resource_type = None
        if resource_type in blocked:
            await route.abort()
        else:
            await route.continue_()

    await page.route("**/*", _route)


class RenderClient:
    """Playwright-backed renderer.

    Use as an async context manager so the pool is closed on exit::

        async with RenderClient(config) as client:
            result = await client.render(url)
    """

    def __init__(
        self,
        config: RenderConfig,
        *,
        pool: BrowserPool | None = None,
        playwright_factory: Callable[[], Awaitable[list[Any]]] | None = None,
    ) -> None:
        self._config = config
        self._owns_pool = pool is None
        self._pool = pool or BrowserPool(config, playwright_factory=playwright_factory)

    @classmethod
    def from_settings(
        cls,
        settings: Any,
        *,
        playwright_factory: Callable[[], Awaitable[list[Any]]] | None = None,
    ) -> RenderClient:
        return cls(
            RenderConfig.from_settings(settings),
            playwright_factory=playwright_factory,
        )

    async def __aenter__(self) -> RenderClient:
        await self._pool._start()
        return self

    async def __aexit__(self, *exc: object) -> None:
        if self._owns_pool:
            await self._pool.close()

    @property
    def pool(self) -> BrowserPool:
        return self._pool

    async def render(
        self,
        url: str,
        *,
        selector: str | None = None,
        wait_until: str | None = None,
        timeout_s: float | None = None,
    ) -> RenderResult:
        """Navigate to ``url`` and return the rendered HTML."""
        from typing import Literal

        WaitUntilT = Literal["commit", "domcontentloaded", "load", "networkidle"]
        wait_until_value: WaitUntilT | None = None
        candidate = wait_until or self._config.wait_until
        if candidate in ("commit", "domcontentloaded", "load", "networkidle"):
            wait_until_value = candidate  # type: ignore[assignment]
        timeout = timeout_s or self._config.timeout_s
        start = time.perf_counter()
        tracked = await self._pool.acquire()
        page = tracked.page
        try:
            await _install_route_handler(page, self._config.block_resources)
            response = await page.goto(url, wait_until=wait_until_value, timeout=timeout * 1000)
            if selector:
                try:
                    await page.wait_for_selector(selector, timeout=timeout * 1000)
                except Exception as exc:
                    duration_ms = (time.perf_counter() - start) * 1000
                    return RenderResult(
                        url=url,
                        final_url=str(page.url),
                        status=0,  # selector timeout — caller treats as failure
                        html=None,
                        title=None,
                        selector_found=None,
                        duration_ms=duration_ms,
                        attempts=1,
                        from_browser=True,
                        error=f"selector {selector!r} not found: {exc}",
                    )
            html = await page.content()
            title = await page.title()
            # Phase 31: record the bytes we served so the pool can
            # recycle the context once the threshold is hit.
            if html is not None:
                tracked.record(bytes_count=len(html.encode("utf-8")))
            headers: dict[str, str] = {}
            if response is not None:
                try:
                    headers = dict(response.headers)
                except Exception:
                    headers = {}
            duration_ms = (time.perf_counter() - start) * 1000
            return RenderResult(
                url=url,
                final_url=str(page.url),
                status=response.status if response else 0,
                html=html,
                title=title,
                selector_found=selector if selector else None,
                headers=headers,
                duration_ms=duration_ms,
                attempts=1,
                from_browser=True,
            )
        except Exception as exc:
            duration_ms = (time.perf_counter() - start) * 1000
            return RenderResult(
                url=url,
                final_url=url,
                status=0,
                html=None,
                title=None,
                selector_found=None,
                duration_ms=duration_ms,
                attempts=1,
                from_browser=True,
                error=f"{type(exc).__name__}: {exc}",
            )
        finally:
            await self._pool.release(tracked)

    def render_sync(
        self,
        url: str,
        *,
        selector: str | None = None,
        wait_until: str | None = None,
        timeout_s: float | None = None,
    ) -> RenderResult:
        """Synchronous wrapper around :meth:`render` for the CLI."""
        if self._owns_pool and not self._pool._pw:
            return asyncio.run(
                self._render_with_pool_start(
                    url,
                    selector=selector,
                    wait_until=wait_until,
                    timeout_s=timeout_s,
                )
            )
        return asyncio.run(
            self.render(
                url,
                selector=selector,
                wait_until=wait_until,
                timeout_s=timeout_s,
            )
        )

    async def _render_with_pool_start(
        self,
        url: str,
        *,
        selector: str | None,
        wait_until: str | None,
        timeout_s: float | None,
    ) -> RenderResult:
        await self._pool._start()
        try:
            return await self.render(
                url,
                selector=selector,
                wait_until=wait_until,
                timeout_s=timeout_s,
            )
        finally:
            if self._owns_pool:
                await self._pool.close()


__all__ = ["RenderClient", "RenderResult"]
