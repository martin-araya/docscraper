"""Unit tests for the qux adapter (Phase 16 scaffold)."""

from __future__ import annotations

import asyncio
from pathlib import Path

import pytest

from docscraper.core.models import SiteConfig
from docscraper.extract import get_adapter_for
from docscraper.extract.yaml_adapter import YAMLAdapter


@pytest.fixture
def qux_config() -> SiteConfig:
    import yaml

    raw = yaml.safe_load(Path("configs/sites/qux.yaml").read_text(encoding="utf-8"))
    return SiteConfig(**raw)


def test_qux_yaml_adapter_loads(qux_config: SiteConfig) -> None:
    adapter = get_adapter_for(qux_config)
    assert isinstance(adapter, YAMLAdapter)
    assert adapter.name == "qux"


def test_qux_yaml_adapter_extracts_main(qux_config: SiteConfig) -> None:
    adapter = get_adapter_for(qux_config)
    fixture = Path("tests/fixtures/qux/intro.html")
    if not fixture.exists():
        pytest.skip("fixture not generated yet")
    html = fixture.read_text(encoding="utf-8")
    page = asyncio.run(adapter.extract(html, "https://qux.example.com//intro"))
    assert "Introduction" in page.content
    assert "© Qux" not in page.content  # footer stripped
