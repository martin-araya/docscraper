"""Playwright-based render fallback (Phase 6).

The :class:`RenderClient` is independent of :class:`docscraper.http.client.HttpClient`;
Fase 9 (Adapter) composes them. Today, the CLI subcommand
``docscraper render <url>`` is the only consumer.
"""

from docscraper.render.client import RenderClient, RenderResult
from docscraper.render.config import DEFAULT_BLOCKED_RESOURCES, RenderConfig
from docscraper.render.detector import JsDetector
from docscraper.render.pool import BrowserPool, browser_pool

__all__ = [
    "BrowserPool",
    "DEFAULT_BLOCKED_RESOURCES",
    "JsDetector",
    "RenderClient",
    "RenderConfig",
    "RenderResult",
    "browser_pool",
]
