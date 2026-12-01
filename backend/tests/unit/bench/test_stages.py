"""Tests for the bench stages (parse, write, fetch, e2e)."""

from __future__ import annotations

import asyncio
from pathlib import Path

import pytest
from bench.server import local_http_server
from bench.stages import fetch, parse, write
from bench.types import FixtureRef, discover_fixtures


def test_discover_fixtures(small_fixtures_root: Path) -> None:
    fixtures = discover_fixtures(small_fixtures_root)
    assert len(fixtures) == 1
    assert fixtures[0].name == "static_small/page.html"


def test_discover_fixtures_full(tmp_fixtures_root: Path) -> None:
    fixtures = discover_fixtures(tmp_fixtures_root)
    # 1 static_small + 1 static_medium + 1 spa_shell + 3 multi_version +
    # 51 api_reference + 1 giant_single + 1 docs/intro.html (static_site
    # root files are not picked up by the recursive walker) = 58, plus
    # 1 each for react, angular, micronaut, docs_rs, javadoc, typedoc,
    # sphinx (Bloque E fixtures, Phase 13-15) = 65, plus the api_reference
    # index = 66.
    assert len(fixtures) == 66
    names = {f.name for f in fixtures}
    assert "api_reference/index.html" in names
    assert "giant_single/page.html" in names


def test_parse_stage_runs(small_fixtures_root: Path) -> None:
    fixtures = discover_fixtures(small_fixtures_root)
    results = parse.run(fixtures, reps=2, warmup=0)
    assert len(results) == 1
    r = results[0]
    assert r.stage == "parse"
    assert r.fixture == "static_small/page.html"
    assert r.bytes > 0
    assert r.duration_s > 0
    assert r.mb_per_s > 0


def test_write_stage_runs(small_fixtures_root: Path) -> None:
    fixtures = discover_fixtures(small_fixtures_root)
    results = write.run(fixtures, reps=2, warmup=0)
    assert len(results) == 1
    r = results[0]
    assert r.stage == "write"
    assert r.items_per_s > 0


def test_fetch_stage_runs(small_fixtures_root: Path) -> None:
    fixtures = discover_fixtures(small_fixtures_root)
    with local_http_server(small_fixtures_root) as server:
        results = asyncio.run(fetch.run(fixtures, server, reps=2, warmup=0))
    assert len(results) == 1
    r = results[0]
    assert r.stage == "fetch"
    assert r.items_per_s > 0
    assert r.p95_ms >= r.p50_ms


def test_stage_result_serializes_to_dict(small_fixtures_root: Path) -> None:
    fixtures = discover_fixtures(small_fixtures_root)
    results = parse.run(fixtures, reps=1, warmup=0)
    d = results[0].to_dict()
    assert d["stage"] == "parse"
    assert "items_per_s" in d
    assert "mb_per_s" in d
