"""Scope filtering and relative path extraction for documentation crawling.

Ensures discovered URLs belong strictly to the seed URL's domain and path scope,
respecting segment boundaries (e.g. '/docs' matches '/docs/app', but rejects '/docs-old').
"""

from __future__ import annotations

import re
from urllib.parse import urlsplit

from docscraper.discover.normalize import normalize_url


def _normalize_seed_url(seed_url: str) -> str:
    """Normalize seed URL by adding https:// if missing and canonicalizing."""
    cleaned = seed_url.strip()
    if "://" not in cleaned:
        cleaned = "https://" + cleaned
    return normalize_url(cleaned)


ANGULAR_DOC_PREFIXES = (
    "/overview",
    "/guide",
    "/api",
    "/tutorials",
    "/reference",
    "/tools",
    "/best-practices",
    "/extended-diagnostics",
    "/ecosystem",
    "/errors",
)

# Mintlify on OpenRouter splits "API Reference" in the UI across two URL trees:
# guides (overview, auth, …) under /docs/api_reference/… and generated OpenAPI
# endpoint pages under /docs/api/api-reference/….
OPENROUTER_API_REF_GUIDE_PREFIX = "/docs/api_reference"
OPENROUTER_OPENAPI_DOC_PREFIX = "/docs/api/api-reference"


def _openrouter_api_reference_seed(seed_path: str) -> bool:
    norm = seed_path.rstrip("/")
    return norm == OPENROUTER_API_REF_GUIDE_PREFIX or norm.startswith(
        OPENROUTER_API_REF_GUIDE_PREFIX + "/"
    )


def _openrouter_openapi_doc_path(url_path: str) -> bool:
    norm = url_path.rstrip("/")
    return norm == OPENROUTER_OPENAPI_DOC_PREFIX or norm.startswith(
        OPENROUTER_OPENAPI_DOC_PREFIX + "/"
    )


def _strip_doc_extension(rel: str) -> str:
    rel = re.sub(r"\.(?:html?|php|asp|jsp)$", "", rel, flags=re.IGNORECASE)
    parts = [p.strip() for p in rel.split("/") if p.strip()]
    return "/".join(parts)


def is_url_in_seed_scope(url: str, seed_url: str) -> bool:
    """Check if candidate URL belongs strictly to the seed URL scope.

    Rules:
    - Same hostname (ignoring 'www.' prefix).
    - URL path equals seed path, or starts with 'seed_path/' (segment boundary).
    - Does NOT match substring prefixes like '/docs-old' when seed is '/docs'.
    - On angular.dev, recognises top-level doc sections when seed is '/overview' or root.
    """
    if not url or not seed_url:
        return False

    norm_seed = _normalize_seed_url(seed_url)
    norm_url = normalize_url(url if "://" in url else "https://" + url)

    s = urlsplit(norm_seed)
    u = urlsplit(norm_url)

    s_host = (s.hostname or "").lower()
    if s_host.startswith("www."):
        s_host = s_host[4:]
    u_host = (u.hostname or "").lower()
    if u_host.startswith("www."):
        u_host = u_host[4:]

    if s_host != u_host:
        return False

    seed_path = s.path.rstrip("/")
    url_path = u.path.rstrip("/")

    # On angular.dev, documentation sections are top-level siblings:
    # /overview, /guide, /api, /tutorials, /reference, /tools, etc.
    if s_host == "angular.dev" and seed_path in ("/overview", ""):
        return url_path == "" or any(
            url_path == p or url_path.startswith(p + "/") for p in ANGULAR_DOC_PREFIXES
        )

    if s_host == "openrouter.ai" and _openrouter_api_reference_seed(seed_path):
        if _openrouter_openapi_doc_path(url_path):
            return True

    if not seed_path:
        # Seed is at domain root (e.g. https://nextjs.org or /)
        return True

    return url_path == seed_path or url_path.startswith(seed_path + "/")


def get_relative_path(url: str, seed_url: str) -> str | None:
    """Extract path relative to the seed path, stripped of document extensions (.html, .htm).

    Returns:
    - "" for the seed URL itself (root)
    - "app/getting-started" for "https://nextjs.org/docs/app/getting-started"
    - None if URL is out of scope
    """
    if not is_url_in_seed_scope(url, seed_url):
        return None

    norm_seed = _normalize_seed_url(seed_url)
    norm_url = normalize_url(url if "://" in url else "https://" + url)

    s = urlsplit(norm_seed)
    u = urlsplit(norm_url)

    s_host = (s.hostname or "").lower()
    if s_host.startswith("www."):
        s_host = s_host[4:]

    seed_path = s.path.rstrip("/")
    url_path = u.path.rstrip("/")

    if s_host == "angular.dev" and seed_path in ("/overview", ""):
        return _strip_doc_extension(url_path.lstrip("/"))

    if s_host == "openrouter.ai" and _openrouter_api_reference_seed(seed_path):
        if _openrouter_openapi_doc_path(url_path):
            return _strip_doc_extension(url_path[len("/docs/") :])

    if url_path == seed_path:
        return ""

    if seed_path and url_path.startswith(seed_path + "/"):
        rel = url_path[len(seed_path) + 1 :]
    else:
        rel = url_path.lstrip("/")

    return _strip_doc_extension(rel)


__all__ = ["is_url_in_seed_scope", "get_relative_path"]
