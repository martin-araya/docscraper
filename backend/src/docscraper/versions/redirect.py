"""HTTP-redirect version resolver.

GET ``<base>/<version_alias_path>`` (default ``latest``), follow the
``Location`` header, and parse the version from the last path segment of
the redirect target.
"""

from __future__ import annotations

import time
from typing import ClassVar

from docscraper.core.models import SiteConfig, VersionSource
from docscraper.http.client import HttpClient
from docscraper.versions.types import ResolvedVersion


def _parse_version_from_path(final_url: str) -> str | None:
    """Extract a version-shaped token from the last URL path segment.

    Strips a leading ``v`` and a trailing ``-suffix`` (anything after
    the version number). Returns ``None`` if the result doesn't look
    like a version.
    """
    segment = final_url.rstrip("/").rsplit("/", 1)[-1]
    candidate = segment.lstrip("v").strip()
    candidate = candidate.split("-")[0]
    if not candidate or not candidate[0].isdigit():
        return None
    parts = candidate.split(".")
    if len(parts) < 2 or not all(p.isdigit() for p in parts[:3]):
        return None
    return ".".join(parts[:3]) if len(parts) >= 3 else candidate


class RedirectVersionResolver:
    """Resolve a version by following an HTTP redirect to the version path."""

    name: ClassVar[str] = "redirect"
    source: ClassVar[VersionSource] = VersionSource.REDIRECT

    async def resolve(self, site: SiteConfig, http: HttpClient) -> ResolvedVersion:
        t0 = time.perf_counter()
        alias_path = site.version_alias_path or "latest"
        url = f"{str(site.base_url).rstrip('/')}/{alias_path}"
        try:
            resp = await http.fetch(url)
        except Exception as exc:
            return ResolvedVersion(
                version=None,
                source=self.source,
                error=f"fetch failed: {exc}",
                duration_ms=(time.perf_counter() - t0) * 1000,
            )
        final = str(resp.url)
        version = _parse_version_from_path(final)
        if version is None:
            return ResolvedVersion(
                version=None,
                source=self.source,
                error=f"cannot parse version from {final!r}",
                final_url=final,
                duration_ms=(time.perf_counter() - t0) * 1000,
            )
        return ResolvedVersion(
            version=version,
            source=self.source,
            candidates=(version,),
            final_url=final,
            duration_ms=(time.perf_counter() - t0) * 1000,
        )


__all__ = ["RedirectVersionResolver", "_parse_version_from_path"]
