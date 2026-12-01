"""Crawl package: planning, section grouping, hostname root naming, and execution."""

from docscraper.crawl.bundle import generate_documentation_bundle
from docscraper.crawl.hostname import derive_root_folder_name
from docscraper.crawl.plan import (
    CrawlPlan,
    PlannedPage,
    build_crawl_plan,
    generate_plan_markdown,
    persist_crawl_plan,
)
from docscraper.crawl.runner import CrawlExecutionResult, execute_crawl_plan
from docscraper.crawl.scope import get_relative_path, is_url_in_seed_scope

__all__ = [
    "derive_root_folder_name",
    "is_url_in_seed_scope",
    "get_relative_path",
    "PlannedPage",
    "CrawlPlan",
    "build_crawl_plan",
    "generate_plan_markdown",
    "persist_crawl_plan",
    "CrawlExecutionResult",
    "execute_crawl_plan",
    "generate_documentation_bundle",
]
