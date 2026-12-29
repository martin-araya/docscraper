"""Shared fixtures for the whole test suite.

Tests must never write to the repository's ``.data/`` or ``out/``
directories. This autouse fixture points every storage path at the
test's own ``tmp_path`` before any settings object is built.
``config_dir`` is intentionally left alone so tests that read
``configs/sites/*.yaml`` keep working.

Integration tests own their DB/output paths (tmp dirs or explicit
subprocess env), so only error samples are isolated for them.
"""

from __future__ import annotations

import signal
from collections.abc import Iterator
from pathlib import Path

import pytest

from docscraper.core import reset_settings_cache

# A shell starts background jobs with Ctrl+C ignored, and the commands
# launched by the tests would inherit that and never stop.
if signal.getsignal(signal.SIGINT) is signal.SIG_IGN:
    signal.signal(signal.SIGINT, signal.default_int_handler)


@pytest.fixture(autouse=True)
def _isolate_storage(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    request: pytest.FixtureRequest,
) -> Iterator[None]:
    if request.node.get_closest_marker("no_storage_isolation") is not None:
        yield
        return

    # Error samples are the most common test artifact, so isolate them
    # for every suite.
    monkeypatch.setenv("DOCSCRAPER_ERROR_SAMPLES_DIR", str(tmp_path / "errors"))
    if "/tests/integration/" not in str(request.node.path):
        monkeypatch.setenv("DOCSCRAPER_DB_PATH", str(tmp_path / "store.sqlite"))
        monkeypatch.setenv("DOCSCRAPER_OUTPUT_DIR", str(tmp_path / "out"))
        monkeypatch.setenv("DOCSCRAPER_DATA_DIR", str(tmp_path / "data"))

    reset_settings_cache()
    yield
    reset_settings_cache()
