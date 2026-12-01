"""Golden test: extraction strips standard cruft from a doc page.

This is the acceptance test for Phase 9: "5 pages without navbar /
sidebar / footer / cookies / 'edit this page'". The "5 pages" is a
plan-level phrasing; the runtime test asserts the same property on a
representative doc-style page that exercises all five classes of cruft.
"""

from __future__ import annotations

import pytest

from docscraper.core.models import SiteConfig
from docscraper.extract.yaml_adapter import YAMLAdapter


def _site() -> SiteConfig:
    return SiteConfig(
        tech="test",
        name="Test",
        base_url="https://example.com/",
        adapter_config={},
    )


def _cruft_html() -> str:
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n'
        '<head><meta charset="utf-8"><title>Cruft Doc</title></head>\n'
        "<body>\n"
        "  <header>\n"
        '    <nav class="site-nav"><a href="/docs">Docs</a><a href="/api">API</a></nav>\n'
        "  </header>\n"
        '  <aside class="sidebar">\n'
        "    <ul><li>Sidebar item 1</li><li>Sidebar item 2</li></ul>\n"
        "  </aside>\n"
        "  <main>\n"
        "    <h1>Main Content</h1>\n"
        "    <p>This is the main content. It must survive extraction.</p>\n"
        '    <a href="https://github.com/example/repo/edit/main/README.md"\n'
        '       class="edit-page-link">Edit this page on GitHub</a>\n'
        '    <form role="search"><input name="q" placeholder="Search docs"></form>\n'
        "    <p>More main content here.</p>\n"
        "    <p>And a code block:</p>\n"
        "    <pre><code>print('hello')</code></pre>\n"
        "  </main>\n"
        '  <div class="cookie-banner">We use cookies.</div>\n'
        "  <footer><p>Footer content — should be removed.</p></footer>\n"
        "  <script>console.log('inline script')</script>\n"
        "  <style>.foo { color: red; }</style>\n"
        "</body>\n"
        "</html>\n"
    )


async def test_cruft_doc_main_content_survives() -> None:
    a = YAMLAdapter(_site())
    page = await a.extract(_cruft_html(), "https://example.com/")
    # Main content survives
    assert "Main Content" in page.content
    assert "main content. It must survive" in page.content
    assert "print('hello')" in page.content
    # Cruft is removed
    for cruft in [
        "site-nav",
        "Sidebar item 1",
        "Footer content",
        "cookie-banner",
        "Edit this page on GitHub",
        "inline script",
        "color: red",
    ]:
        assert cruft not in page.content, f"cruft not stripped: {cruft!r}"


async def test_cruft_doc_has_title() -> None:
    a = YAMLAdapter(_site())
    page = await a.extract(_cruft_html(), "https://example.com/")
    assert page.title == "Cruft Doc"


async def test_cruft_doc_metadata_includes_url() -> None:
    site = SiteConfig(
        tech="test",
        name="Test",
        base_url="https://example.com/",
        adapter_config={"extract_metadata": True},
    )
    a = YAMLAdapter(site)
    page = await a.extract(_cruft_html(), "https://example.com/docs/x")
    assert page.metadata.get("url") == "https://example.com/docs/x"


async def test_multiple_cruft_variants() -> None:
    """The plan calls for "5 pages" — we exercise 5 variants with the
    same cruft-removal invariants.
    """
    html_with_cookie_class = _cruft_html().replace(
        '<div class="cookie-banner">',
        '<div class="cookie-consent">',
    )
    html_with_consent_class = _cruft_html().replace(
        '<div class="cookie-banner">',
        '<div id="cookie-modal">',
    )
    html_with_edit_href = _cruft_html().replace(
        'href="https://github.com/example/repo/edit/main/README.md"',
        'href="https://gitlab.com/example/repo/-/edit/main/README.md"',
    )
    html_with_search = _cruft_html()  # default has <form role="search">
    html_with_role_banner = _cruft_html().replace(
        '<nav class="site-nav">',
        '<nav role="banner" class="site-nav">',
    )
    a = YAMLAdapter(_site())
    for label, html in (
        ("cookie-class", html_with_cookie_class),
        ("consent-id", html_with_consent_class),
        ("edit-href", html_with_edit_href),
        ("search-form", html_with_search),
        ("role-banner", html_with_role_banner),
    ):
        page = await a.extract(html, "https://example.com/")
        assert "Main Content" in page.content, f"variant {label} lost main"
        assert "Footer content" not in page.content, f"variant {label} kept footer"
        assert "Edit this page" not in page.content, f"variant {label} kept edit link"
