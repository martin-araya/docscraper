"""Tests for the DocC crawler (recursive JSON traversal)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from docscraper.crawl.docc import execute_docc_crawl

SEED = "https://docs.swift.org/latest/documentation"

_PAYLOADS: dict[str, dict[str, Any]] = {
    "https://docs.swift.org/latest/data/documentation.json": {
        "kind": "article",
        "metadata": {"title": "Swift Documentation"},
        "abstract": [{"type": "text", "text": "Root."}],
        "topicSections": [
            {
                "title": "Libraries",
                "identifiers": ["doc://swift/documentation/Swift"],
            }
        ],
        "references": {
            "doc://swift/documentation/Swift": {
                "kind": "symbol",
                "title": "Standard Library",
                "url": "/documentation/swift",
            }
        },
    },
    "https://docs.swift.org/latest/data/documentation/swift.json": {
        "kind": "symbol",
        "metadata": {"title": "Standard Library"},
        "abstract": [{"type": "text", "text": "Overview of the standard library."}],
        "primaryContentSections": [
            {
                "kind": "content",
                "content": [
                    {
                        "type": "codeListing",
                        "syntax": "swift",
                        "code": ['var interestingNumbers = ["primes": [2, 3, 5]]'],
                    }
                ],
            }
        ],
        "topicSections": [
            {
                "title": "Values and collections",
                "identifiers": ["doc://swift/documentation/Swift/Array"],
            }
        ],
        "references": {
            "doc://swift/documentation/Swift/Array": {
                "kind": "symbol",
                "title": "Array",
                "url": "/documentation/swift/array",
            }
        },
    },
    "https://docs.swift.org/latest/data/documentation/swift/array.json": {
        "kind": "symbol",
        "metadata": {"title": "Array"},
        "abstract": [{"type": "text", "text": "An ordered collection of elements."}],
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
                                "code": ["struct Array<Element>"],
                            }
                        ],
                    }
                ],
            }
        ],
        "references": {},
    },
}


class _StubResponse:
    def __init__(self, status: int, body: bytes) -> None:
        self.status = status
        self.body = body
        self.ok = 200 <= status < 300
        self.headers: dict[str, str] = {}


class _StubHttpClient:
    """HTTP client stub that serves the DocC payloads from memory."""

    requested: list[str] = []

    @classmethod
    def from_settings(cls, settings: Any) -> _StubHttpClient:
        return cls()

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        self.closed = False

    async def fetch(self, url: str, **kwargs: Any) -> _StubResponse:
        type(self).requested.append(url)
        payload = _PAYLOADS.get(url)
        if payload is None:
            return _StubResponse(404, b"not found")
        return _StubResponse(200, json.dumps(payload).encode("utf-8"))

    async def aclose(self) -> None:
        self.closed = True


@pytest.fixture
def _stub_http(monkeypatch: pytest.MonkeyPatch) -> None:
    _StubHttpClient.requested = []
    monkeypatch.setattr("docscraper.crawl.docc.HttpClient", _StubHttpClient)


async def test_crawl_writes_markdown_for_every_page(tmp_path: Path, _stub_http: None) -> None:
    result = await execute_docc_crawl(
        seed_url=SEED,
        output_base_dir=tmp_path,
        root_folder_name="swift",
        concurrency=2,
    )

    root = tmp_path / "swift"
    assert result.successful_count == 3
    assert result.failed_count == 0
    assert (root / "index.md").is_file()
    assert (root / "swift" / "index.md").is_file()
    assert (root / "swift" / "array.md").is_file()

    array_md = (root / "swift" / "array.md").read_text(encoding="utf-8")
    assert "# Array" in array_md
    assert "```swift" in array_md
    assert "struct Array<Element>" in array_md

    summary = json.loads((root / "summary.json").read_text(encoding="utf-8"))
    assert summary["successful_count"] == 3
    assert summary["failed_count"] == 0
    assert summary["strategy"] == "docc-json"
    assert (root / "docc-index.ndjson").is_file()


async def test_crawl_resumes_from_the_index(tmp_path: Path, _stub_http: None) -> None:
    first = await execute_docc_crawl(
        seed_url=SEED,
        output_base_dir=tmp_path,
        root_folder_name="swift",
        concurrency=2,
        limit=2,
    )
    assert first.successful_count == 2

    _StubHttpClient.requested = []
    second = await execute_docc_crawl(
        seed_url=SEED,
        output_base_dir=tmp_path,
        root_folder_name="swift",
        concurrency=2,
    )
    assert second.successful_count == 3
    assert "https://docs.swift.org/latest/data/documentation/swift/array.json" in (
        _StubHttpClient.requested
    )


async def test_crawl_reports_failures(tmp_path: Path, _stub_http: None) -> None:
    missing = "https://docs.swift.org/latest/data/documentation/swift/array.json"
    payload = _PAYLOADS.pop(missing)
    try:
        result = await execute_docc_crawl(
            seed_url=SEED,
            output_base_dir=tmp_path,
            root_folder_name="swift",
            concurrency=2,
        )
    finally:
        _PAYLOADS[missing] = payload

    assert result.failed_count == 1
    assert result.failed_urls[0][0].endswith("/documentation/swift/array")
    assert result.successful_count == 2
