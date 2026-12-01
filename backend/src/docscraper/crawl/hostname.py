"""Hostname derivation module for root folder naming.

Computes a deterministic root folder name derived strictly from the seed URL hostname.
Rules:
1. Ignore protocol (https://, http://).
2. Ignore 'www.' prefix when present.
3. Exclude public suffix / TLD (.org, .com, .dev, .sh, .co.uk, etc.).
4. Retain all remaining hostname components and join them with hyphens.

Examples:
- https://nextjs.org/docs -> 'nextjs'
- https://www.nextjs.org/docs -> 'nextjs'
- https://docs.nextjs.com -> 'docs-nextjs'
- nextjs.org/docs -> 'nextjs'
- https://docs.astral.sh/uv/ -> 'docs-astral'
"""

from __future__ import annotations

import re
from urllib.parse import urlsplit

# Common multi-part / compound TLDs
_KNOWN_MULTI_TLDS = frozenset(
    {
        "co.uk",
        "gov.uk",
        "org.uk",
        "ac.uk",
        "com.ar",
        "gov.ar",
        "edu.ar",
        "com.br",
        "com.mx",
        "co.jp",
        "com.au",
        "net.au",
        "org.au",
        "co.nz",
        "co.za",
    }
)


def derive_root_folder_name(seed_url: str) -> str:
    """Derive root folder name from seed URL hostname strictly following the rules."""
    cleaned = seed_url.strip()
    if not cleaned:
        return "root"

    # Add default scheme if missing
    if "://" not in cleaned:
        cleaned = "https://" + cleaned

    parsed = urlsplit(cleaned)
    raw_host = (parsed.hostname or parsed.netloc.split(":")[0]).lower().strip()

    # Strip port if present
    if ":" in raw_host:
        raw_host = raw_host.split(":")[0]

    # Ignore www. prefix
    if raw_host.startswith("www."):
        raw_host = raw_host[4:]

    if not raw_host:
        return "root"

    parts = [p for p in raw_host.split(".") if p]
    if len(parts) <= 1:
        # e.g. localhost
        return re.sub(r"[^a-zA-Z0-9_-]", "-", raw_host) or "root"

    # Check for known multi-part TLD (e.g. co.uk, com.ar)
    if len(parts) >= 3 and f"{parts[-2]}.{parts[-1]}" in _KNOWN_MULTI_TLDS:
        remaining = parts[:-2]
    else:
        remaining = parts[:-1]

    name = "-".join(remaining) if remaining else parts[0]
    # Sanitize characters for filesystem
    sanitized = re.sub(r"[^a-zA-Z0-9_-]", "-", name).strip("-_")
    return sanitized or "root"


__all__ = ["derive_root_folder_name"]
