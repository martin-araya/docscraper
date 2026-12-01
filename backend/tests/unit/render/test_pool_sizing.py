"""Tests for Phase 31 pool-sizing logic.

Covers the auto-sizing helper and the ``Settings → RenderConfig`` glue
that turns ``render_max_pages=None`` into a sensible default.
"""

from __future__ import annotations

from unittest.mock import patch

import pytest

from docscraper.core.config import Settings
from docscraper.render.config import RenderConfig, auto_size_max_pages


def test_explicit_max_pages_wins() -> None:
    s = Settings(render_max_pages=4)
    cfg = RenderConfig.from_settings(s)
    assert cfg.max_pages == 4


def test_auto_size_clamps_to_cpus(monkeypatch: pytest.MonkeyPatch) -> None:
    """When the available RAM would allow a huge pool, the CPU count caps it."""
    monkeypatch.setattr("os.cpu_count", lambda: 4)
    # 64 GiB available → enough for 250 pages at 256 MiB/each.
    fake_mem = type("vm", (), {"available": 64 * 1024 * 1024 * 1024})()
    with patch("psutil.virtual_memory", return_value=fake_mem):
        result = auto_size_max_pages(memory_per_page_mb=256)
    assert result == 4


def test_auto_size_clamps_to_memory(monkeypatch: pytest.MonkeyPatch) -> None:
    """When the CPU count is huge but the available RAM is small, RAM wins."""
    monkeypatch.setattr("os.cpu_count", lambda: 64)
    # 512 MiB available → enough for 2 pages at 256 MiB/each.
    fake_mem = type("vm", (), {"available": 512 * 1024 * 1024})()
    with patch("psutil.virtual_memory", return_value=fake_mem):
        result = auto_size_max_pages(memory_per_page_mb=256)
    assert result == 2


def test_auto_size_floor_is_one() -> None:
    """Even with absurd constraints, the pool is at least 1 page."""
    result = auto_size_max_pages(memory_per_page_mb=10_000)
    assert result >= 1


def test_auto_size_no_psutil_falls_back_gracefully(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """If ``psutil`` is missing, the helper does not raise."""
    import builtins

    monkeypatch.setattr("os.cpu_count", lambda: 2)

    real_import = builtins.__import__

    def fake_import(name, *args, **kwargs):
        if name == "psutil":
            raise ImportError("psutil not available")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", fake_import)
    result = auto_size_max_pages(memory_per_page_mb=256)
    # 2 CPUs x 1024 MiB fallback (cpus * 1024) -> 2 pages either way.
    assert result >= 1


def test_render_config_from_settings_propagates_recycle_fields() -> None:
    """The new recycle/queue-priority fields flow from Settings into RenderConfig."""
    s = Settings(
        render_max_pages=3,
        render_recycle_after_requests=42,
        render_recycle_after_bytes=7 * 1024 * 1024,
        render_queue_priority=False,
        render_spa_starvation_threshold_s=12.0,
    )
    cfg = RenderConfig.from_settings(s)
    assert cfg.max_pages == 3
    assert cfg.recycle_after_requests == 42
    assert cfg.recycle_after_bytes == 7 * 1024 * 1024
    assert cfg.queue_priority is False
    assert cfg.spa_starvation_threshold_s == 12.0


def test_render_config_from_settings_auto_sizes_when_max_pages_is_none(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr("os.cpu_count", lambda: 4)
    fake_mem = type("vm", (), {"available": 1024 * 1024 * 1024})()
    with patch("psutil.virtual_memory", return_value=fake_mem):
        s = Settings()
        s.render_max_pages = None
        cfg = RenderConfig.from_settings(s)
    # 4 CPUs vs 4 GiB / 256 MiB = 4 → min(4, 4) = 4
    assert cfg.max_pages == 4
