"""Unit tests for GenericAdapter and heuristic extraction (Fase 63)."""

from __future__ import annotations

import pytest

from docscraper.extract.generic import GenericAdapter


@pytest.mark.asyncio
async def test_generic_extracts_from_main_tag() -> None:
    html = """
    <!DOCTYPE html>
    <html>
    <head><title>Test Page</title></head>
    <body>
        <nav><a href="/">Home</a><a href="/docs">Docs</a></nav>
        <main>
            <h1>Main Title</h1>
            <p>This is the important documentation content inside the main tag.</p>
        </main>
        <footer><p>Copyright 2026</p></footer>
    </body>
    </html>
    """
    adapter = GenericAdapter()
    result = await adapter.extract(html, "https://unknown-tech.org/docs/intro")
    assert bool(result.content)
    assert "Main Title" in result.content
    assert "This is the important documentation content" in result.content
    # Cruft should be removed
    assert "<nav>" not in result.content
    assert "<footer>" not in result.content
    assert result.metadata["adapter"] == "generic"


@pytest.mark.asyncio
async def test_generic_extracts_from_article_tag() -> None:
    html = """
    <html>
    <body>
        <aside>Sidebar content here</aside>
        <article>
            <h2>Article Title</h2>
            <p>Article body content explaining a feature in detail.</p>
        </article>
    </body>
    </html>
    """
    adapter = GenericAdapter()
    result = await adapter.extract(html, "https://blog.example.com/posts/1")
    assert bool(result.content)
    assert "Article Title" in result.content
    assert "Article body content" in result.content
    assert "<aside>" not in result.content


@pytest.mark.asyncio
async def test_generic_extracts_from_role_main() -> None:
    html = """
    <html>
    <body>
        <div role="navigation">Nav menu</div>
        <div role="main">
            <h3>Role Main Header</h3>
            <p>Content wrapped inside a role=main container element.</p>
        </div>
    </body>
    </html>
    """
    adapter = GenericAdapter()
    result = await adapter.extract(html, "https://docs.site.dev/guide")
    assert bool(result.content)
    assert "Role Main Header" in result.content
    assert "Content wrapped inside a role=main" in result.content
    assert "Nav menu" not in result.content


@pytest.mark.asyncio
async def test_generic_falls_back_to_text_density() -> None:
    html = (
        """
    <html>
    <body>
        <div class="sidebar">Small text</div>
        <div class="content-box">
            <p>"""
        + ("Rich text documentation explaining architecture in depth. " * 10)
        + """</p>
        </div>
    </body>
    </html>
    """
    )
    adapter = GenericAdapter()
    result = await adapter.extract(html, "https://custom.xyz/page")
    assert bool(result.content)
    assert "Rich text documentation explaining architecture" in result.content


@pytest.mark.asyncio
async def test_generic_domain_matching_with_site_config() -> None:
    html = """
    <html>
    <body>
        <nav>Nav</nav>
        <div id="content">
            <h1>React Doc Page</h1>
            <p>Documentation text for React components.</p>
        </div>
    </body>
    </html>
    """
    adapter = GenericAdapter()
    # react.dev is present in configs/sites/react.yaml
    result = await adapter.extract(html, "https://react.dev/reference/react/useState")
    assert bool(result.content)
    assert "React Doc Page" in result.content
    # Metadata reflects tech or matched adapter
    assert "tech" in result.metadata or result.metadata["adapter"] in ("react", "generic")


@pytest.mark.asyncio
async def test_trafilatura_fallback_on_unstructured_html() -> None:
    html = (
        """
    <html>
    <body>
        <p>"""
        + ("Trafilatura extraction fallback paragraph with significant words. " * 15)
        + """</p>
    </body>
    </html>
    """
    )
    adapter = GenericAdapter()
    result = await adapter.extract(html, "https://no-structure.org/raw")
    assert bool(result.content)
    assert "Trafilatura extraction fallback paragraph" in result.content


@pytest.mark.asyncio
async def test_generic_safeguards_main_with_banner_class() -> None:
    html = """
    <html>
    <body>
        <nav>Nav content</nav>
        <main class="[[data-banner-state=visible]_&]:pt-[calc(10rem+var(--banner-height,2.5rem))]">
            <h1>Notion Reference Guide</h1>
            <p>Important API documentation content that must not be decomposed.</p>
        </main>
        <footer>Footer content</footer>
    </body>
    </html>
    """
    adapter = GenericAdapter()
    result = await adapter.extract(html, "https://developers.notion.com/reference/intro")
    assert bool(result.content)
    assert "Notion Reference Guide" in result.content
    assert "Important API documentation content" in result.content
    assert result.metadata["adapter"] == "notion"


@pytest.mark.asyncio
async def test_generic_domain_matching_notion() -> None:
    adapter = GenericAdapter()
    cfg = adapter.find_matching_site_config("https://developers.notion.com/reference")
    assert cfg is not None
    assert cfg.tech == "notion"


@pytest.mark.asyncio
async def test_generic_domain_matching_micronaut() -> None:
    adapter = GenericAdapter()
    cfg = adapter.find_matching_site_config("https://docs.micronaut.io/5.2.x")
    assert cfg is not None
    assert cfg.tech == "micronaut"
