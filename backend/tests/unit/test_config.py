"""Tests for the Settings layer (Fase 2)."""

from __future__ import annotations

import textwrap
from pathlib import Path

import pytest

from docscraper.core.config import (
    LogFormat,
    Settings,
    get_settings,
    load_settings,
    reset_settings_cache,
)
from docscraper.core.errors import ConfigError


@pytest.mark.no_storage_isolation
def test_settings_defaults() -> None:
    s = Settings()
    assert s.log_level == "INFO"
    assert s.log_format is LogFormat.JSON
    assert s.data_dir == Path("./.data")
    assert s.db_path == Path("./.data/docscraper.sqlite")
    assert s.output_dir == Path("./out")
    assert s.api_host == "127.0.0.1"
    assert s.api_port == 8080
    assert s.cors_origins == [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]
    assert s.debug is False


def test_env_var_overrides_default(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DOCSCRAPER_LOG_LEVEL", "DEBUG")
    monkeypatch.setenv("DOCSCRAPER_DATA_DIR", "/tmp/docscraper-test")
    s = Settings()
    assert s.log_level == "DEBUG"
    assert s.data_dir == Path("/tmp/docscraper-test")


def test_cors_origins_parsed_from_json_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv(
        "DOCSCRAPER_CORS_ORIGINS",
        '["https://app.example.com","https://admin.example.com"]',
    )
    s = Settings()
    assert s.cors_origins == [
        "https://app.example.com",
        "https://admin.example.com",
    ]


def test_get_settings_caches() -> None:
    a = get_settings()
    b = get_settings()
    assert a is b


def test_reset_settings_cache(monkeypatch: pytest.MonkeyPatch) -> None:
    a = get_settings()
    monkeypatch.setenv("DOCSCRAPER_LOG_LEVEL", "WARNING")
    reset_settings_cache()
    b = get_settings()
    assert a is not b
    assert b.log_level == "WARNING"


def test_load_settings_applies_overrides() -> None:
    s = load_settings(log_level="ERROR", api_port=9090)
    assert s.log_level == "ERROR"
    assert s.api_port == 9090


@pytest.mark.no_storage_isolation
def test_yaml_config_loads(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    yaml_path = tmp_path / "docscraper.yaml"
    yaml_path.write_text(
        textwrap.dedent(
            """
            log_level: WARNING
            data_dir: /tmp/from-yaml
            cors_origins:
              - https://yaml.example.com
            """
        ).strip()
    )
    monkeypatch.setenv("DOCSCRAPER_CONFIG_PATH", str(yaml_path))
    reset_settings_cache()
    s = Settings()
    assert s.log_level == "WARNING"
    assert s.data_dir == Path("/tmp/from-yaml")
    assert s.cors_origins == ["https://yaml.example.com"]


def test_env_overrides_yaml(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    yaml_path = tmp_path / "docscraper.yaml"
    yaml_path.write_text("log_level: WARNING\n")
    monkeypatch.setenv("DOCSCRAPER_CONFIG_PATH", str(yaml_path))
    monkeypatch.setenv("DOCSCRAPER_LOG_LEVEL", "ERROR")
    reset_settings_cache()
    s = Settings()
    assert s.log_level == "ERROR"


def test_ensure_paths_creates_dirs(tmp_path: Path) -> None:
    s = load_settings(
        data_dir=tmp_path / "data",
        output_dir=tmp_path / "out",
        error_samples_dir=tmp_path / "out" / "_errors",
        config_dir=tmp_path / "cfg",
    )
    s.ensure_paths()
    assert s.data_dir.is_dir()
    assert s.output_dir.is_dir()
    assert s.error_samples_dir.is_dir()
    assert s.config_dir.is_dir()


def test_ensure_paths_raises_on_bad_path(tmp_path: Path) -> None:
    s = load_settings(data_dir=tmp_path / "file.txt")
    (tmp_path / "file.txt").write_text("blocker")
    with pytest.raises(ConfigError):
        s.ensure_paths()
