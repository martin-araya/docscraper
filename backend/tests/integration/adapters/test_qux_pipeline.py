"""Integration tests for the qux pipeline (Phase 16 scaffold)."""

from __future__ import annotations

import asyncio
from pathlib import Path

import pytest

from docscraper.convert import convert as md_convert
from docscraper.core.models import SiteConfig
from docscraper.extract import get_adapter_for


@pytest.fixture
def qux_config() -> SiteConfig:
    import yaml

    raw = yaml.safe_load(Path("configs/sites/qux.yaml").read_text(encoding="utf-8"))
    return SiteConfig(**raw)


def test_qux_extract_convert_roundtrip(qux_config: SiteConfig) -> None:
    adapter = get_adapter_for(qux_config)
    fixture = Path("tests/fixtures/qux/intro.html")
    if not fixture.exists():
        pytest.skip("fixture not generated yet")
    html = fixture.read_text(encoding="utf-8")
    page = asyncio.run(adapter.extract(html, "https://qux.example.com//intro"))
    md = md_convert(page.content).markdown
    assert "# Introduction" in md
    assert "Welcome to" in md
