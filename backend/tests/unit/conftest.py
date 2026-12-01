"""Shared pytest fixtures for the unit suite."""

from __future__ import annotations

import pytest

from docscraper.core import clear_context, reset_settings_cache


@pytest.fixture(autouse=True)
def _isolate_core_state() -> None:
    """Reset settings cache and logging context between tests."""
    reset_settings_cache()
    clear_context()
    yield
    reset_settings_cache()
    clear_context()
