"""Shared fixtures for the render integration tests."""

from __future__ import annotations

import tempfile
from collections.abc import Iterator
from pathlib import Path

import pytest


def has_chromium() -> bool:
    """Return True if a Playwright Chromium browser is installed locally."""
    candidates = [
        Path.home() / ".cache" / "ms-playwright",
        Path.home() / "Library" / "Caches" / "ms-playwright",
    ]
    for pw_dir in candidates:
        if pw_dir.exists() and any(p.name.startswith("chromium") for p in pw_dir.iterdir()):
            return True
    return False


skip_no_browser = pytest.mark.skipif(
    not has_chromium(),
    reason="Playwright Chromium not installed; run `playwright install chromium`",
)


@pytest.fixture
def spa_fixture_root() -> Iterator[Path]:
    """Generate the SPA shell fixture in a tempdir and return its root."""
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from bench.fixtures.build import build_spa_shell

    with tempfile.TemporaryDirectory() as tmp:
        build_spa_shell(Path(tmp))
        yield Path(tmp)
