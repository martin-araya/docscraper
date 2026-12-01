"""Result type for the version resolution subsystem.

This module is part of the ``versions`` package and depends only on
the standard library.
"""

from __future__ import annotations

from dataclasses import dataclass

from docscraper.core.models import VersionSource


@dataclass(frozen=True)
class ResolvedVersion:
    """The output of a :class:`docscraper.versions.base.VersionResolver`.

    ``version`` is the resolved string (``"19.0"``, ``"2.5.0"`` etc.) or
    ``None`` if the resolver could not find a version. ``candidates`` is a
    tuple of all matches found in source order; in Phase 8 it always has
    one element, but the field is prepared for the multi-version case
    (Phase 9/31).
    """

    version: str | None
    source: VersionSource
    candidates: tuple[str, ...] = ()
    final_url: str | None = None
    duration_ms: float = 0.0
    error: str | None = None

    @property
    def ok(self) -> bool:
        return self.version is not None and self.error is None


__all__ = ["ResolvedVersion"]
