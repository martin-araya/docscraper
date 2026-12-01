"""Releases-API version resolver (GitHub-style).

GET ``SiteConfig.releases_api_url``, parse the JSON, and extract
``tag_name`` (or ``name`` / ``version`` as a fallback) from the first
release. A leading ``v`` is stripped to match the convention.
"""

from __future__ import annotations

import json
import time
from typing import Any, ClassVar

from docscraper.core.models import SiteConfig, VersionSource
from docscraper.http.client import HttpClient
from docscraper.versions.types import ResolvedVersion


def _first_tag(data: Any) -> str | None:
    """Find a version-shaped string in the first item of a release list.

    Accepts a list of release dicts or a single release dict. The
    candidates are the conventional keys ``tag_name``, ``name`` and
    ``version``.
    """
    items = data if isinstance(data, list) else [data]
    if not items:
        return None
    first = items[0]
    if not isinstance(first, dict):
        return None
    for key in ("tag_name", "name", "version"):
        value = first.get(key)
        if isinstance(value, str) and value:
            return value.lstrip("v").strip()
    return None


class ReleasesApiVersionResolver:
    """Resolve the latest version from a GitHub-style releases API."""

    name: ClassVar[str] = "releases_api"
    source: ClassVar[VersionSource] = VersionSource.RELEASES_API

    async def resolve(self, site: SiteConfig, http: HttpClient) -> ResolvedVersion:
        t0 = time.perf_counter()
        url = site.releases_api_url
        if not url:
            return ResolvedVersion(
                version=None,
                source=self.source,
                error="releases_api_url must be set",
                duration_ms=(time.perf_counter() - t0) * 1000,
            )
        try:
            resp = await http.fetch(str(url))
        except Exception as exc:
            return ResolvedVersion(
                version=None,
                source=self.source,
                error=f"fetch failed: {exc}",
                duration_ms=(time.perf_counter() - t0) * 1000,
            )
        if resp.status != 200 or resp.body is None:
            return ResolvedVersion(
                version=None,
                source=self.source,
                error=f"status {resp.status}",
                final_url=str(resp.url),
                duration_ms=(time.perf_counter() - t0) * 1000,
            )
        try:
            data = json.loads(resp.body.decode("utf-8", errors="replace"))
        except json.JSONDecodeError as exc:
            return ResolvedVersion(
                version=None,
                source=self.source,
                error=f"JSON parse: {exc}",
                final_url=str(resp.url),
                duration_ms=(time.perf_counter() - t0) * 1000,
            )
        tag = _first_tag(data)
        if not tag:
            return ResolvedVersion(
                version=None,
                source=self.source,
                error="no tag_name/name/version in API response",
                final_url=str(resp.url),
                duration_ms=(time.perf_counter() - t0) * 1000,
            )
        return ResolvedVersion(
            version=tag,
            source=self.source,
            candidates=(tag,),
            final_url=str(resp.url),
            duration_ms=(time.perf_counter() - t0) * 1000,
        )


__all__ = ["ReleasesApiVersionResolver"]
