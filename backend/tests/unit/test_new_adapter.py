"""Tests for the new-adapter CLI (Phase 16)."""

from __future__ import annotations

from pathlib import Path

import pytest

from docscraper.new_adapter import new_adapter


def test_new_adapter_creates_all_files(tmp_path: Path) -> None:
    output_dir = tmp_path / "configs" / "sites"
    fixtures_dir = tmp_path / "fixtures"
    tests_dir = tmp_path / "tests"
    result = new_adapter(
        "foo",
        name="Foo",
        base_url="https://foo.example.com/",
        output_dir=output_dir,
        fixtures_dir=fixtures_dir,
        tests_dir=tests_dir,
    )
    assert result.config_path.exists()
    assert result.fixture_path.exists()
    assert result.unit_test_path.exists()
    assert result.integration_test_path.exists()
    # The fixture and tests are populated.
    assert "<h1>Introduction</h1>" in result.fixture_path.read_text(encoding="utf-8")
    assert "test_foo_yaml_adapter_loads" in result.unit_test_path.read_text(encoding="utf-8")
    assert "test_foo_extract_convert_roundtrip" in result.integration_test_path.read_text(
        encoding="utf-8"
    )
    # The config has the right tech and base_url.
    cfg = result.config_path.read_text(encoding="utf-8")
    assert "tech: foo" in cfg
    assert "https://foo.example.com/" in cfg


def test_new_adapter_lowercases_tech(tmp_path: Path) -> None:
    output_dir = tmp_path / "na_configs"
    result = new_adapter("FOO", output_dir=output_dir)
    assert result.config_path.name == "foo.yaml"


def test_new_adapter_idempotent(tmp_path: Path) -> None:
    output_dir = tmp_path / "c"
    fixtures_dir = tmp_path / "f"
    tests_dir = tmp_path / "t"
    first = new_adapter(
        "bar",
        output_dir=output_dir,
        fixtures_dir=fixtures_dir,
        tests_dir=tests_dir,
    )
    # Second run: nothing is overwritten; all 4 are reported as
    # skipped.
    second = new_adapter(
        "bar",
        output_dir=output_dir,
        fixtures_dir=fixtures_dir,
        tests_dir=tests_dir,
    )
    assert len(second.skipped_existing) == 4
    # The first run wrote 4 files.
    assert first.config_path.read_text(encoding="utf-8") == second.config_path.read_text(
        encoding="utf-8"
    )


def test_new_adapter_force_overwrites(tmp_path: Path) -> None:
    output_dir = tmp_path / "c"
    fixtures_dir = tmp_path / "f"
    tests_dir = tmp_path / "t"
    new_adapter("baz", output_dir=output_dir, fixtures_dir=fixtures_dir, tests_dir=tests_dir)
    second = new_adapter(
        "baz",
        name="Baz (renamed)",
        base_url="https://baz.example.org/",
        output_dir=output_dir,
        fixtures_dir=fixtures_dir,
        tests_dir=tests_dir,
        force=True,
    )
    assert second.skipped_existing == []
    # The config has the new name.
    assert "Baz (renamed)" in second.config_path.read_text(encoding="utf-8")


def test_new_adapter_empty_tech_raises(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="tech"):
        new_adapter("", output_dir=tmp_path)


def test_new_adapter_default_base_url(tmp_path: Path) -> None:
    output_dir = tmp_path / "c"
    result = new_adapter("qux", output_dir=output_dir)
    cfg = result.config_path.read_text(encoding="utf-8")
    assert "https://qux.example.com/" in cfg


def test_new_adapter_generated_test_runs(tmp_path: Path) -> None:
    """End-to-end: scaffold + run the generated test with pytest.

    The scaffold and the cleanup both stay inside ``tmp_path`` so
    the test does not leak files into the real test tree.
    """
    import subprocess
    import sys

    output_dir = tmp_path / "configs" / "sites"
    fixtures_dir = tmp_path / "fixtures"
    tests_dir = tmp_path / "tests"
    tech = "bloque_e_scaffold_test"
    result = new_adapter(
        tech,
        name="Bloque E Scaffold",
        base_url="https://scaffold.example.com/",
        output_dir=output_dir,
        fixtures_dir=fixtures_dir,
        tests_dir=tests_dir,
    )
    # Run the generated unit test with pytest.
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", str(result.unit_test_path), "-q"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, f"pytest failed: {proc.stdout}\n{proc.stderr}"
