"""Pure CORS helpers safe to import from ``core`` (Phase 38).

This module deliberately depends **only** on the standard library so
that :mod:`docscraper.core.config` can call ``normalize_origin``
from a ``model_validator`` without violating the Fase 2 contract
that ``core/`` does not import Robyn, httpx, selectolax, etc.

Response / header construction lives in :mod:`docscraper.api.cors`
because it returns Robyn ``Response`` objects.
"""

from __future__ import annotations

from urllib.parse import urlsplit


def normalize_origin(origin: str | None) -> str | None:
    """Return the canonical form of ``origin`` or ``None`` if invalid.

    Canonical form: ``scheme://host[:port]`` (no trailing slash, no
    path, lowercased scheme and host). ``None`` or empty strings
    return ``None``; values that don't parse as an absolute URL with
    a scheme + host also return ``None``.
    """
    if origin is None:
        return None
    if not isinstance(origin, str):
        return None
    raw = origin.strip()
    if not raw:
        return None
    if raw.endswith("/"):
        raw = raw[:-1]
    try:
        parts = urlsplit(raw)
    except ValueError:
        return None
    if not parts.scheme or not parts.netloc:
        return None
    scheme = parts.scheme.lower()
    host = parts.netloc
    # ``urlsplit`` puts ``userinfo@`` in ``netloc``; strip it.
    if "@" in host:
        host = host.rsplit("@", 1)[1]
    port: int | None = None
    if host.startswith("["):
        # IPv6 literal: ``[::1]:8080``.
        end = host.find("]")
        if end == -1:
            return None
        bare_host = host[: end + 1]
        tail = host[end + 1 :]
        if tail and tail.startswith(":"):
            try:
                port = int(tail[1:])
            except ValueError:
                return None
        host = bare_host.lower()
    elif ":" in host:
        bare_host, _, port_str = host.rpartition(":")
        try:
            port = int(port_str)
        except ValueError:
            return None
        host = bare_host.lower()
    else:
        host = host.lower()
    if port is not None and (
        (scheme == "http" and port == 80) or (scheme == "https" and port == 443)
    ):
        port = None
    if port is None:
        return f"{scheme}://{host}"
    return f"{scheme}://{host}:{port}"


__all__ = ["normalize_origin"]
