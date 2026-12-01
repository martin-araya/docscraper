"""Unit tests for the foo adapter (Phase 16 scaffold)."""

from __future__ import annotations

import asyncio
from pathlib import Path

import pytest

from docscraper.core.models import SiteConfig
from docscraper.extract import get_adapter_for
from docscraper.extract.yaml_adapter import YAMLAdapter


@pytest.fixture
def foo_config() -> SiteConfig:
    import yaml

    raw = yaml.safe_load(Path("configs/sites/foo.yaml").read_text(encoding="utf-8"))
    return SiteConfig(**raw)


def test_foo_yaml_adapter_loads(foo_config: SiteConfig) -> None:
    adapter = get_adapter_for(foo_config)
    assert isinstance(adapter, YAMLAdapter)
    assert adapter.name == "foo"


def test_foo_yaml_adapter_extracts_main(foo_config: SiteConfig) -> None:
    adapter = get_adapter_for(foo_config)
    fixture = Path("tests/fixtures/foo/intro.html")
    if not fixture.exists():
        pytest.skip("fixture not generated yet")
    html = fixture.read_text(encoding="utf-8")
    page = asyncio.run(adapter.extract(html, "https://foo.example.com//intro"))
    assert "Introduction" in page.content
    assert "© Foo" not in page.content  # footer stripped
