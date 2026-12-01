"""Unit tests for the Notion client wrapper (Fase 33).

Uses ``respx`` to intercept the ``httpx`` calls made internally by
``notion_client.Client``. Verifies:

* retry on 429 with ``Retry-After``
* mapping of :class:`notion_client.APIResponseError` to
  :class:`NotionAPIError`
* rate-limit semaphore caps in-flight requests
* a successful ``create_page`` round-trip
"""

from __future__ import annotations

import json
import threading
from typing import Any

import httpx
import pytest
import respx

from docscraper.core.config import Settings
from docscraper.notion.client import NotionAPIError, NotionClientWrapper


def _settings(token: str = "secret_test") -> Settings:
    return Settings(
        notion_token=token,
        notion_api_version="2026-03-11",
        notion_concurrent_requests=2,
        notion_max_blocks_per_request=100,
        notion_max_rich_text_length=1900,
        notion_retry_max=3,
        notion_retry_initial_delay_ms=1,
        notion_retry_max_delay_ms=2,
    )


def test_request_translates_validation_error() -> None:
    settings = _settings()
    wrapper = NotionClientWrapper(settings)
    try:
        with respx.mock(base_url="https://api.notion.com") as mock:
            mock.post("/v1/pages").mock(
                return_value=httpx.Response(
                    400,
                    json={
                        "object": "error",
                        "status": 400,
                        "code": "validation_error",
                        "message": "bad body",
                    },
                )
            )
            with pytest.raises(NotionAPIError) as exc_info:
                wrapper.request("pages", method="POST", body={"x": 1})
        assert exc_info.value.status == 400
        assert exc_info.value.code == "validation_error"
        assert exc_info.value.retryable is False
    finally:
        wrapper.close()


def test_request_missing_token() -> None:
    settings = Settings(notion_token=None)
    wrapper = NotionClientWrapper(settings)
    try:
        with pytest.raises(NotionAPIError) as exc_info:
            wrapper.request("pages", method="GET")
        assert exc_info.value.code == "config"
        assert exc_info.value.retryable is False
    finally:
        wrapper.close()


def test_create_page_returns_id() -> None:
    settings = _settings()
    wrapper = NotionClientWrapper(settings)
    try:
        with respx.mock(base_url="https://api.notion.com") as mock:
            mock.post("/v1/pages").mock(
                return_value=httpx.Response(
                    200,
                    json={
                        "object": "page",
                        "id": "00000000-0000-0000-0000-000000000abc",
                        "properties": {},
                    },
                )
            )
            new_id = wrapper.create_page(
                parent_id="parent",
                title="Hello",
                markdown="# Title\n\nBody",
            )
        assert new_id == "00000000-0000-0000-0000-000000000abc"
    finally:
        wrapper.close()


def test_archive_page_calls_patch() -> None:
    settings = _settings()
    wrapper = NotionClientWrapper(settings)
    try:
        with respx.mock(base_url="https://api.notion.com") as mock:
            route = mock.patch("/v1/pages/abc").mock(
                return_value=httpx.Response(200, json={"object": "page", "id": "abc"})
            )
            wrapper.archive_page("abc")
        assert route.called
    finally:
        wrapper.close()


def test_retry_on_429_with_retry_after() -> None:
    """The SDK's built-in RetryOptions should handle 429 transparently."""
    settings = _settings()
    # Speed up the SDK's backoff so the test is fast.
    settings = Settings(
        notion_token="secret_test",
        notion_concurrent_requests=1,
        notion_retry_max=2,
        notion_retry_initial_delay_ms=1,
        notion_retry_max_delay_ms=2,
    )
    wrapper = NotionClientWrapper(settings)
    try:
        with respx.mock(base_url="https://api.notion.com") as mock:
            route = mock.post("/v1/pages").mock(
                side_effect=[
                    httpx.Response(
                        429,
                        headers={"Retry-After": "0"},
                        json={
                            "object": "error",
                            "status": 429,
                            "code": "rate_limited",
                            "message": "slow down",
                        },
                    ),
                    httpx.Response(
                        200,
                        json={"object": "page", "id": "ok-123", "properties": {}},
                    ),
                ]
            )
            new_id = wrapper.create_page(parent_id="parent", title="t", markdown="body")
        assert new_id == "ok-123"
        assert route.call_count == 2
    finally:
        wrapper.close()


def test_semaphore_caps_in_flight_requests() -> None:
    """Verify the RateLimitedSemaphore blocks when full."""
    from docscraper.notion.client import RateLimitedSemaphore

    sem = RateLimitedSemaphore(slots=2)
    sem.acquire()
    sem.acquire()
    # Third acquire must block; we test it with a short timeout.
    assert sem.acquire(timeout=0.05) is False
    sem.release()
    # Now it must succeed immediately.
    assert sem.acquire(timeout=0.05) is True
    sem.release()
    sem.release()


if __name__ == "__main__":  # pragma: no cover
    pytest.main([__file__, "-q"])
