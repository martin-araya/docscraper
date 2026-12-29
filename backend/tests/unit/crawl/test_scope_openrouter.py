"""OpenRouter Mintlify scope: api_reference guides + OpenAPI endpoint tree."""

from __future__ import annotations

from docscraper.crawl.scope import get_relative_path, is_url_in_seed_scope

SEED = "https://openrouter.ai/docs/api_reference/"


def test_openrouter_openapi_pages_in_scope_for_api_reference_seed() -> None:
    openapi = "https://openrouter.ai/docs/api/api-reference/analytics/query-analytics-data"
    assert is_url_in_seed_scope(openapi, SEED)
    assert get_relative_path(openapi, SEED) == ("api/api-reference/analytics/query-analytics-data")


def test_openrouter_guide_pages_remain_in_scope() -> None:
    guide = "https://openrouter.ai/docs/api_reference/authentication"
    assert is_url_in_seed_scope(guide, SEED)
    assert get_relative_path(guide, SEED) == "authentication"


def test_unrelated_openrouter_docs_out_of_scope() -> None:
    other = "https://openrouter.ai/docs/guides/overview"
    assert not is_url_in_seed_scope(other, SEED)
