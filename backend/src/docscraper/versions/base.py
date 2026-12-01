"""Common interface for the four version resolvers (Phase 8)."""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from docscraper.core.models import SiteConfig, VersionSource
from docscraper.http.client import HttpClient
from docscraper.versions.types import ResolvedVersion


class VersionResolverError(Exception):
    """Raised by a version resolver on a configuration problem (not on a network error)."""


@runtime_checkable
class VersionResolver(Protocol):
    """Common interface for the four version resolvers.

    Implementations expose a ``name``, a ``source: VersionSource`` and an
    async ``resolve(site, http) -> ResolvedVersion`` method.
    """

    name: str
    source: VersionSource

    async def resolve(self, site: SiteConfig, http: HttpClient) -> ResolvedVersion: ...


__all__ = ["VersionResolver", "VersionResolverError"]
