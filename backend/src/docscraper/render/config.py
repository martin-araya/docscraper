"""Configuration for the Playwright-based render client.

This module is part of the ``render`` package and is decoupled from
Pydantic-settings. The :class:`Settings` consumed by ``RenderClient`` is
the existing :class:`docscraper.core.config.Settings`.
"""

from __future__ import annotations

import logging
import os
from dataclasses import dataclass

from docscraper import __version__
from docscraper.core.config import Settings

# Resource types that the renderer aborts by default. Images, fonts and
# media are visual/decorative; analytics and manifests are noise.
DEFAULT_BLOCKED_RESOURCES: tuple[str, ...] = (
    "image",
    "font",
    "media",
    "manifest",
)

# Default memory budget (MiB) per Playwright page context. Used by
# :meth:`RenderConfig.from_settings` to auto-size the page pool to
# fit the available RAM on the host. 256 MiB matches the
# ballpark Chromium-headless RSS per context observed during
# the Phase 31 bench.
DEFAULT_MEMORY_PER_PAGE_MB: int = 256

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class RenderConfig:
    """Immutable configuration for :class:`docscraper.render.client.RenderClient`."""

    browser: str = "chromium"  # playwright supports chromium | firefox | webkit
    headless: bool = True
    viewport_width: int = 1280
    viewport_height: int = 800
    user_agent: str = f"docscraper/{__version__} (+https://github.com/local/docscraper)"
    timeout_s: float = 30.0
    wait_until: str = "domcontentloaded"  # "load" | "domcontentloaded" | "networkidle" | "commit"
    block_resources: tuple[str, ...] = DEFAULT_BLOCKED_RESOURCES
    max_pages: int = 8
    pool_acquire_timeout_s: float = 30.0
    # Locale and timezone are forwarded to ``Browser.new_context``.
    locale: str = "en-US"
    timezone_id: str = "UTC"
    # Phase 31: context recycling thresholds. A context is closed and
    # replaced once it has served ``recycle_after_requests`` requests
    # or ``recycle_after_bytes`` bytes (whichever comes first). 0
    # disables recycling for that axis.
    recycle_after_requests: int = 100
    recycle_after_bytes: int = 50 * 1024 * 1024
    # Phase 31: queue priority (static-first, SPA-second). When
    # ``False`` the pool uses a single FIFO queue.
    queue_priority: bool = True
    # Phase 31: starvation prevention for the SPA queue. After this
    # many seconds without service, the scheduler gives the SPA queue
    # priority over the static queue.
    spa_starvation_threshold_s: float = 30.0

    @classmethod
    def from_settings(cls, settings: Settings) -> RenderConfig:
        max_pages = settings.render_max_pages
        if max_pages is None:
            max_pages = auto_size_max_pages(
                memory_per_page_mb=settings.render_memory_per_page_mb,
            )
        return cls(
            user_agent=settings.http_user_agent,
            max_pages=max_pages,
            recycle_after_requests=settings.render_recycle_after_requests,
            recycle_after_bytes=settings.render_recycle_after_bytes,
            queue_priority=settings.render_queue_priority,
            spa_starvation_threshold_s=settings.render_spa_starvation_threshold_s,
        )

    def as_dict(self) -> dict[str, object]:
        """Return a JSON-serialisable snapshot (tuples become lists)."""
        return {
            "browser": self.browser,
            "headless": self.headless,
            "viewport_width": self.viewport_width,
            "viewport_height": self.viewport_height,
            "user_agent": self.user_agent,
            "timeout_s": self.timeout_s,
            "wait_until": self.wait_until,
            "block_resources": list(self.block_resources),
            "max_pages": self.max_pages,
            "pool_acquire_timeout_s": self.pool_acquire_timeout_s,
            "locale": self.locale,
            "timezone_id": self.timezone_id,
            "recycle_after_requests": self.recycle_after_requests,
            "recycle_after_bytes": self.recycle_after_bytes,
            "queue_priority": self.queue_priority,
            "spa_starvation_threshold_s": self.spa_starvation_threshold_s,
        }


def auto_size_max_pages(*, memory_per_page_mb: int = DEFAULT_MEMORY_PER_PAGE_MB) -> int:
    """Compute a sensible default for ``max_pages`` from host resources.

    The result is ``min(cpu_count, available_ram_mb // memory_per_page_mb)``
    with a floor of 1. Logs the resolved value at INFO so the operator
    can see why a particular size was picked.

    Importing :mod:`psutil` is deferred to keep the module lightweight;
    if it is missing or the call fails (e.g. restricted environment),
    we fall back to ``os.cpu_count() or 4``.
    """
    cpus = os.cpu_count() or 4
    try:
        import psutil

        ram_mb = int(psutil.virtual_memory().available // (1024 * 1024))
    except Exception:
        ram_mb = cpus * 1024  # rough fallback
    per_page = max(1, memory_per_page_mb)
    ram_cap = max(1, ram_mb // per_page)
    resolved = int(max(1, min(cpus, ram_cap)))
    logger.info(
        "render: auto-sized max_pages=%d (cpus=%d, ram_mb=%d, per_page=%d MiB)",
        resolved,
        cpus,
        ram_mb,
        per_page,
    )
    return resolved


__all__ = [
    "RenderConfig",
    "DEFAULT_BLOCKED_RESOURCES",
    "DEFAULT_MEMORY_PER_PAGE_MB",
    "auto_size_max_pages",
]
