"""Tests for the adapter registry and dispatch logic."""

from __future__ import annotations

import pytest

from docscraper.core.models import SiteConfig
from docscraper.extract.base import Adapter
from docscraper.extract.registry import (
    _REGISTRY,
    get_adapter_for,
    list_registered,
    register,
)
from docscraper.extract.trafilatura_adapter import TrafilaturaAdapter
from docscraper.extract.yaml_adapter import YAMLAdapter


def test_returns_trafilatura_when_no_config_and_no_adapter() -> None:
    site = SiteConfig(tech="react", name="React", base_url="https://react.dev/")
    a = get_adapter_for(site)
    assert isinstance(a, TrafilaturaAdapter)
    assert a.name == "react"
    assert a.needs_js is False


def test_returns_yaml_when_config_present() -> None:
    site = SiteConfig(
        tech="actix",
        name="Actix",
        base_url="https://actix.rs/",
        adapter_config={"content_selector": "main"},
    )
    a = get_adapter_for(site)
    assert isinstance(a, YAMLAdapter)
    assert a.name == "actix"


def test_registered_class_takes_precedence() -> None:
    @register("custom-tech")
    class _CustomAdapter:
        name = "custom-tech"
        needs_js = True

        async def discover(self, site, http):
            return []

        async def extract(self, html, url):
            from docscraper.extract.types import ExtractedPage

            return ExtractedPage(title=None, content="")

        async def breadcrumbs(self, html):
            return []

    try:
        site = SiteConfig(
            tech="custom-tech",
            name="Custom",
            base_url="https://example.com/",
            adapter="custom-tech",
        )
        a = get_adapter_for(site)
        assert isinstance(a, _CustomAdapter)
        assert "custom-tech" in list_registered()
    finally:
        _REGISTRY.pop("custom-tech", None)


def test_registered_class_satisfies_protocol() -> None:
    @register("another-tech")
    class _Another:
        name = "another-tech"
        needs_js = False

        async def discover(self, site, http):
            return []

        async def extract(self, html, url):
            from docscraper.extract.types import ExtractedPage

            return ExtractedPage(title=None, content="")

        async def breadcrumbs(self, html):
            return []

    try:
        from docscraper.extract.trafilatura_adapter import TrafilaturaAdapter as _T

        assert isinstance(_Another(), Adapter)
        assert isinstance(_T(), Adapter)
    finally:
        _REGISTRY.pop("another-tech", None)
