"""Tests for the YAMLAdapter (declarative extraction)."""

from __future__ import annotations

import pytest

from docscraper.core.models import SiteConfig
from docscraper.extract.yaml_adapter import YAMLAdapter


def _site(
    *,
    content_selector: str | None = None,
    remove_selectors: list[str] | None = None,
    pre_process=None,
    post_process=None,
    extract_metadata: bool = False,
) -> SiteConfig:
    cfg: dict[str, object] = {}
    if content_selector is not None:
        cfg["content_selector"] = content_selector
    if remove_selectors is not None:
        cfg["remove_selectors"] = remove_selectors
    if pre_process is not None:
        cfg["pre_process"] = pre_process
    if post_process is not None:
        cfg["post_process"] = post_process
    if extract_metadata:
        cfg["extract_metadata"] = True
    return SiteConfig(
        tech="t",
        name="T",
        base_url="https://example.com/",
        adapter_config=cfg,
    )


async def test_extracts_main_when_content_selector_is_main() -> None:
    body = (
        "<!DOCTYPE html><html><head><title>Doc</title></head><body>"
        "<nav>navigation cruft</nav>"
        "<main><h1>Headline</h1><p>Body text.</p></main>"
        "<footer>footer cruft</footer>"
        "</body></html>"
    )
    a = YAMLAdapter(_site(content_selector="main"))
    result = await a.extract(body, "https://example.com/")
    assert result.title == "Doc"
    assert "Headline" in result.content
    assert "Body text." in result.content
    assert "navigation cruft" not in result.content
    assert "footer cruft" not in result.content


async def test_removes_default_cruft() -> None:
    body = (
        "<!DOCTYPE html><html><head><title>X</title></head><body>"
        "<nav>nav cruft</nav>"
        "<main><p>main content</p></main>"
        "<footer>footer cruft</footer>"
        '<div class="cookie-banner">cookies</div>'
        "</body></html>"
    )
    a = YAMLAdapter(_site())
    result = await a.extract(body, "https://example.com/")
    assert "nav cruft" not in result.content
    assert "footer cruft" not in result.content
    assert "cookies" not in result.content
    assert "main content" in result.content


async def test_custom_remove_selectors_work() -> None:
    body = (
        "<!DOCTYPE html><html><body>"
        "<main>good</main>"
        "<div class='my-banner'>banner</div>"
        "</body></html>"
    )
    a = YAMLAdapter(_site(content_selector="main", remove_selectors=[".my-banner"]))
    result = await a.extract(body, "https://example.com/")
    assert "banner" not in result.content
    assert "good" in result.content


async def test_content_selector_falls_back_to_body() -> None:
    body = "<!DOCTYPE html><html><body><p>body fallback</p></body></html>"
    a = YAMLAdapter(_site(content_selector=".does-not-exist"))
    result = await a.extract(body, "https://example.com/")
    assert "body fallback" in result.content


async def test_default_content_selector_tries_main_then_article() -> None:
    body = "<!DOCTYPE html><html><body><article><p>article content</p></article></body></html>"
    a = YAMLAdapter(_site())
    result = await a.extract(body, "https://example.com/")
    assert "article content" in result.content


async def test_pre_process_can_wrap_html() -> None:
    body = "<main><p>old</p></main>"
    a = YAMLAdapter(
        _site(
            content_selector="main",
            pre_process=lambda h: h.replace("old", "new"),
        )
    )
    result = await a.extract(body, "https://example.com/")
    assert "new" in result.content
    assert "old" not in result.content


async def test_post_process_can_clean_content() -> None:
    body = "<!DOCTYPE html><html><body><main>before-extra-after</main></body></html>"
    a = YAMLAdapter(
        _site(
            content_selector="main",
            post_process=lambda t: t.replace("-extra-", ""),
        )
    )
    result = await a.extract(body, "https://example.com/")
    assert "beforeafter" in result.content.replace(" ", "").replace("\n", "")


async def test_breadcrumbs_extracted_from_aria_nav() -> None:
    body = (
        "<!DOCTYPE html><html><body>"
        '<nav aria-label="Breadcrumb"><a href="/">Home</a>'
        '<a href="/docs">Docs</a><a href="/intro">Intro</a></nav>'
        "<main>content</main>"
        "</body></html>"
    )
    a = YAMLAdapter(_site(content_selector="main"))
    result = await a.extract(body, "https://example.com/")
    assert result.breadcrumbs == ["Home", "Docs", "Intro"]


async def test_breadcrumbs_falls_back_to_microdata() -> None:
    body = (
        "<!DOCTYPE html><html><body>"
        '<ol itemscope itemtype="https://schema.org/BreadcrumbList">'
        '<li itemprop="itemListElement"><a href="/">A</a></li>'
        '<li itemprop="itemListElement"><a href="/b">B</a></li>'
        "</ol>"
        "<main>content</main>"
        "</body></html>"
    )
    a = YAMLAdapter(_site(content_selector="main"))
    result = await a.extract(body, "https://example.com/")
    assert result.breadcrumbs == ["A", "B"]


async def test_no_breadcrumbs_returns_empty_list() -> None:
    body = "<!DOCTYPE html><html><body><main>content</main></body></html>"
    a = YAMLAdapter(_site(content_selector="main"))
    result = await a.extract(body, "https://example.com/")
    assert result.breadcrumbs == []


async def test_extract_metadata_flag_attaches_url() -> None:
    body = "<main>content</main>"
    a = YAMLAdapter(_site(content_selector="main", extract_metadata=True))
    result = await a.extract(body, "https://example.com/x")
    assert result.metadata.get("url") == "https://example.com/x"
    a2 = YAMLAdapter(_site(content_selector="main", extract_metadata=False))
    result2 = await a2.extract(body, "https://example.com/x")
    assert "url" not in result2.metadata


def test_name_and_needs_js_reflect_site() -> None:
    site = SiteConfig(tech="actix", name="Actix", base_url="https://actix.rs/", needs_js=True)
    a = YAMLAdapter(site)
    assert a.name == "actix"
    assert a.needs_js is True
