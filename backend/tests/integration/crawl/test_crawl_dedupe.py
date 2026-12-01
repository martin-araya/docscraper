"""Integration test for deterministic crawl-links dedupe."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path

from bench.server import local_http_server

from docscraper.crawl.plan import CrawlPlan, PlannedPage
from docscraper.crawl.runner import execute_crawl_plan


def _run(coro):  # type: ignore[no-untyped-def]
    return asyncio.run(coro)


def test_execute_crawl_plan_dedupes_identical_files(tmp_path: Path) -> None:
    site_dir = tmp_path / "web"
    site_dir.mkdir()
    page = (
        "<!DOCTYPE html><html><head><title>Guide</title></head><body><main>"
        "<h1>Guide</h1><p>Same body for both pages.</p></main></body></html>"
    )
    (site_dir / "a.html").write_text(page, encoding="utf-8")
    (site_dir / "b.html").write_text(page, encoding="utf-8")
    out_dir = tmp_path / "out"
    with local_http_server(site_dir) as server:
        url_a = server.url_for("a.html")
        url_b = server.url_for("b.html")
        plan = CrawlPlan(
            seed_url=url_a,
            root_folder_name=out_dir.name,
            discovery_strategy="test",
            concurrency=1,
            pages=[
                PlannedPage(
                    url=url_a,
                    relative_path="a.md",
                    target_file="a.md",
                    section="root",
                ),
                PlannedPage(
                    url=url_b,
                    relative_path="b.md",
                    target_file="b.md",
                    section="root",
                ),
            ],
        )
        result = _run(execute_crawl_plan(plan, out_dir, tech="adhoc"))
    assert result.failed_count == 0
    assert result.duplicate_count == 1
    assert (out_dir / "a.md").is_file()
    assert not (out_dir / "b.md").exists()
    summary = json.loads((out_dir / "summary.json").read_text(encoding="utf-8"))
    assert summary["duplicate_count"] == 1
    assert summary["duplicates"][0]["url"] == url_b
