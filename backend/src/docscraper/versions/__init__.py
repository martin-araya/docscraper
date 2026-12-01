"""Version resolution subsystem (Phase 8).

Four strategies that share a common interface:

* :class:`~docscraper.versions.meta.MetaVersionResolver` — read a
  ``<meta name=version>`` tag.
* :class:`~docscraper.versions.redirect.RedirectVersionResolver` —
  follow an HTTP redirect to the version path.
* :class:`~docscraper.versions.selector.SelectorVersionResolver` —
  scrape a list page with a CSS selector + regex.
* :class:`~docscraper.versions.releases_api.ReleasesApiVersionResolver` —
  parse a GitHub-style releases API.

Use :func:`~docscraper.versions.pipeline.resolve_version` as the
top-level entry point.
"""

from docscraper.versions.base import VersionResolver, VersionResolverError
from docscraper.versions.meta import MetaVersionResolver
from docscraper.versions.pipeline import (
    get_resolver,
    list_resolvers,
    resolve_version,
)
from docscraper.versions.redirect import RedirectVersionResolver
from docscraper.versions.releases_api import ReleasesApiVersionResolver
from docscraper.versions.selector import SelectorVersionResolver
from docscraper.versions.types import ResolvedVersion

__all__ = [
    "MetaVersionResolver",
    "RedirectVersionResolver",
    "ReleasesApiVersionResolver",
    "ResolvedVersion",
    "SelectorVersionResolver",
    "VersionResolver",
    "VersionResolverError",
    "get_resolver",
    "list_resolvers",
    "resolve_version",
]
