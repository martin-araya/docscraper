"""Pages that only exist to send the browser somewhere else."""

from __future__ import annotations

import re

from selectolax.lexbor import LexborHTMLParser

_META = re.compile(
    r'<meta[^>]+http-equiv=["\']refresh["\'][^>]+content=["\'][^;]*;\s*url=([^"\']+)["\']',
    re.IGNORECASE,
)
_SCRIPT = re.compile(
    r'(?:location\.replace|window\.location(?:\.href)?\s*=)\s*\(?["\']([^"\']+)["\']'
)
_MAX_STUB_TEXT = 200


def client_side_redirect(html: str) -> str | None:
    """Target of a page that redirects with a meta tag or a script.

    Ordinary pages mention ``window.location`` too, in a script or in a
    code sample, so a page with real text is never taken for a redirect.
    """
    match = _META.search(html) or _SCRIPT.search(html)
    if match is None:
        return None
    tree = LexborHTMLParser(html)
    for node in tree.css("script, style, noscript, template"):
        node.decompose()
    text = tree.body.text() if tree.body is not None else ""
    if len(" ".join(text.split())) > _MAX_STUB_TEXT:
        return None
    return match[1].strip()


__all__ = ["client_side_redirect"]
