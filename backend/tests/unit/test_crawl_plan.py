"""Unit tests for crawl planning, hostname derivation, scope checks, and plan execution."""

from __future__ import annotations

import asyncio
from pathlib import Path
from unittest.mock import AsyncMock, patch

import pytest

from docscraper.crawl.hostname import derive_root_folder_name
from docscraper.crawl.plan import (
    CrawlPlan,
    build_crawl_plan,
    generate_plan_markdown,
    persist_crawl_plan,
)
from docscraper.crawl.runner import execute_crawl_plan
from docscraper.crawl.scope import get_relative_path, is_url_in_seed_scope


def test_derive_root_folder_name():
    """Verify hostname-based root folder derivation rules."""
    assert derive_root_folder_name("https://nextjs.org/docs") == "nextjs"
    assert derive_root_folder_name("https://www.nextjs.org/docs") == "nextjs"
    assert derive_root_folder_name("https://docs.nextjs.com") == "docs-nextjs"
    assert derive_root_folder_name("nextjs.org/docs") == "nextjs"
    assert derive_root_folder_name("https://docs.astral.sh/uv/") == "docs-astral"
    assert derive_root_folder_name("https://react.dev/reference/react") == "react"
    assert derive_root_folder_name("https://robyn.tech/documentation/en") == "robyn"
    assert derive_root_folder_name("https://actix.rs/docs/") == "actix"
    assert derive_root_folder_name("https://example.co.uk/docs") == "example"
    assert derive_root_folder_name("") == "root"


def test_is_url_in_seed_scope():
    """Verify scope filtering respects segment boundaries."""
    seed = "https://nextjs.org/docs"

    # In scope
    assert is_url_in_seed_scope("https://nextjs.org/docs", seed) is True
    assert is_url_in_seed_scope("https://nextjs.org/docs/", seed) is True
    assert is_url_in_seed_scope("https://nextjs.org/docs/app", seed) is True
    assert is_url_in_seed_scope("https://nextjs.org/docs/app/getting-started", seed) is True
    assert is_url_in_seed_scope("https://www.nextjs.org/docs/app", seed) is True

    # Out of scope
    assert is_url_in_seed_scope("https://nextjs.org/docs-old", seed) is False
    assert is_url_in_seed_scope("https://nextjs.org/docs-old/page", seed) is False
    assert is_url_in_seed_scope("https://nextjs.org/blog", seed) is False
    assert is_url_in_seed_scope("https://otherdomain.org/docs", seed) is False

    # Angular.dev multi-section scope
    ang_seed = "https://angular.dev/overview"
    assert is_url_in_seed_scope("https://angular.dev/overview", ang_seed) is True
    assert is_url_in_seed_scope("https://angular.dev/guide/components", ang_seed) is True
    assert is_url_in_seed_scope("https://angular.dev/api/core/Component", ang_seed) is True
    assert is_url_in_seed_scope("https://angular.dev/tutorials/learn-angular", ang_seed) is True
    assert is_url_in_seed_scope("https://angular.dev/errors/NG0100", ang_seed) is True
    assert is_url_in_seed_scope("https://otherdomain.org/guide", ang_seed) is False


def test_get_relative_path():
    """Verify relative path extraction and document extension stripping."""
    seed = "https://nextjs.org/docs"
    assert get_relative_path("https://nextjs.org/docs", seed) == ""
    assert get_relative_path("https://nextjs.org/docs/app", seed) == "app"
    assert (
        get_relative_path("https://nextjs.org/docs/app/getting-started", seed)
        == "app/getting-started"
    )
    assert (
        get_relative_path("https://nextjs.org/docs/app/getting-started.html", seed)
        == "app/getting-started"
    )
    assert get_relative_path("https://nextjs.org/blog", seed) is None

    # Angular.dev relative paths
    ang_seed = "https://angular.dev/overview"
    assert get_relative_path("https://angular.dev/overview", ang_seed) == "overview"
    assert get_relative_path("https://angular.dev/guide/components", ang_seed) == "guide/components"
    assert (
        get_relative_path("https://angular.dev/api/core/Component", ang_seed)
        == "api/core/Component"
    )


def test_build_crawl_plan_user_example():
    """Verify exact URL-to-file mapping specified by the user."""
    seed = "https://nextjs.org/docs"
    urls = [
        "https://nextjs.org/docs",
        "https://nextjs.org/docs/app",
        "https://nextjs.org/docs/app/getting-started",
        "https://nextjs.org/docs/app/getting-started/installation",
        "https://nextjs.org/docs/pages/installation",
        "https://nextjs.org/docs/messages/example-error",
    ]

    plan = build_crawl_plan(seed, urls, concurrency=4)

    assert plan.root_folder_name == "nextjs"
    assert plan.total_urls == 6
    assert plan.concurrency == 4

    mapping = {p.url: p.target_file for p in plan.pages}
    assert mapping["https://nextjs.org/docs"] == "index.md"
    assert mapping["https://nextjs.org/docs/app"] == "app/index.md"
    assert mapping["https://nextjs.org/docs/app/getting-started"] == "app/getting-started/index.md"
    assert (
        mapping["https://nextjs.org/docs/app/getting-started/installation"]
        == "app/getting-started/installation.md"
    )
    assert mapping["https://nextjs.org/docs/pages/installation"] == "pages/installation.md"
    assert mapping["https://nextjs.org/docs/messages/example-error"] == "messages/example-error.md"

    # Dynamic sections
    assert plan.sections_count == {
        "(root)": 1,
        "app": 3,
        "messages": 1,
        "pages": 1,
    }

    # ASCII tree includes sections and index.md
    assert "nextjs/" in plan.tree_text
    assert "plan.md" in plan.tree_text
    assert "app/" in plan.tree_text
    assert "index.md" in plan.tree_text


def test_collision_resolution():
    """Verify that two URLs mapping to the same filename are resolved deterministically."""
    seed = "https://example.com/docs"
    urls = [
        "https://example.com/docs/guide",
        "https://example.com/docs/guide.html",
    ]

    plan = build_crawl_plan(seed, urls)
    targets = [p.target_file for p in plan.pages if p.url != "https://example.com/docs"]
    assert len(targets) == 2
    assert "guide.md" in targets
    assert "guide-2.md" in targets
    assert len(plan.collisions_resolved) == 1


def test_persist_crawl_plan(tmp_path: Path):
    """Verify that plan.md is saved and planned directory folders are pre-created."""
    seed = "https://nextjs.org/docs"
    urls = [
        "https://nextjs.org/docs",
        "https://nextjs.org/docs/app/getting-started/installation",
        "https://nextjs.org/docs/messages/error-1",
    ]

    plan = build_crawl_plan(seed, urls)
    plan_path = persist_crawl_plan(plan, tmp_path)

    assert plan_path.is_file()
    assert plan_path.name == "plan.md"
    assert plan_path.parent.name == "nextjs"

    # Pre-created directories
    assert (tmp_path / "nextjs" / "app" / "getting-started").is_dir()
    assert (tmp_path / "nextjs" / "messages").is_dir()

    content = plan_path.read_text(encoding="utf-8")
    assert "# Plan de Scraping y Estructura de Archivos (nextjs)" in content
    assert "https://nextjs.org/docs/app/getting-started/installation" in content
    assert "app/getting-started/installation.md" in content


@pytest.mark.asyncio
async def test_execute_crawl_plan_concurrency_limit(tmp_path: Path):
    """Verify that global concurrency limit is strictly obeyed during execution."""
    seed = "https://testsite.org/docs"
    urls = [f"https://testsite.org/docs/page-{i}" for i in range(12)]
    concurrency_limit = 3
    plan = build_crawl_plan(seed, urls, concurrency=concurrency_limit)
    persist_crawl_plan(plan, tmp_path)

    active_tasks = 0
    max_active_observed = 0
    lock = asyncio.Lock()

    class FakeResponse:
        status = 200
        ok = True
        body = b"<html><body><h1>Title</h1><p>Content</p></body></html>"

    class FakeHttpClient:
        async def fetch(self, url: str):
            nonlocal active_tasks, max_active_observed
            async with lock:
                active_tasks += 1
                if active_tasks > max_active_observed:
                    max_active_observed = active_tasks
            # Simulate network delay
            await asyncio.sleep(0.05)
            async with lock:
                active_tasks -= 1
            return FakeResponse()

        async def aclose(self):
            pass

    fake_client = FakeHttpClient()
    res = await execute_crawl_plan(
        plan=plan,
        output_base_dir=tmp_path,
        client=fake_client,
        mermaid_tables=False,
    )

    assert res.successful_count == 13  # 12 child pages + 1 seed root page
    assert res.failed_count == 0
    assert max_active_observed <= concurrency_limit
    assert max_active_observed > 1
