"""Site configs resolve from the working directory first, then the package."""

from __future__ import annotations

from pathlib import Path

import pytest

from docscraper.core import sites


def _write(root: Path, tech: str, base_url: str) -> Path:
    root.mkdir(parents=True, exist_ok=True)
    path = root / f"{tech}.yaml"
    path.write_text(f"tech: {tech}\nname: {tech}\nbase_url: {base_url}\n", encoding="utf-8")
    return path


@pytest.fixture
def dirs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> tuple[Path, Path]:
    cwd = tmp_path / "cwd"
    cwd.mkdir()
    bundled = tmp_path / "bundled"
    monkeypatch.chdir(cwd)
    monkeypatch.setattr(sites, "bundled_sites_dir", lambda: bundled)
    return cwd / "configs" / "sites", bundled


def test_local_config_wins_over_bundled(dirs: tuple[Path, Path]) -> None:
    local, bundled = dirs
    _write(bundled, "uv", "https://bundled.example/")
    _write(local, "uv", "https://local.example/")
    assert sites.site_config_path("uv") == Path("configs/sites/uv.yaml")
    assert [str(c.base_url) for c in sites.load_site_configs()] == ["https://local.example/"]


def test_falls_back_to_bundled(dirs: tuple[Path, Path]) -> None:
    _local, bundled = dirs
    expected = _write(bundled, "uv", "https://bundled.example/")
    assert sites.site_config_path("uv") == expected


def test_missing_config_reports_the_local_path(dirs: tuple[Path, Path]) -> None:
    assert sites.site_config_path("nope") == Path("configs/sites/nope.yaml")


def test_invalid_yaml_is_skipped(dirs: tuple[Path, Path]) -> None:
    local, _bundled = dirs
    _write(local, "good", "https://good.example/")
    (local / "bad.yaml").write_text("tech: [", encoding="utf-8")
    assert [c.tech for c in sites.load_site_configs()] == ["good"]
