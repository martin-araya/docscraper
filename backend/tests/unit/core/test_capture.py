"""Tests for the ``capture`` / ``capture_async`` decorators (Phase 40)."""

from __future__ import annotations

import asyncio
import gzip
from pathlib import Path

import pytest

from docscraper.core.capture import (
    capture,
    capture_async,
    capture_exception,
)
from docscraper.core.config import Settings
from docscraper.core.errors import (
    DomainValidationError,
    NetworkError,
    NotFoundError,
)
from docscraper.store.connection import Store


@pytest.fixture
def settings(tmp_path: Path) -> Settings:
    return Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        error_samples_dir=tmp_path / "errors",
    )


def _fetchone(settings: Settings, sql: str, params: tuple = ()):
    s = Store.open(settings.db_path)
    try:
        return s.fetchone(sql, params)
    finally:
        s.close()


def _fetchall(settings: Settings, sql: str, params: tuple = ()):
    s = Store.open(settings.db_path)
    try:
        return s.fetchall(sql, params)
    finally:
        s.close()


# ---------------------------------------------------------------------------
# sync capture
# ---------------------------------------------------------------------------


def test_capture_sync_persists_row(settings: Settings) -> None:
    @capture("fetch", settings=settings, run_id="run-1", job_id="job-1", url="https://x.y/p")
    def boom() -> None:
        raise NetworkError("connection refused")

    with pytest.raises(NetworkError):
        boom()

    row = _fetchone(settings, "SELECT * FROM errors")
    assert row is not None
    assert row["category"] == "network"
    assert row["stage"] == "fetch"
    assert row["severity"] == "error"
    assert row["exception_type"] == "NetworkError"
    assert "connection refused" in row["message"]
    assert row["url"] == "https://x.y/p"
    assert row["url_pattern"] == "https://x.y/p"
    assert row["run_id"] == "run-1"
    assert row["job_id"] == "job-1"
    assert row["count"] == 1
    occs = _fetchall(settings, "SELECT * FROM error_occurrences")
    assert len(occs) == 1
    assert occs[0]["error_id"] == row["id"]


def test_capture_sync_dedupes_by_fingerprint(settings: Settings) -> None:
    @capture("fetch", run_id="run-1", url="https://x.y/p", settings=settings)
    def boom() -> None:
        raise NetworkError("connection refused")

    for _ in range(3):
        with pytest.raises(NetworkError):
            boom()

    rows = _fetchall(settings, "SELECT * FROM errors")
    assert len(rows) == 1
    assert rows[0]["count"] == 3
    occs = _fetchall(settings, "SELECT * FROM error_occurrences")
    assert len(occs) == 3


def test_capture_sync_4xx_warning_severity(settings: Settings) -> None:
    @capture("api", run_id=None, settings=settings)
    def not_found() -> None:
        raise NotFoundError("run no-such")

    with pytest.raises(NotFoundError):
        not_found()
    row = _fetchone(settings, "SELECT * FROM errors")
    assert row["severity"] == "warning"
    assert row["category"] == "not_found"


def test_capture_sync_custom_category(settings: Settings) -> None:
    @capture("api", category="custom", run_id=None, settings=settings)
    def boom() -> None:
        raise RuntimeError("nope")

    with pytest.raises(RuntimeError):
        boom()
    row = _fetchone(settings, "SELECT category FROM errors")
    assert row["category"] == "custom"


def test_capture_sync_re_raise_false_swallows(settings: Settings) -> None:
    @capture("fire_and_forget", re_raise=False, run_id=None, settings=settings)
    def boom() -> None:
        raise RuntimeError("nope")

    assert boom() is None
    assert _fetchone(settings, "SELECT * FROM errors") is not None


def test_capture_sync_does_not_capture_keyboard_interrupt(settings: Settings) -> None:
    @capture("fetch", run_id=None, settings=settings)
    def boom() -> None:
        raise KeyboardInterrupt("stop")

    with pytest.raises(KeyboardInterrupt):
        boom()
    assert _fetchone(settings, "SELECT * FROM errors") is None


def test_capture_sync_saves_sample(settings: Settings) -> None:
    capture_exception(
        RuntimeError("boom with sample"),
        stage="fetch",
        settings=settings,
        sample=b"<html>secret</html>",
    )
    row = _fetchone(settings, "SELECT sample_path FROM errors")
    assert row["sample_path"] is not None
    on_disk = Path(row["sample_path"])
    assert on_disk.exists()
    data = gzip.decompress(on_disk.read_bytes())
    assert b"secret" in data
    assert b"<html>secret</html>" == data


def test_capture_sync_truncates_huge_sample(settings: Settings) -> None:
    big = b"x" * (settings.error_sample_max_bytes * 4)
    capture_exception(
        RuntimeError("boom"),
        stage="fetch",
        settings=settings,
        sample=big,
    )
    row = _fetchone(settings, "SELECT sample_path FROM errors")
    path = Path(row["sample_path"])
    # Gzipped payload is at most max_bytes long; in practice
    # highly compressible so it's much smaller.
    assert path.stat().st_size <= settings.error_sample_max_bytes


def test_capture_sync_no_sample_when_none(settings: Settings) -> None:
    @capture("fetch", run_id=None, settings=settings)
    def boom() -> None:
        raise NetworkError("nope")

    with pytest.raises(NetworkError):
        boom()
    row = _fetchone(settings, "SELECT sample_path FROM errors")
    assert row["sample_path"] is None


def test_capture_sync_uses_settings_from_globals(settings: Settings, monkeypatch) -> None:
    from docscraper.core import config as config_mod

    monkeypatch.setattr(config_mod, "get_settings", lambda: settings)

    @capture("fetch", run_id="run-x", settings=settings)
    def boom() -> None:
        raise NetworkError("nope")

    with pytest.raises(NetworkError):
        boom()
    row = _fetchone(settings, "SELECT * FROM errors")
    assert row is not None
    assert row["run_id"] == "run-x"


def test_capture_sync_falls_back_to_internal_category(settings: Settings) -> None:
    @capture("fetch", run_id=None, settings=settings)
    def boom() -> None:
        raise ArithmeticError("division by zero")

    with pytest.raises(ArithmeticError):
        boom()
    row = _fetchone(settings, "SELECT category FROM errors")
    assert row["category"] == "arithmeticerror"


# ---------------------------------------------------------------------------
# async capture
# ---------------------------------------------------------------------------


def test_capture_async_persists_row(settings: Settings, monkeypatch) -> None:
    from docscraper.core import config as config_mod

    monkeypatch.setattr(config_mod, "get_settings", lambda: settings)

    @capture_async("fetch", settings=settings, run_id="run-async", url="https://x.y/p")
    async def boom() -> None:
        await asyncio.sleep(0)
        raise NetworkError("async boom")

    with pytest.raises(NetworkError):
        asyncio.run(boom())
    row = _fetchone(settings, "SELECT * FROM errors")
    assert row["run_id"] == "run-async"
    assert row["message"] == "async boom"


def test_capture_async_re_raise_false(settings: Settings, monkeypatch) -> None:
    from docscraper.core import config as config_mod

    monkeypatch.setattr(config_mod, "get_settings", lambda: settings)

    @capture_async("fire_and_forget", settings=settings, re_raise=False)
    async def boom() -> None:
        await asyncio.sleep(0)
        raise RuntimeError("nope")

    result = asyncio.run(boom())
    assert result is None
    assert _fetchone(settings, "SELECT * FROM errors") is not None


# ---------------------------------------------------------------------------
# capture_exception (programmatic)
# ---------------------------------------------------------------------------


def test_capture_exception_uses_provided_severity(settings: Settings) -> None:
    capture_exception(
        NetworkError("warn me"),
        stage="fetch",
        settings=settings,
        severity="warning",
        run_id="r",
    )
    row = _fetchone(settings, "SELECT severity FROM errors")
    assert row["severity"] == "warning"


def test_capture_exception_ignores_base_exc(settings: Settings) -> None:
    capture_exception(KeyboardInterrupt("stop"), stage="fetch", settings=settings)
    assert _fetchone(settings, "SELECT * FROM errors") is None


def test_capture_exception_quality_warning(settings: Settings) -> None:
    err = DomainValidationError("h1 missing", context={"page_id": "p1"})
    capture_exception(
        err,
        stage="validate",
        settings=settings,
        category="quality",
        severity="warning",
        run_id="run-q",
    )
    row = _fetchone(settings, "SELECT * FROM errors")
    assert row["category"] == "quality"
    assert row["severity"] == "warning"
    assert row["exception_type"] == "DomainValidationError"
    assert row["context_json"]
    assert "page_id" in row["context_json"]
