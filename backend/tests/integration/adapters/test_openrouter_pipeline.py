"""Integration tests for the OpenRouter adapter and conversion pipeline."""

from __future__ import annotations

import asyncio
from pathlib import Path

import pytest
import yaml

from docscraper.convert import convert as md_convert
from docscraper.convert.mermaid_table import parse_and_convert_markdown_tables
from docscraper.core.models import SiteConfig
from docscraper.extract import get_adapter_for


@pytest.fixture
def openrouter_config() -> SiteConfig:
    raw = yaml.safe_load(Path("configs/sites/openrouter.yaml").read_text(encoding="utf-8"))
    return SiteConfig(**raw)


def test_openrouter_pipeline_roundtrip(openrouter_config: SiteConfig) -> None:
    adapter = get_adapter_for(openrouter_config)
    fixture = Path("tests/fixtures/openrouter/api_reference.html")
    assert fixture.exists(), "fixture must exist"

    html = fixture.read_text(encoding="utf-8")
    page = asyncio.run(adapter.extract(html, "https://openrouter.ai/docs/api-reference"))

    res = md_convert(page.content)
    md = res.markdown

    # Assert Markdown structure
    assert "# API Reference" in md
    assert "## Chat Completions" in md
    assert "## Request Parameters" in md
    assert "curl https://openrouter.ai/api/v1/chat/completions" in md
    assert "openai/gpt-4o" in md

    # Assert noise absence
    assert "OpenRouter Home" not in md
    assert "Edit on GitHub" not in md
    assert "© 2026 OpenRouter" not in md

    # Verify Mermaid table conversion
    mermaid_md = parse_and_convert_markdown_tables(md)
    assert "model" in mermaid_md
    assert "messages" in mermaid_md
    assert "temperature" in mermaid_md
