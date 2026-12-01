"""Version resolver pipeline: factory + top-level entry point."""

from __future__ import annotations

from typing import Any

from docscraper.core.models import SiteConfig, VersionSource
from docscraper.http.client import HttpClient
from docscraper.versions.base import VersionResolver
from docscraper.versions.meta import MetaVersionResolver
from docscraper.versions.redirect import RedirectVersionResolver
from docscraper.versions.releases_api import ReleasesApiVersionResolver
from docscraper.versions.selector import SelectorVersionResolver
from docscraper.versions.types import ResolvedVersion

_REGISTRY: dict[VersionSource, type[Any]] = {
    VersionSource.META: MetaVersionResolver,
    VersionSource.REDIRECT: RedirectVersionResolver,
    VersionSource.RELEASES_API: ReleasesApiVersionResolver,
    VersionSource.URL: SelectorVersionResolver,
}


def get_resolver(source: VersionSource) -> VersionResolver:
    """Return an instance of the resolver registered for ``source``.

    ``VersionSource.URL`` is the default; it maps to the
    :class:`SelectorVersionResolver` (the most generic of the four
    strategies). If the ``SiteConfig`` doesn't provide a list URL and
    a CSS selector, the resolver returns an error.
    """
    if source not in _REGISTRY:
        raise ValueError(f"unknown version source: {source!r}")
    result: VersionResolver = _REGISTRY[source]()
    return result


def list_resolvers() -> list[VersionSource]:
    """Return the version sources that have an active resolver."""
    return list(_REGISTRY.keys())


async def resolve_version(site: SiteConfig, http: HttpClient) -> ResolvedVersion:
    """Resolve the latest version of ``site`` using the configured strategy."""
    try:
        resolver = get_resolver(site.version_source)
    except ValueError as exc:
        return ResolvedVersion(
            version=site.version,
            source=site.version_source,
            error=str(exc),
        )
    return await resolver.resolve(site, http)


__all__ = [
    "VersionResolver",
    "get_resolver",
    "list_resolvers",
    "resolve_version",
    "ResolvedVersion",
]
