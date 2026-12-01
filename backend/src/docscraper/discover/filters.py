"""Apply regex include/exclude filters to a set of discovered URLs."""

from __future__ import annotations

import re
from collections.abc import Sequence
from typing import Any

from docscraper.discover.types import DiscoveredUrl


def _compile_all(patterns: Sequence[str]) -> list[re.Pattern[str]]:
    return [re.compile(p) for p in patterns]


def apply_filters(
    urls: dict[str, DiscoveredUrl],
    include: Sequence[str] = (),
    exclude: Sequence[str] = (),
) -> dict[str, DiscoveredUrl]:
    """Return a filtered copy of ``urls``.

    - If ``include`` is non-empty, only URLs that match at least one
      pattern are kept.
    - If ``exclude`` is non-empty, URLs that match any pattern are dropped.

    Patterns are Python regex applied to the full URL string.
    """
    if not include and not exclude:
        return dict(urls)
    inc = _compile_all(include) if include else None
    exc = _compile_all(exclude) if exclude else None
    out: dict[str, Any] = {}
    for u, du in urls.items():
        if inc is not None and not any(p.search(u) for p in inc):
            continue
        if exc is not None and any(p.search(u) for p in exc):
            continue
        out[u] = du
    return out


__all__ = ["apply_filters"]
