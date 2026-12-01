"""CSS-selector + regex version resolver.

GET ``SiteConfig.version_list_url``, apply ``SiteConfig.version_selector``
to extract candidates, and use ``SiteConfig.version_regex`` to find a
version-shaped token in each match. Returns the first match.
"""

from __future__ import annotations

import re
import time
from typing import ClassVar

from docscraper.core.models import SiteConfig, VersionSource
from docscraper.http.client import HttpClient
from docscraper.versions.types import ResolvedVersion

_DEFAULT_REGEX = r"(\d+\.\d+(?:\.\d+)?)"


def _parse_version(text: str, regex: re.Pattern[str]) -> str | None:
    m = regex.search(text)
    if not m:
        return None
    raw = m.group(1) if m.groups() else m.group(0)
    # Only split on "." when the surrounding characters are digits; this
    # preserves pre-release suffixes like ``3.1.4-rc.2`` (the regex already
    # captured the whole token, so we don't need to drop anything).
    parts = raw.split(".")
    if not parts or not parts[0].isdigit():
        return None
    # If the 4th part (e.g. ``2`` in ``3.1.4-rc.2``) is a number, treat
    # the whole token as a version with a pre-release suffix.
    if len(parts) > 3 and parts[3].isdigit():
        return raw
    return ".".join(parts[:3]) if len(parts) >= 3 else raw


class SelectorVersionResolver:
    """Resolve a version by scraping a list page and matching a CSS selector."""

    name: ClassVar[str] = "selector"
    source: ClassVar[VersionSource] = VersionSource.URL  # no dedicated enum

    async def resolve(self, site: SiteConfig, http: HttpClient) -> ResolvedVersion:
        t0 = time.perf_counter()
        list_url = site.version_list_url
        css = site.version_selector
        if not list_url or not css:
            return ResolvedVersion(
                version=None,
                source=self.source,
                error="version_list_url and version_selector must be set",
                duration_ms=(time.perf_counter() - t0) * 1000,
            )
        try:
            resp = await http.fetch(str(list_url))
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
        try:
            from selectolax.lexbor import LexborHTMLParser

            tree = LexborHTMLParser(body)
        except Exception as exc:
            return ResolvedVersion(
                version=None,
                source=self.source,
                error=f"parse failed: {exc}",
                final_url=str(resp.url),
                duration_ms=(time.perf_counter() - t0) * 1000,
            )
        regex = re.compile(site.version_regex or _DEFAULT_REGEX)
        for node in tree.css(css):
            text = node.text(strip=True) or ""
            version = _parse_version(text, regex)
            if version is not None:
                return ResolvedVersion(
                    version=version,
                    source=self.source,
                    candidates=(version,),
                    final_url=str(resp.url),
                    duration_ms=(time.perf_counter() - t0) * 1000,
                )
        return ResolvedVersion(
            version=None,
            source=self.source,
            error="no element matched the selector and regex",
            final_url=str(resp.url),
            duration_ms=(time.perf_counter() - t0) * 1000,
        )


__all__ = ["SelectorVersionResolver", "_parse_version"]
