"""Shared fixtures for integration tests."""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

from docscraper.core.config import reset_settings_cache

# Make the project root importable so ``bench.*`` works in integration tests.
_PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))


@pytest.fixture(autouse=True)
def _restore_environment() -> None:
    """Prevent CliRunner-based tests from leaking DOCSCRAPER_* to subprocesses."""
    snapshot = dict(os.environ)
    reset_settings_cache()
    yield
    os.environ.clear()
    os.environ.update(snapshot)
    reset_settings_cache()
