"""Pytest config for ``tests/unit/convert``.

The convert golden tests in :mod:`tests.unit.convert.test_golden` are
the contract (Phase 10); they must always run against the **Python
backend**, not the optional Rust one. The Rust backend has its own
differential test in
``tests/integration/convert/test_differential.py``.

This conftest forces the Python backend for every test in this
directory by setting ``DOCSCRAPER_CONVERT_BACKEND=python`` and
resetting the backend cache before each test.
"""

from __future__ import annotations

import pytest

from docscraper.convert import reset_backend_cache


@pytest.fixture(autouse=True)
def _force_python_backend(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DOCSCRAPER_CONVERT_BACKEND", "python")
    reset_backend_cache()
    yield
    reset_backend_cache()
