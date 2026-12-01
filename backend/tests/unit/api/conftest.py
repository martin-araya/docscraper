"""Shared fixtures for the docscraper API tests (Phase 20-22)."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.core.config import Settings
from docscraper.store.connection import Store
from docscraper.store.migrations import MigrationRunner


@pytest.fixture(autouse=True)
def _reset_openapi_at_start_flag() -> None:
    """Make sure the TestClient sees /openapi.json.

    ``docscraper serve`` sets ``DOCSCRAPER_OPENAPI_AT_START=1`` so
    that ``app.start()`` registers the spec routes itself. When the
    test suite invokes the CLI via :class:`click.testing.CliRunner`
    (e.g. :mod:`test_bind_safety`), that flag leaks into the parent
    pytest process via ``os.environ`` and breaks every subsequent
    TestClient test (which then builds an app without the spec
    routes). Resetting the flag in an autouse fixture keeps each
    test isolated.
    """
    original = os.environ.get("DOCSCRAPER_OPENAPI_AT_START")
    os.environ.pop("DOCSCRAPER_OPENAPI_AT_START", None)
    try:
        yield
    finally:
        if original is None:
            os.environ.pop("DOCSCRAPER_OPENAPI_AT_START", None)
        else:
            os.environ["DOCSCRAPER_OPENAPI_AT_START"] = original


@pytest.fixture(autouse=True)
def _ensure_open_logger_streams() -> None:
    """Ensure logging handlers don't retain closed streams from CLI test runners."""
    import logging

    for name in ("robyn.logger", "robyn", None):
        lg = logging.getLogger(name)
        for h in list(lg.handlers):
            if getattr(h, "_docscraper_owned", False) or getattr(
                getattr(h, "stream", None), "closed", False
            ):
                lg.removeHandler(h)


@pytest.fixture(autouse=True)
def _reset_api_rate_limits() -> None:
    """Ensure rate limiters do not leak request counts across tests."""
    from docscraper.api.middleware import reset_rate_limiters

    reset_rate_limiters()
    yield
    reset_rate_limiters()


@pytest.fixture
def api_settings(tmp_path: Path) -> Settings:
    """Build a Settings instance pointing at a throwaway DB and config dir."""
    configs = tmp_path / "configs" / "sites"
    configs.mkdir(parents=True)
    (configs / "actix.yaml").write_text(
        "tech: actix\nname: Actix\nbase_url: https://actix.rs/\n",
        encoding="utf-8",
    )
    (configs / "react.yaml").write_text(
        "tech: react\nname: React\nbase_url: https://react.dev/\n",
        encoding="utf-8",
    )
    return Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        config_dir=configs,
        error_samples_dir=tmp_path / "errors",
        api_token="test-secret",
    )


@pytest.fixture
def client(api_settings: Settings) -> TestClient:
    """Build a fresh Robyn app and wrap it in a TestClient."""
    # Apply migrations through the Store (which is the canonical way).
    _store = Store.open(api_settings.db_path)
    try:
        pass
    finally:
        _store.close()
    app = create_app(api_settings)
    return TestClient(app)


@pytest.fixture
def open_db(api_settings: Settings):
    """Yield an opened Store for tests that need to seed data directly."""
    store = Store.open(api_settings.db_path)
    try:
        yield store
    finally:
        store.close()
