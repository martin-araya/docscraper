"""Tests for the link bench stage (Phase 12)."""

from __future__ import annotations

from bench.stages import link as link_stage
from bench.types import discover_fixtures


def test_link_stage_runs(tmp_fixtures_root) -> None:
    fixtures = discover_fixtures(tmp_fixtures_root)
    results = link_stage.run(fixtures, reps=1, warmup=0)
    assert results
    for r in results:
        assert r.stage == "link"
        assert r.items_per_s > 0
        assert r.bytes >= 0
