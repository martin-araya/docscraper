"""Discoverer interface and shared error type."""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from docscraper.core.models import SiteConfig
from docscraper.discover.types import DiscovererResult
from docscraper.http.client import HttpClient


class DiscovererError(Exception):
    """Raised by a discoverer when the source can't be fetched or parsed."""


@runtime_checkable
class Discoverer(Protocol):
    """Common interface for all four URL discoverers.

    Implementations expose a ``name`` (e.g. ``"llms_txt"``) and an
    async ``discover(site, http)`` method that returns a
    :class:`DiscovererResult`.
    """

    name: str

    async def discover(self, site: SiteConfig, http: HttpClient) -> DiscovererResult: ...


__all__ = ["Discoverer", "DiscovererError"]
