"""``<meta name=version>`` resolver.

Tries the following patterns in order:

* ``<meta name="version" content="X.Y.Z">``
* ``<meta property="og:version" content="X.Y.Z">``
* ``<meta name="release" content="X.Y.Z">``
* ``<meta name="docspackage:version" content="X.Y.Z">``
"""

from __future__ import annotations

import re
import time
from typing import ClassVar

from docscraper.core.models import SiteConfig, VersionSource
from docscraper.http.client import HttpClient
from docscraper.versions.types import ResolvedVersion

_PATTERNS: tuple[str, ...] = (
    r"""<meta\s+name=["']version["']\s+content=["']([^"']+)["']""",
    r"""<meta\s+property=["']og:version["']\s+content=["']([^"']+)["']""",
    r"""<meta\s+name=["']release["']\s+content=["']([^"']+)["']""",
    r"""<meta\s+name=["']docspackage:version["']\s+content=["']([^"']+)["']""",
)


class MetaVersionResolver:
    """Resolve a version by reading a known ``<meta>`` tag in the home page."""

    name: ClassVar[str] = "meta"
    source: ClassVar[VersionSource] = VersionSource.META

    async def resolve(self, site: SiteConfig, http: HttpClient) -> ResolvedVersion:
        t0 = time.perf_counter()
        try:
            resp = await http.fetch(str(site.base_url))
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
        body = resp.body.decode("utf-8", errors="replace")
        for pattern in _PATTERNS:
            m = re.search(pattern, body, re.IGNORECASE)
            if m:
                v = m.group(1).strip()
                return ResolvedVersion(
                    version=v,
                    source=self.source,
                    candidates=(v,),
                    final_url=str(resp.url),
                    duration_ms=(time.perf_counter() - t0) * 1000,
                )
        return ResolvedVersion(
            version=None,
            source=self.source,
            error="no <meta name=version> tag found",
            final_url=str(resp.url),
            duration_ms=(time.perf_counter() - t0) * 1000,
        )


__all__ = ["MetaVersionResolver"]
