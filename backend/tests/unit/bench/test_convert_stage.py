"""Tests for the bench convert stages (Phase 10)."""

from __future__ import annotations

from pathlib import Path

from bench.stages import convert as convert_stage
from bench.types import discover_fixtures


def test_convert_stage_runs(tmp_fixtures_root: Path) -> None:
    fixtures = discover_fixtures(tmp_fixtures_root)
    results = convert_stage.run(fixtures, mode="docscraper", reps=1, warmup=0)
    assert results, "expected at least one result"
    for r in results:
        assert r.stage == "convert_prop"
        assert r.items_per_s > 0
        assert r.bytes > 0


def test_convert_markdownify_stage_runs(tmp_fixtures_root: Path) -> None:
    fixtures = discover_fixtures(tmp_fixtures_root)
    results = convert_stage.run(fixtures, mode="markdownify", reps=1, warmup=0)
    assert results
    for r in results:
        assert r.stage == "convert_baseline_markdownify"
        assert r.items_per_s > 0


def test_unfenced_ratio_under_2pct(tmp_fixtures_root: Path) -> None:
    """The acceptance gate: <2% of code blocks should be unfenced in fixtures."""
    from docscraper.convert import convert

    total_blocks = 0
    unfenced = 0
    for path in sorted(tmp_fixtures_root.rglob("*.html")):
        html = path.read_text(encoding="utf-8")
        # Some bench fixtures are fragments; wrap them so the converter
        # can parse them like a full document.
        if not html.lstrip().lower().startswith("<html"):
            html = f"<!DOCTYPE html><html><body>{html}</body></html>"
        result = convert(html)
        total_blocks += result.stats.code_blocks
        unfenced += result.stats.code_blocks_unfenced
    if total_blocks == 0:
        # No code blocks in fixtures — nothing to assert.
        return
    ratio = unfenced / total_blocks
    assert ratio < 0.02, (
        f"unfenced code-block ratio {ratio:.2%} ({unfenced}/{total_blocks}) "
        "exceeds the 2% budget — extend the language whitelist"
    )
