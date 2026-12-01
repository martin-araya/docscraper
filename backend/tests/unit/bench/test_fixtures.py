"""Tests for the fixture builder."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from bench.fixtures.build import (
    FIXTURES_ROOT,
    build_all,
    build_api_reference,
    build_giant_single,
    build_multi_version,
    build_spa_shell,
    build_static_medium,
    build_static_small,
)


def test_build_static_small(tmp_path: Path) -> None:
    meta = build_static_small(tmp_path)
    page = tmp_path / "static_small" / "page.html"
    assert page.exists()
    assert meta.pages == 1
    assert meta.expected_size_bytes > 0
    assert len(meta.content_hash) == 64


def test_build_static_medium(tmp_path: Path) -> None:
    meta = build_static_medium(tmp_path)
    assert (tmp_path / "static_medium" / "page.html").exists()
    assert meta.expected_size_bytes > 50_000


def test_build_spa_shell(tmp_path: Path) -> None:
    build_spa_shell(tmp_path)
    assert (tmp_path / "spa_shell" / "page.html").exists()
    text = (tmp_path / "spa_shell" / "page.html").read_text(encoding="utf-8")
    assert 'id="root"' in text


def test_build_multi_version(tmp_path: Path) -> None:
    meta = build_multi_version(tmp_path)
    for v in ("v1", "v2", "latest"):
        assert (tmp_path / "multi_version" / v / "index.html").exists()
    assert meta.pages == 3


def test_build_api_reference(tmp_path: Path) -> None:
    meta = build_api_reference(tmp_path)
    assert (tmp_path / "api_reference" / "index.html").exists()
    for i in range(1, 51):
        assert (tmp_path / "api_reference" / f"fn-{i:03d}.html").exists()
    assert meta.pages == 51


def test_build_giant_single(tmp_path: Path) -> None:
    meta = build_giant_single(tmp_path)
    assert (tmp_path / "giant_single" / "page.html").exists()
    text = (tmp_path / "giant_single" / "page.html").read_text(encoding="utf-8")
    assert "a-9999" in text
    assert meta.expected_size_bytes > 200_000


def test_build_all_is_deterministic(tmp_path: Path) -> None:
    a = build_all(tmp_path)
    sizes_a = {m.name: m.expected_size_bytes for m in a}
    # Run again into a different dir
    tmp_path2 = tmp_path / "second"
    b = build_all(tmp_path2)
    sizes_b = {m.name: m.expected_size_bytes for m in b}
    assert sizes_a == sizes_b
    # And the content is byte-identical
    for profile in ("static_small", "static_medium", "spa_shell"):
        a_path = tmp_path / profile / "page.html"
        b_path = tmp_path2 / profile / "page.html"
        assert a_path.read_bytes() == b_path.read_bytes()


def test_meta_json_written(tmp_path: Path) -> None:
    build_all(tmp_path)
    for profile in (
        "static_small",
        "static_medium",
        "spa_shell",
        "multi_version",
        "api_reference",
        "giant_single",
    ):
        meta_file = tmp_path / profile / "meta.json"
        assert meta_file.exists()
        data = json.loads(meta_file.read_text(encoding="utf-8"))
        assert "name" in data
        assert "pages" in data
        assert "expected_size_bytes" in data
        assert "content_hash" in data
