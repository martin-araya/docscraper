"""Guardrail: tests must not touch the repository's real storage paths."""

from __future__ import annotations

from pathlib import Path

from docscraper.core.config import get_settings


def test_settings_point_at_the_per_test_tmp_dir(tmp_path: Path) -> None:
    settings = get_settings()
    assert settings.db_path == tmp_path / "store.sqlite"
    assert settings.output_dir == tmp_path / "out"
    assert settings.error_samples_dir == tmp_path / "errors"
    assert settings.data_dir == tmp_path / "data"
