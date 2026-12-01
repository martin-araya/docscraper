"""Tests for the TrafilaturaAdapter (fallback extractor)."""

from __future__ import annotations

from docscraper.extract.trafilatura_adapter import TrafilaturaAdapter


def test_default_tech_and_needs_js() -> None:
    a = TrafilaturaAdapter()
    assert a.name == "trafilatura"
    assert a.needs_js is False


def test_custom_tech_reflected_in_name() -> None:
    a = TrafilaturaAdapter(tech="actix", needs_js=True)
    assert a.name == "actix"
    assert a.needs_js is True


async def test_extracts_main_content_from_html() -> None:
    body = (
        "<!DOCTYPE html><html><head><title>Doc</title></head><body>"
        "<nav>navigation cruft</nav>"
        "<main><h1>Headline</h1><p>This is the main text.</p></main>"
        "<footer>footer cruft</footer>"
        "</body></html>"
    )
    a = TrafilaturaAdapter(tech="actix")
    result = await a.extract(body, "https://actix.rs/x")
    assert result.title is not None
    assert "Headline" in result.content
    assert "main text" in result.content


async def test_breadcrumbs_from_aria_label() -> None:
    body = (
        "<!DOCTYPE html><html><body>"
        '<nav aria-label="Breadcrumb"><a href="/">Home</a>'
        '<a href="/docs">Docs</a></nav>'
        "<main>content</main>"
        "</body></html>"
    )
    a = TrafilaturaAdapter()
    result = await a.extract(body, "https://example.com/")
    assert result.breadcrumbs == ["Home", "Docs"]
