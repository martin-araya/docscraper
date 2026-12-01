"""Adapter registry: pick the right adapter for a :class:`SiteConfig`."""

from __future__ import annotations

from typing import Any

from docscraper.core.models import SiteConfig
from docscraper.extract.base import Adapter
from docscraper.extract.generic import GenericAdapter
from docscraper.extract.trafilatura_adapter import TrafilaturaAdapter
from docscraper.extract.yaml_adapter import YAMLAdapter

_REGISTRY: dict[str, type[Adapter]] = {
    "generic": GenericAdapter,
}


def register(name: str) -> Any:
    """Class decorator that registers an :class:`Adapter` subclass under ``name``."""

    def _decorator(cls: type[Adapter]) -> type[Adapter]:
        _REGISTRY[name] = cls
        return cls

    return _decorator


def get_adapter_for(site: SiteConfig) -> Adapter:
    """Return the right adapter for ``site``.

    Priority:

    1. ``site.adapter`` matches a registered class (custom Python
       adapter registered via :func:`register` or ``generic``).
    2. ``SiteConfig.adapter_config`` is non-empty →
       :class:`YAMLAdapter` (declarative).
    3. otherwise → :class:`TrafilaturaAdapter` (fallback).
    """
    if site.adapter and site.adapter in _REGISTRY:
        cls = _REGISTRY[site.adapter]
        result: Adapter = cls()
    elif site.adapter == "generic" or site.tech == "adhoc":
        result = GenericAdapter()
    elif site.adapter_config:
        result = YAMLAdapter(site)  # type: ignore[assignment]
    else:
        result = TrafilaturaAdapter(tech=site.tech, needs_js=site.needs_js)  # type: ignore[assignment]
    return result


def list_registered() -> list[str]:
    """Return the names of all custom-registered adapter classes."""
    return list(_REGISTRY.keys())


__all__ = ["register", "get_adapter_for", "list_registered"]
