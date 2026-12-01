"""Unit tests for file_links parsers and FileLinkDiscoverer (Fase 62)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest

from docscraper.core.models import SiteConfig
from docscraper.discover import get_discoverer
from docscraper.discover.file_links import (
    FileLinkDiscoverer,
    parse_direct_urls,
    parse_links_source,
    parse_md_links,
    parse_txt_links,
)


def test_parse_txt_links_basic_and_comments() -> None:
    sample = (
        "# This is a full comment line\n"
        "https://example.com/page1\n"
        "\n"
        "https://example.com/page2 # inline comment\n"
        "# Another comment\n"
        "https://example.com/page3#section\n"
    )
    res = parse_txt_links(sample)
    assert res.valid_count == 3
    assert res.error_count == 0
    assert res.duplicates_dropped == 0
    urls = [link.url for link in res.links]
    assert urls == [
        "https://example.com/page1",
        "https://example.com/page2",
        "https://example.com/page3",  # fragment stripped by canonicalization
    ]
    # Check line numbers
    assert res.links[0].line_number == 2
    assert res.links[1].line_number == 4
    assert res.links[2].line_number == 6


def test_parse_txt_links_inline_parameters() -> None:
    sample = (
        "https://react.dev/learn [tech=react] [priority=1.0]\n"
        "https://angular.dev/overview [tech=angular] [version=19]\n"
    )
    res = parse_txt_links(sample)
    assert res.valid_count == 2
    assert res.links[0].params == {"tech": "react", "priority": "1.0"}
    assert res.links[1].params == {"tech": "angular", "version": "19"}


def test_parse_txt_links_deduplication() -> None:
    sample = (
        "https://example.com/item\n"
        "https://example.com/item/\n"
        "https://example.com/item#hash\n"
        "https://example.com/other\n"
    )
    res = parse_txt_links(sample)
    # The first 3 normalize to https://example.com/item
    assert res.valid_count == 2
    assert res.duplicates_dropped == 2
    assert [link.url for link in res.links] == [
        "https://example.com/item",
        "https://example.com/other",
    ]


def test_parse_txt_links_errors_without_aborting() -> None:
    sample = (
        "https://valid.com/one\n"
        "ftp://invalid.com/file.zip\n"
        "mailto:contact@test.com\n"
        "not_a_url_at_all\n"
        "https://valid.com/two\n"
    )
    res = parse_txt_links(sample)
    assert res.valid_count == 2
    assert res.error_count == 3
    assert [link.url for link in res.links] == [
        "https://valid.com/one",
        "https://valid.com/two",
    ]
    # Verify error entries
    err_lines = [e.line_number for e in res.errors]
    assert err_lines == [2, 3, 4]
    assert "Unsupported scheme" in res.errors[0].error
    assert "Unsupported scheme" in res.errors[1].error
    assert "Invalid scheme" in res.errors[2].error or "Malformed" in res.errors[2].error


def test_parse_md_links_inline_and_autolinks() -> None:
    sample = (
        "# Documentation Index\n\n"
        "Here is the [Getting Started](https://example.com/start) guide.\n"
        'See also [API Reference](https://example.com/api "The Official API").\n\n'
        "Check the autolink: <https://example.com/autolink>\n\n"
        "Local navigation link to skip: [Section](#intro)\n"
        "Email link to skip: [Mail Us](mailto:info@example.com)\n"
    )
    res = parse_md_links(sample)
    assert res.valid_count == 3
    assert res.links[0].url == "https://example.com/start"
    assert res.links[0].label == "Getting Started"
    assert res.links[1].url == "https://example.com/api"
    assert res.links[1].label == "API Reference"
    assert res.links[2].url == "https://example.com/autolink"
    assert res.links[2].label is None


def test_parse_md_links_reference_and_raw_urls() -> None:
    sample = (
        "Check out [homepage][home] and [docs][doc_ref].\n\n"
        '[home]: https://example.com/home "Home Page"\n'
        "[doc_ref]: https://example.com/docs\n\n"
        "You can also visit https://example.com/raw-site directly in text.\n"
    )
    res = parse_md_links(sample)
    urls = [link.url for link in res.links]
    assert "https://example.com/home" in urls
    assert "https://example.com/docs" in urls
    assert "https://example.com/raw-site" in urls
    assert res.valid_count == 3


def test_parse_md_links_ignores_code_blocks() -> None:
    sample = (
        "Here is a real link: [Active](https://example.com/active).\n\n"
        "```python\n"
        "# Do not parse this code sample URL:\n"
        'url = "https://example.com/inside-fenced-code"\n'
        "```\n\n"
        "And inline code `https://example.com/inside-inline-code` should also be ignored.\n\n"
        "Another real link: [Active2](https://example.com/active2).\n"
    )
    res = parse_md_links(sample, ignore_code_blocks=True)
    urls = [link.url for link in res.links]
    assert urls == [
        "https://example.com/active",
        "https://example.com/active2",
    ]


def test_parse_direct_urls() -> None:
    urls = [
        "https://direct1.org/page",
        "https://direct2.org/page",
        "invalid-url",
        "https://direct1.org/page",  # duplicate
    ]
    res = parse_direct_urls(urls)
    assert res.valid_count == 2
    assert res.duplicates_dropped == 1
    assert res.error_count == 1
    assert [link.url for link in res.links] == [
        "https://direct1.org/page",
        "https://direct2.org/page",
    ]


def test_parse_links_source_unified(tmp_path: Path) -> None:
    # 1. Direct URL
    res_url = parse_links_source("https://fast.org/api")
    assert res_url.valid_count == 1
    assert res_url.links[0].url == "https://fast.org/api"

    # 2. .txt file
    txt_file = tmp_path / "links.txt"
    txt_file.write_text("https://example.com/from-txt\n# comment\n", encoding="utf-8")
    res_txt = parse_links_source(txt_file)
    assert res_txt.valid_count == 1
    assert res_txt.links[0].url == "https://example.com/from-txt"

    # 3. .md file
    md_file = tmp_path / "links.md"
    md_file.write_text("[Test Link](https://example.com/from-md)", encoding="utf-8")
    res_md = parse_links_source(md_file)
    assert res_md.valid_count == 1
    assert res_md.links[0].url == "https://example.com/from-md"
    assert res_md.links[0].label == "Test Link"

    # 4. Non-existent file
    res_missing = parse_links_source(tmp_path / "missing.txt")
    assert res_missing.valid_count == 0
    assert res_missing.error_count == 1
    assert "File not found" in res_missing.errors[0].error


@pytest.mark.asyncio
async def test_file_link_discoverer_integration(tmp_path: Path, stub_http: Any) -> None:
    txt_file = tmp_path / "seeds.txt"
    txt_file.write_text("https://doc.rs/tokio\nhttps://doc.rs/actix", encoding="utf-8")

    discoverer = FileLinkDiscoverer(
        sources=[txt_file],
        urls=["https://doc.rs/serde"],
    )

    site = SiteConfig(
        tech="rust_ecosystem",
        name="Rust Ecosystem",
        base_url="https://doc.rs",
        start_urls=["https://doc.rs/fallback"],
    )

    result = await discoverer.discover(site, stub_http)
    discovered_urls = sorted(result.urls.keys())
    assert discovered_urls == [
        "https://doc.rs/actix",
        "https://doc.rs/serde",
        "https://doc.rs/tokio",
    ]
    for du in result.urls.values():
        assert "file_links" in du.sources


def test_pipeline_get_discoverer_file_links() -> None:
    disc = get_discoverer("file_links", urls=["https://example.com"])
    assert isinstance(disc, FileLinkDiscoverer)
    assert disc.name == "file_links"
    assert disc.urls == ["https://example.com"]
