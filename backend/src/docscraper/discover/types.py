"""Data types for the URL discovery subsystem.

This module is part of the ``discover`` package and depends only on the
standard library. No third-party imports.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class DiscoveredUrl:
    """One URL emitted by a :class:`Discoverer`.

    ``sources`` is an ordered tuple of discoverer names that found the
    same URL. ``lastmod`` and ``priority`` come from ``<lastmod>`` /
    ``<priority>`` sitemap tags when present; otherwise ``None``.
    """

    url: str
    sources: tuple[str, ...]
    lastmod: str | None = None
    priority: float | None = None

    def with_source(self, name: str) -> DiscoveredUrl:
        """Return a new instance with ``name`` appended to ``sources``."""
        if name in self.sources:
            return self
        return DiscoveredUrl(
            url=self.url,
            sources=(*self.sources, name),
            lastmod=self.lastmod,
            priority=self.priority,
        )


@dataclass
class DiscovererResult:
    """Result of one discoverer (or of the whole pipeline)."""

    urls: dict[str, DiscoveredUrl] = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def add(self, url: DiscoveredUrl) -> None:
        """Add or merge a :class:`DiscoveredUrl` into the result."""
        existing = self.urls.get(url.url)
        if existing is None:
            self.urls[url.url] = url
            return
        self.urls[url.url] = existing.with_source(url.sources[0])

    def merge(self, other: DiscovererResult) -> None:
        """Merge ``other`` into this result (in place)."""
        for url, du in other.urls.items():
            existing = self.urls.get(url)
            if existing is None:
                self.urls[url] = du
            else:
                merged_sources = tuple(dict.fromkeys((*existing.sources, *du.sources)))
                self.urls[url] = DiscoveredUrl(
                    url=url,
                    sources=merged_sources,
                    lastmod=existing.lastmod or du.lastmod,
                    priority=(existing.priority if existing.priority is not None else du.priority),
                )
        self.errors.extend(other.errors)
        self.warnings.extend(other.warnings)


__all__ = ["DiscoveredUrl", "DiscovererResult"]
