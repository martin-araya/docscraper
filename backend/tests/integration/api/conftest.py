"""Shared fixtures for the docscraper API integration tests (Fase 26)."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

# Make ``tests.integration.api._server`` importable as a regular
# module path (pytest's rootdir discovery sometimes hides it).
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from tests.integration.api._server import RealServer, real_server


@pytest.fixture
def real(tmp_path: Path):
    """Yield a :class:`RealServer` with a fresh DB, configs and output dir."""
    with real_server(tmp_path=tmp_path) as server:
        yield server


__all__ = ["RealServer", "real"]
