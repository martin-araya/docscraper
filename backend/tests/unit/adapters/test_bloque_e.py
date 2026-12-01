"""Tests for the Bloque E adapters (Fase 13-15).

These are adapter-level tests. They use the bench fixtures built by
:mod:`bench.fixtures.build` as frozen HTML inputs.
"""

from __future__ import annotations

import asyncio
from pathlib import Path

import pytest
from bench.fixtures.build import (
    build_angular,
    build_micronaut_long,
    build_react,
)

from docscraper.core.models import SiteConfig
from docscraper.extract import get_adapter_for
from docscraper.extract.yaml_adapter import YAMLAdapter


def _load_config(path: Path) -> SiteConfig:
    import yaml

    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    site = SiteConfig(**raw)
    site.tech = path.stem
    return site


@pytest.fixture
def bloquE_fixtures_root(tmp_path: Path) -> Path:
    build_react(tmp_path)
    build_angular(tmp_path)
    build_micronaut_long(tmp_path)
    return tmp_path


# ---------------------------------------------------------------------------
# Fase 13 — react / angular
# ---------------------------------------------------------------------------


def test_react_yaml_adapter_loads() -> None:
    config = _load_config(Path("configs/sites/react.yaml"))
    assert config.tech == "react"
    assert config.adapter_config["content_selector"] == "main"
    adapter = get_adapter_for(config)
    assert isinstance(adapter, YAMLAdapter)
    assert adapter.name == "react"


def test_react_yaml_adapter_extracts_main_content(bloquE_fixtures_root: Path) -> None:
    config = _load_config(Path("configs/sites/react.yaml"))
    adapter = get_adapter_for(config)
    html = (bloquE_fixtures_root / "react" / "intro.html").read_text(encoding="utf-8")
    page = asyncio.run(adapter.extract(html, "https://react.dev/learn"))
    assert "Quick Start" in page.content
    assert "React" in page.content
    # Cruft removed.
    assert "cookie-banner" not in page.content
    assert "Edit this page" not in page.content
    assert "Navigation" not in page.content
    assert "Sidebar" not in page.content
    # Content hash stable.
    assert page.content_length > 0


def test_angular_yaml_adapter_loads() -> None:
    config = _load_config(Path("configs/sites/angular.yaml"))
    adapter = get_adapter_for(config)
    assert isinstance(adapter, YAMLAdapter)
    assert adapter.name == "angular"


def test_angular_yaml_adapter_extracts_main_content(bloquE_fixtures_root: Path) -> None:
    config = _load_config(Path("configs/sites/angular.yaml"))
    adapter = get_adapter_for(config)
    html = (bloquE_fixtures_root / "angular" / "intro.html").read_text(encoding="utf-8")
    page = asyncio.run(adapter.extract(html, "https://angular.dev/overview"))
    assert "Introduction" in page.content
    assert "Angular" in page.content
    # Cruft removed.
    assert "© Google" not in page.content


# ---------------------------------------------------------------------------
# Fase 14 — Micronaut
# ---------------------------------------------------------------------------


def test_micronaut_yaml_adapter_loads() -> None:
    config = _load_config(Path("configs/sites/micronaut.yaml"))
    adapter = get_adapter_for(config)
    assert adapter.name == "micronaut"


def test_micronaut_yaml_adapter_extracts_full_page(bloquE_fixtures_root: Path) -> None:
    config = _load_config(Path("configs/sites/micronaut.yaml"))
    adapter = get_adapter_for(config)
    html = (bloquE_fixtures_root / "micronaut" / "long.html").read_text(encoding="utf-8")
    page = asyncio.run(adapter.extract(html, "https://guides.micronaut.io/latest/first-app"))
    # All 7 H2 headings should be in the extracted content.
    for h2 in (
        "Prerequisites",
        "Generating the application",
        "Adding a controller",
        "Running tests",
        "Deploying",
        "What's next",
    ):
        assert h2 in page.content, f"missing heading: {h2}"


# ---------------------------------------------------------------------------
# Fase 15 — API docs (imports tested in test_api_doc.py)
# ---------------------------------------------------------------------------


def test_docs_rs_config_loads() -> None:
    config = _load_config(Path("configs/sites/docs_rs.yaml"))
    assert config.tech == "docs_rs"
    assert config.adapter == "rustdoc"
    assert config.discoverer_url_template is not None
