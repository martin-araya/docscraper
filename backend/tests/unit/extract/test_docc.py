"""Tests for the DocC (Swift/Apple) JSON adapter."""

from __future__ import annotations

from docscraper.extract.docc import (
    docc_base_prefix,
    docc_child_urls,
    docc_json_to_html,
    docc_json_url_for,
    docc_relative_path,
    docc_title,
)

ROOT_URL = "https://docs.swift.org/latest/documentation"
PAGE_URL = "https://docs.swift.org/latest/documentation/swift/array"


def _root_payload() -> dict:
    return {
        "kind": "article",
        "metadata": {"title": "Swift Documentation"},
        "abstract": [{"type": "text", "text": "The root page."}],
        "topicSections": [
            {
                "title": "Libraries",
                "identifiers": ["doc://com.apple.Swift/documentation/Swift"],
            }
        ],
        "references": {
            "doc://com.apple.Swift/documentation/Swift": {
                "kind": "symbol",
                "title": "Standard Library",
                "url": "/documentation/swift",
                "type": "topic",
            }
        },
    }


def _symbol_payload() -> dict:
    return {
        "kind": "symbol",
        "metadata": {"title": "append(_:)"},
        "abstract": [{"type": "text", "text": "Adds a new element at the end."}],
        "primaryContentSections": [
            {
                "kind": "declarations",
                "declarations": [
                    {
                        "languages": ["swift"],
                        "declarations": [
                            {
                                "kind": "codeListing",
                                "language": "swift",
                                "code": ["mutating func append(_ newElement: Element)"],
                            }
                        ],
                    }
                ],
            },
            {
                "kind": "parameters",
                "parameters": [
                    {
                        "name": "newElement",
                        "type": "Element",
                        "discussion": [{"type": "text", "text": "The element to append."}],
                    }
                ],
            },
            {
                "kind": "content",
                "content": [
                    {"type": "heading", "level": 2, "text": "Discussion"},
                    {
                        "type": "paragraph",
                        "inlineContent": [
                            {"type": "text", "text": "See "},
                            {"type": "codeVoice", "code": "Array"},
                            {"type": "text", "text": " for details."},
                        ],
                    },
                    {
                        "type": "codeListing",
                        "syntax": "swift",
                        "code": ["var numbers = [1, 2, 3]", "numbers.append(4)"],
                    },
                    {
                        "type": "unorderedList",
                        "items": [
                            {
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "inlineContent": [{"type": "text", "text": "First item"}],
                                    }
                                ]
                            }
                        ],
                    },
                    {
                        "type": "aside",
                        "style": "note",
                        "content": [
                            {
                                "type": "paragraph",
                                "inlineContent": [{"type": "text", "text": "Heads up."}],
                            }
                        ],
                    },
                ],
            },
        ],
        "references": {
            "doc://com.apple.Swift/documentation/Swift/Array": {
                "kind": "symbol",
                "title": "Array",
                "url": "/documentation/swift/array",
                "type": "topic",
            }
        },
        "topicSections": [
            {
                "title": "Adding Elements",
                "identifiers": ["doc://com.apple.Swift/documentation/Swift/Array/append(_:)"],
            }
        ],
    }


def test_docc_base_prefix() -> None:
    assert docc_base_prefix(PAGE_URL) == "https://docs.swift.org/latest"
    assert docc_base_prefix(ROOT_URL) == "https://docs.swift.org/latest"
    assert docc_base_prefix("https://example.com/guide") is None


def test_docc_json_url_for_root_and_pages() -> None:
    assert docc_json_url_for(ROOT_URL) == "https://docs.swift.org/latest/data/documentation.json"
    assert (
        docc_json_url_for(PAGE_URL)
        == "https://docs.swift.org/latest/data/documentation/swift/array.json"
    )


def test_docc_json_url_for_symbol_with_special_characters() -> None:
    url = "https://docs.swift.org/latest/documentation/swift/array/append(_:)"
    assert (
        docc_json_url_for(url)
        == "https://docs.swift.org/latest/data/documentation/swift/array/append(_:).json"
    )


def test_docc_relative_path() -> None:
    assert docc_relative_path(ROOT_URL) == ""
    assert docc_relative_path(PAGE_URL) == "swift/array"


def test_docc_title_falls_back_to_hierarchy() -> None:
    assert docc_title({"metadata": {"title": "Array"}}) == "Array"
    assert docc_title({"hierarchy": {"title": "Fallback"}}) == "Fallback"
    assert docc_title({}) == "Documentation"


def test_docc_child_urls_are_absolute() -> None:
    children = docc_child_urls(_root_payload(), ROOT_URL)
    assert children == ["https://docs.swift.org/latest/documentation/swift"]


def test_docc_child_urls_without_topic_sections() -> None:
    assert docc_child_urls({"references": {}}, ROOT_URL) == []


def test_docc_json_to_html_renders_symbol_sections() -> None:
    html = docc_json_to_html(_symbol_payload(), page_url=PAGE_URL)

    assert "<h1>append(_:)</h1>" in html
    assert "Adds a new element at the end." in html
    assert 'class="language-swift"' in html
    assert "mutating func append(_ newElement: Element)" in html
    assert "<h2>Parameters</h2>" in html
    assert "newElement" in html
    assert "<h2>Discussion</h2>" in html
    assert "<code>Array</code>" in html
    assert "<ul>" in html
    assert "First item" in html
    assert "docc-aside-note" in html


def test_docc_json_to_html_escapes_markup() -> None:
    payload = {
        "kind": "article",
        "metadata": {"title": "T & T"},
        "abstract": [{"type": "text", "text": "<script>alert(1)</script>"}],
    }
    html = docc_json_to_html(payload, page_url=ROOT_URL)
    assert "&lt;script&gt;" in html
    assert "<script>" not in html


def test_docc_json_to_html_renders_declaration_tokens() -> None:
    payload = {
        "kind": "symbol",
        "metadata": {"title": "append(_:)"},
        "primaryContentSections": [
            {
                "kind": "declarations",
                "declarations": [
                    {
                        "languages": ["swift"],
                        "tokens": [
                            {"kind": "keyword", "text": "mutating func"},
                            {"kind": "text", "text": " "},
                            {"kind": "internalParam", "text": "append"},
                            {"kind": "text", "text": "(_ newElement: Element)"},
                        ],
                    }
                ],
            }
        ],
        "references": {},
    }
    html = docc_json_to_html(payload, page_url=PAGE_URL)
    assert 'class="language-swift"' in html
    assert "mutating func append(_ newElement: Element)" in html


def test_docc_json_to_html_renders_parameter_content_blocks() -> None:
    payload = {
        "kind": "symbol",
        "metadata": {"title": "init(_:)"},
        "primaryContentSections": [
            {
                "kind": "parameters",
                "parameters": [
                    {
                        "name": "component",
                        "content": [
                            {
                                "type": "paragraph",
                                "inlineContent": [{"type": "text", "text": "The component."}],
                            }
                        ],
                    }
                ],
            }
        ],
        "references": {},
    }
    html = docc_json_to_html(payload, page_url=PAGE_URL)
    assert "<h2>Parameters</h2>" in html
    assert "component" in html
    assert "The component." in html


def test_docc_json_to_html_renders_relationship_identifiers() -> None:
    payload = {
        "kind": "symbol",
        "metadata": {"title": "Array"},
        "relationshipsSections": [
            {
                "kind": "conformsTo",
                "title": "Conforms To",
                "identifiers": ["doc://swift/documentation/Swift/Collection"],
                "type": "conformsTo",
            }
        ],
        "references": {
            "doc://swift/documentation/Swift/Collection": {
                "kind": "symbol",
                "title": "Collection",
                "url": "/documentation/swift/collection",
            }
        },
    }
    html = docc_json_to_html(payload, page_url=PAGE_URL)
    assert "Conforms To" in html
    assert 'href="https://docs.swift.org/latest/documentation/swift/collection"' in html


def test_docc_json_to_html_resolves_mentions() -> None:
    payload = {
        "kind": "symbol",
        "metadata": {"title": "Equatable"},
        "primaryContentSections": [
            {
                "kind": "mentions",
                "mentions": ["doc://swift/documentation/Swift/adopting-common-protocols"],
            }
        ],
        "references": {
            "doc://swift/documentation/Swift/adopting-common-protocols": {
                "kind": "article",
                "title": "Adopting Common Protocols",
                "url": "/documentation/swift/adopting-common-protocols",
            }
        },
    }
    html = docc_json_to_html(payload, page_url=PAGE_URL)
    assert "Adopting Common Protocols" in html
    assert (
        'href="https://docs.swift.org/latest/documentation/swift/adopting-common-protocols"' in html
    )


def test_docc_json_to_html_resolves_references() -> None:
    payload = {
        "kind": "article",
        "metadata": {"title": "Ref"},
        "primaryContentSections": [
            {
                "kind": "content",
                "content": [
                    {
                        "type": "paragraph",
                        "inlineContent": [
                            {
                                "type": "reference",
                                "identifier": "doc://com.apple.Swift/documentation/Swift/Array",
                                "text": "Array",
                            }
                        ],
                    }
                ],
            }
        ],
        "references": {
            "doc://com.apple.Swift/documentation/Swift/Array": {
                "kind": "symbol",
                "title": "Array",
                "url": "/documentation/swift/array",
            }
        },
    }
    html = docc_json_to_html(payload, page_url=ROOT_URL)
    assert 'href="https://docs.swift.org/latest/documentation/swift/array"' in html
    assert ">Array</a>" in html
