"""Shared pytest fixtures for the bench tests."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest
from bench.fixtures.build import build_all


@pytest.fixture
def tmp_fixtures_root(tmp_path: Path) -> Iterator[Path]:
    """Generate the 6 synthetic profiles into a temporary directory."""
    build_all(tmp_path)
    yield tmp_path


@pytest.fixture
def small_fixtures_root(tmp_path: Path) -> Iterator[Path]:
    """Generate only the smallest profile to keep unit tests fast."""
    from bench.fixtures.build import build_static_small

    build_static_small(tmp_path)
    yield tmp_path
