"""Tests for the AssetRepository (Phase 12)."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from docscraper.core.models import Asset, new_id


def _asset(**overrides: object) -> Asset:
    base: dict[str, object] = {
        "id": new_id(),
        "tech": "actix",
        "version": "1.0",
        "source_url": "https://actix.rs/img.png",
        "local_path": "/out/actix/1.0/_assets/abc.png",
        "sha256": "a" * 64,
        "bytes": 1024,
        "content_type": "image/png",
        "downloaded_at": datetime(2026, 10, 11, tzinfo=UTC),
    }
    base.update(overrides)
    return Asset(**base)  # type: ignore[arg-type]


def test_upsert_inserts_new_asset(store) -> None:
    asset = _asset()
    stored = store.assets.upsert(asset)
    assert stored.id == asset.id
    assert stored.bytes == 1024


def test_upsert_updates_existing_by_url(store) -> None:
    a = _asset(source_url="https://actix.rs/x.png")
    store.assets.upsert(a)
    b = _asset(source_url="https://actix.rs/x.png", bytes=2048, local_path="/new/path.png")
    stored = store.assets.upsert(b)
    assert stored.id == a.id  # id preserved
    assert stored.bytes == 2048


def test_find_by_url(store) -> None:
    a = _asset(source_url="https://actix.rs/x.png")
    store.assets.upsert(a)
    found = store.assets.find_by_url("actix", "1.0", "https://actix.rs/x.png")
    assert found is not None
    assert found.id == a.id


def test_find_by_url_missing(store) -> None:
    assert store.assets.find_by_url("actix", "1.0", "https://nope/") is None


def test_find_by_sha256(store) -> None:
    a = _asset(sha256="b" * 64)
    store.assets.upsert(a)
    found = store.assets.find_by_sha256("actix", "1.0", "b" * 64)
    assert found is not None


def test_list_for_tech_version(store) -> None:
    a = _asset(source_url="https://actix.rs/a.png")
    b = _asset(source_url="https://actix.rs/b.png", sha256="c" * 64)
    store.assets.upsert(a)
    store.assets.upsert(b)
    listed = store.assets.list_for_tech_version("actix", "1.0")
    assert {x.id for x in listed} == {a.id, b.id}


def test_bulk_upsert(store) -> None:
    assets = [_asset(source_url=f"https://actix.rs/{i}.png", sha256=f"{i:064x}") for i in range(3)]
    affected = store.assets.bulk_upsert(assets)
    assert affected == 3
    listed = store.assets.list_for_tech_version("actix", "1.0")
    assert len(listed) == 3
