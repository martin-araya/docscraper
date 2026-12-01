"""URL normalization and scope checks.

This module is part of the ``discover`` package and depends only on the
standard library.
"""

from __future__ import annotations

from urllib.parse import urldefrag, urljoin, urlsplit, urlunsplit


def normalize_url(url: str, base: str | None = None) -> str:
    """Return a canonical form of ``url``.

    Rules:

    * If ``base`` is provided, ``url`` is resolved against it first.
    * The fragment (``#...``) is dropped.
    * Scheme and netloc are lowercased.
    * The path keeps its case (URLs are case-sensitive in their path).
    * A trailing ``/`` is removed from the path unless the path is
      just ``/``.
    * The query string is preserved as-is.
    """
    if base:
        url = urljoin(base, url)
    url, _frag = urldefrag(url)
    parts = urlsplit(url)
    scheme = parts.scheme.lower()
    netloc = parts.netloc.lower()
    path = parts.path
    if path != "/" and path.endswith("/"):
        path = path[:-1]
    return urlunsplit((scheme, netloc, path, parts.query, ""))


def is_in_scope(url: str, scope: str) -> bool:
    """Return True if ``url`` is under ``scope``.

    Both URLs must have the same scheme and netloc. The path of
    ``url`` must equal the scope's path or start with ``scope.path + "/"``.
    """
    u = urlsplit(url)
    s = urlsplit(scope)
    if (u.scheme, u.netloc) != (s.scheme, s.netloc):
        return False
    if u.path == s.path:
        return True
    base = s.path.rstrip("/")
    return u.path == base or u.path.startswith(base + "/")


__all__ = ["normalize_url", "is_in_scope"]
