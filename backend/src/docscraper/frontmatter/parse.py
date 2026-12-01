"""Parse the frontmatter block from a Markdown file (Phase 24).

The frontmatter is the ``---\\n{yaml}\\n---\\n`` block at the very
top of a Markdown file produced by :mod:`docscraper.frontmatter.render`.
This module is the read-side counterpart of that renderer.

Example
-------
::

    >>> text = "---\\ntitle: Hello\\n---\\n# Body\\n"
    >>> parse_frontmatter(text)
    ({'title': 'Hello'}, '# Body\\n')
"""

from __future__ import annotations

import re
from typing import Any

import yaml

_FRONTMATTER_RE = re.compile(r"\A---[ \t]*\n(?P<yaml>.*?)\n---[ \t]*\n?", re.DOTALL)


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    """Return ``(frontmatter_dict, body)`` from a Markdown ``text``.

    If the text does not start with a frontmatter block, returns
    ``({}, text)``. The parser never raises; malformed YAML yields
    ``{}`` so the endpoint never returns 500 for a slightly
    corrupted file.
    """
    match = _FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    raw_yaml = match.group("yaml")
    body = text[match.end() :]
    try:
        parsed = yaml.safe_load(raw_yaml) or {}
        if not isinstance(parsed, dict):
            return {}, text
        return parsed, body
    except yaml.YAMLError:
        return {}, text


__all__ = ["parse_frontmatter"]
