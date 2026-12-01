"""Bench stage: link rewriting (Phase 12).

Measures how many Markdown bodies per second the link rewriter
processes. The corpus is the bench fixtures' HTML — we extract the
``<a href>`` and ``<img src>`` tags, build a minimal Markdown body
with those links, wrap it in a frontmatter block, and run the
rewriter in ``image_mode='absolute'`` (no network I/O) so the
measurement is purely CPU-bound.
"""

from __future__ import annotations

import time
from datetime import UTC, datetime
from pathlib import Path

from bench.metrics import LatencyStats, ThroughputStats, rss_kb
from bench.types import FixtureRef, StageResult
from docscraper.core.models import Page, PageStatus, new_id
from docscraper.links import build_link_map, rewrite_markdown

_FRONTMATTER_TEMPLATE = (
    "---\nsource_url: https://bench.local/{path}/\ntech: bench\nversion: '1.0'\n---\n\n"
)


def _wrap(html: str) -> str:
    """Build a tiny Markdown body with the fixture's links."""
    from selectolax.lexbor import LexborHTMLParser

    parser = LexborHTMLParser(html)
    parts: list[str] = []
    for el in parser.css("a[href]"):
        href = el.attributes.get("href")
        if href:
            parts.append(f"[link]({href})")
    for el in parser.css("img[src]"):
        src = el.attributes.get("src")
        if src:
            parts.append(f"![img]({src})")
    body = "\n".join(parts) or "(no links)"
    return _FRONTMATTER_TEMPLATE.format(path="bench") + body


def _rewrite(md: str) -> str:
    """Run the rewriter on a single body and return the result."""
    fake_page = Page(
        id=new_id(),
        tech="bench",
        version="1.0",
        source_url="https://bench.local/bench/",  # type: ignore[arg-type]
        status=PageStatus.SCRAPED,
        markdown_path="/out/bench/1.0/bench/index.md",
        scraped_at=datetime(2026, 10, 11, tzinfo=UTC),
        created_at=datetime(2026, 10, 11, tzinfo=UTC),
        updated_at=datetime(2026, 10, 11, tzinfo=UTC),
    )
    link_map = build_link_map([fake_page], base_url="https://bench.local")
    result = rewrite_markdown(
        md,
        source_url="https://bench.local/bench/",
        base_url="https://bench.local",
        link_map=link_map,
        from_md=Path("/out/bench/1.0/bench/index.md"),
    )
    return result.markdown


def _make_result(
    fixture: FixtureRef,
    samples_ms: list[float],
    duration_s: float,
    rss_start_kb: int,
    rss_end_kb: int,
) -> StageResult:
    lat = LatencyStats.from_samples(samples_ms)
    reps = max(1, len(samples_ms))
    per_fixture_duration_s = duration_s / reps
    tp = ThroughputStats.from_work(
        items=1,
        bytes_total=fixture.size_bytes,
        duration_s=per_fixture_duration_s,
    )
    return StageResult(
        stage="link",
        fixture=fixture.name,
        items=1,
        bytes=fixture.size_bytes,
        duration_s=per_fixture_duration_s,
        p50_ms=lat.p50_ms,
        p95_ms=lat.p95_ms,
        p99_ms=lat.p99_ms,
        min_ms=lat.min_ms,
        median_ms=lat.median_ms,
        max_ms=lat.max_ms,
        items_per_s=tp.items_per_s,
        mb_per_s=tp.mb_per_s,
        rss_start_kb=rss_start_kb,
        rss_end_kb=rss_end_kb,
        rss_delta_kb=rss_end_kb - rss_start_kb,
    )


def run(fixtures: list[FixtureRef], *, reps: int = 3, warmup: int = 1) -> list[StageResult]:
    if not fixtures:
        return []
    bodies: dict[str, str] = {f.name: _wrap(f.local_path.read_text("utf-8")) for f in fixtures}
    for _ in range(warmup):
        for body in bodies.values():
            _rewrite(body)
    rss_start = rss_kb()
    total_start = time.perf_counter()
    samples: dict[str, list[float]] = {f.name: [] for f in fixtures}
    for _ in range(reps):
        for f in fixtures:
            t0 = time.perf_counter()
            _rewrite(bodies[f.name])
            dt_ms = (time.perf_counter() - t0) * 1000
            samples[f.name].append(dt_ms)
    total_s = time.perf_counter() - total_start
    rss_end = rss_kb()
    return [_make_result(f, samples[f.name], total_s, rss_start, rss_end) for f in fixtures]


__all__ = ["run"]
