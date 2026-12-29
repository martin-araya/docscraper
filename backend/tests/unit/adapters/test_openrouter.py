"""Unit tests for the OpenRouter site adapter."""

from __future__ import annotations

import asyncio
from pathlib import Path

import pytest
import yaml

from docscraper.core.models import SiteConfig
from docscraper.extract import get_adapter_for
from docscraper.extract.yaml_adapter import YAMLAdapter


@pytest.fixture
def openrouter_config() -> SiteConfig:
    raw = yaml.safe_load(Path("configs/sites/openrouter.yaml").read_text(encoding="utf-8"))
    return SiteConfig(**raw)


def test_openrouter_yaml_adapter_loads(openrouter_config: SiteConfig) -> None:
    assert openrouter_config.tech == "openrouter"
    assert openrouter_config.name == "OpenRouter"
    assert str(openrouter_config.base_url) == "https://openrouter.ai/docs"
    assert openrouter_config.adapter_config.get("crawl_layout") == "nested"
    adapter = get_adapter_for(openrouter_config)
    assert isinstance(adapter, YAMLAdapter)
    assert adapter.name == "openrouter"
    assert adapter.needs_js


def test_openrouter_yaml_adapter_extracts_content(openrouter_config: SiteConfig) -> None:
    adapter = get_adapter_for(openrouter_config)
    fixture_path = Path("tests/fixtures/openrouter/api_reference.html")
    assert fixture_path.exists(), "openrouter test fixture must exist"

    html = fixture_path.read_text(encoding="utf-8")
    page = asyncio.run(adapter.extract(html, "https://openrouter.ai/docs/api-reference"))

    assert page.title == "API Reference — OpenRouter"
    assert "API Reference" in page.content
    assert "Chat Completions" in page.content
    assert "Request Parameters" in page.content
    assert "model" in page.content

    # Noise removal assertions
    assert "© 2026 OpenRouter" not in page.content
    assert "OpenRouter Home" not in page.content
    assert "Edit on GitHub" not in page.content
    assert "Copy Code" not in page.content
    assert "On this page" not in page.content
