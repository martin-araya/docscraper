"""Unit tests for SSL/TLS configuration and native truststore integration."""

from __future__ import annotations

import asyncio
from pathlib import Path

import pytest

from docscraper.core.config import Settings
from docscraper.http.client import HttpClient
from docscraper.http.config import HttpConfig


def test_http_config_ssl_defaults() -> None:
    settings = Settings()
    cfg = HttpConfig.from_settings(settings)
    assert cfg.verify_ssl is True
    assert cfg.ca_bundle is None


def test_http_config_ssl_overrides() -> None:
    settings = Settings(http_verify_ssl=False, http_ca_bundle="/etc/ssl/custom.pem")
    cfg = HttpConfig.from_settings(settings)
    assert cfg.verify_ssl is False
    assert cfg.ca_bundle == "/etc/ssl/custom.pem"


@pytest.mark.asyncio
async def test_http_client_insecure_mode() -> None:
    cfg = HttpConfig(
        user_agent="test-ua",
        timeout_s=5.0,
        max_connections=5,
        crawl_delay_s=0.0,
        robots_ttl_s=60,
        verify_ssl=False,
    )
    client = HttpClient(cfg)
    raw_client = await client._ensure_client()
    assert raw_client is not None
    await client.aclose()


@pytest.mark.asyncio
async def test_http_client_ca_bundle_mode() -> None:
    import certifi

    cfg = HttpConfig(
        user_agent="test-ua",
        timeout_s=5.0,
        max_connections=5,
        crawl_delay_s=0.0,
        robots_ttl_s=60,
        verify_ssl=True,
        ca_bundle=certifi.where(),
    )
    client = HttpClient(cfg)
    try:
        raw_client = await client._ensure_client()
        assert raw_client is not None
    finally:
        await client.aclose()


def test_cli_truststore_injection() -> None:
    from docscraper.cli import _maybe_inject_truststore

    # Verify calling it doesn't crash or raise any exception
    _maybe_inject_truststore()
