"""Unit tests for the IdempotencyMap (Fase 33)."""

from __future__ import annotations

import pytest

from docscraper.notion.idempotency import IdempotencyMap
from docscraper.store.connection import Store


@pytest.fixture
def store() -> Store:
    s = Store.in_memory()
    try:
        yield s
    finally:
        s.close()


def test_get_returns_none_when_missing(store: Store) -> None:
    m = IdempotencyMap(store)
    assert m.get("react", "1.0", "intro") is None


def test_put_then_get_roundtrip(store: Store) -> None:
    m = IdempotencyMap(store)
    m.put("react", "1.0", "intro", "page-123", "hash-abc")
    ref = m.get("react", "1.0", "intro")
    assert ref is not None
    assert ref.notion_page_id == "page-123"
    assert ref.content_hash == "hash-abc"
    assert ref.last_exported_at


def test_put_overwrites_existing(store: Store) -> None:
    m = IdempotencyMap(store)
    m.put("react", "1.0", "intro", "page-1", "h1")
    m.put("react", "1.0", "intro", "page-2", "h2")
    ref = m.get("react", "1.0", "intro")
    assert ref is not None
    assert ref.notion_page_id == "page-2"
    assert ref.content_hash == "h2"


def test_delete_returns_count(store: Store) -> None:
    m = IdempotencyMap(store)
    m.put("react", "1.0", "intro", "page-1", "h1")
    assert m.delete("react", "1.0", "intro") == 1
    assert m.get("react", "1.0", "intro") is None
    assert m.delete("react", "1.0", "intro") == 0


def test_list_for_tech_version_sorted(store: Store) -> None:
    m = IdempotencyMap(store)
    m.put("react", "1.0", "intro", "p1", "h1")
    m.put("react", "1.0", "advanced", "p2", "h2")
    refs = m.list_for_tech_version("react", "1.0")
    assert [r.md_path for r in refs] == ["advanced", "intro"]


if __name__ == "__main__":  # pragma: no cover
    pytest.main([__file__, "-q"])
