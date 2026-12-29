"""Code block detection and noise stripping (Phase 10).

NOTE: this module is part of the conversion hot path and intentionally
returns primitive Python objects — no Pydantic models, no dataclasses —
so the inner loop allocates as little as possible.


The strategy is:

1. Detect the language from a fixed set of class patterns (language-x,
   lang-x, highlight-source-x, data-language, data-highlight-language).
2. If none match, return ``(lang=None)`` and the caller marks the block
   as unfenced (used by the bench ratio).
3. Strip line-number spans (``<span class="line-number">``,
   ``<span class="ln">``) and copy buttons (``<button>`` and any element
   with a class containing "copy" or "clipboard") before extracting the
   raw text.
4. If the code lives in ``<ol class="linenums">…<li>…</li>…</ol>`` the
   numbers come from the <li> themselves, not from text. We then join
   the <li> contents with newlines and drop any leading numeric prefix.
"""

from __future__ import annotations

import contextlib
import re
from typing import Any

from docscraper.convert.language import KNOWN_LANGUAGES, is_known_language

# Order matters: more specific patterns first.
_LANG_CLASS_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"language-([A-Za-z0-9_+\-]+)"),
    re.compile(r"lang-([A-Za-z0-9_+\-]+)"),
    re.compile(r"highlight-source-([A-Za-z0-9_+\-]+)"),
    re.compile(r"highlight-([A-Za-z0-9_+\-]+)"),
    re.compile(r"source-([A-Za-z0-9_+\-]+)"),  # rustdoc ``source-rust``
    re.compile(r"brush:\s*([A-Za-z0-9_+\-]+)"),
    re.compile(r"data-language=[\"']([A-Za-z0-9_+\-]+)[\"']"),
    re.compile(r"data-highlight-language=[\"']([A-Za-z0-9_+\-]+)[\"']"),
    re.compile(r"(?:^|\s)sp-([A-Za-z0-9_+\-]+)"),
)

# Suffix used for copy buttons and line-number markers.
_NOISE_CLASS_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"line[-_]?number", re.IGNORECASE),
    re.compile(r"(^|\s)ln(\s|$)", re.IGNORECASE),
    re.compile(r"linenums", re.IGNORECASE),
    re.compile(r"copy[-_]?(button|btn|to)?[-_]?clipboard", re.IGNORECASE),
    re.compile(r"\bclipboard\b", re.IGNORECASE),
    re.compile(r"\bcopy\b", re.IGNORECASE),
)

_TAG_NOISE: frozenset[str] = frozenset({"button"})

# Match a leading "   1 " line-number prefix that some doc themes use.
_LEADING_NUM_RE = re.compile(r"^\s*\d+\s+")

# Some themes (rustdoc, hugo) nest the code inside an ordered list whose
# items are the lines. We detect that by looking for a <ol> with class
# containing "linenums" or "line-numbers" directly under <pre>.
_OL_LINENUMS_RE = re.compile(r"linenums|line[-_]?numbers", re.IGNORECASE)


def detect_language(node: Any) -> str | None:
    """Return a known language identifier or ``None``.

    ``node`` may be the ``<pre>`` itself, its inner ``<code>``, or the
    root of a tab panel. We walk the class and data-* attributes of the
    chain.
    """
    for candidate in _iter_language_candidates(node):
        if candidate in KNOWN_LANGUAGES:
            return candidate if candidate else None
        if is_known_language(candidate):
            return candidate
    return None


def _iter_language_candidates(node: Any) -> list[str]:
    """Walk the node, its inner <code>, and its ancestors for language hints."""
    out: list[str] = []
    seen: set[int] = set()

    def scan(n: Any) -> None:
        if n is None or id(n) in seen:
            return
        seen.add(id(n))
        attrs = getattr(n, "attributes", None) or {}
        if isinstance(attrs, dict):
            cls = attrs.get("class")
            if isinstance(cls, str) and cls:
                for pat in _LANG_CLASS_PATTERNS:
                    m = pat.search(cls)
                    if m:
                        out.append(m.group(1).lower())
            for k, v in attrs.items():
                if k in {"data-language", "data-highlight-language", "data-lang"} and v:
                    out.append(str(v).lower())

    scan(node)
    # Lexbor's <code> child carries the language class for the common case.
    if hasattr(node, "css_first"):
        inner = node.css_first("code")
        scan(inner)
    # Walk ancestors in case the wrapper <pre>/<div> holds the class.
    cur = getattr(node, "parent", None)
    while cur is not None and id(cur) not in seen:
        scan(cur)
        cur = getattr(cur, "parent", None)
    return out


def extract_code_text(pre_node: Any) -> tuple[list[str], str | None]:
    """Return ``(lines, language_or_None)`` for a ``<pre>`` element.

    The returned lines have:

    * line numbers stripped (both as spans and as <ol>/<li> structures),
    * copy buttons / clipboard spans removed,
    * trailing whitespace per line trimmed.
    """
    lang = detect_language(pre_node)

    # Detect <ol class="linenums"> with <li> children BEFORE stripping noise
    # because the noise selector for "linenums" would otherwise decompose
    # the <ol> and lose the line content.
    ol_lines: list[str] | None = None
    if hasattr(pre_node, "css_first"):
        ol = pre_node.css_first("ol")
        if (
            ol is not None
            and ol.attributes.get("class")
            and _OL_LINENUMS_RE.search(str(ol.attributes.get("class", "")))
        ):
            li_text = [li.text() or "" for li in ol.css("li")]
            if any(t.strip() for t in li_text):
                ol_lines = li_text

    # Case 1: <pre><code class="…">…</code></pre>
    code_node = None
    if hasattr(pre_node, "css_first"):
        code_node = pre_node.css_first("code")
    container = code_node if code_node is not None else pre_node
    _strip_noise(container)

    # Detect CodeMirror/Sandpack lines inside container
    cm_lines = container.css("div.cm-line") if hasattr(container, "css") else []
    if not cm_lines and hasattr(pre_node, "css"):
        cm_lines = pre_node.css("div.cm-line")

    if cm_lines:
        lines = [cml.text() or "" for cml in cm_lines]
    else:
        raw = container.text() or ""
        lines = raw.splitlines()

    if ol_lines is not None:
        lines = ol_lines

    cleaned = [_strip_leading_num(line).rstrip() for line in lines]
    # Remove fully empty leading/trailing lines for cleanliness.
    while cleaned and not cleaned[0].strip():
        cleaned.pop(0)
    while cleaned and not cleaned[-1].strip():
        cleaned.pop()
    if lang is None:
        from docscraper.convert.mintlify import infer_language_from_content

        lang = infer_language_from_content(cleaned)
    return cleaned, lang


def _strip_noise(node: Any) -> None:
    """Decompose every descendant that matches the noise patterns."""
    for selector in _NOISE_SELECTORS:
        if not selector:
            continue
        for el in node.css(selector):
            with contextlib.suppress(Exception):
                el.decompose()
    for el in node.css("button"):
        with contextlib.suppress(Exception):
            el.decompose()


_NOISE_SELECTORS: tuple[str, ...] = (
    '[class*="line-number"]',
    '[class*="linenums"]',
    '[class*="line-numbers"]',
    '[class*="copy-button"]',
    '[class*="copy-btn"]',
    '[class*="clipboard"]',
    '[class*="copy-to-clipboard"]',
)


def _strip_leading_num(line: str) -> str:
    return _LEADING_NUM_RE.sub("", line, count=1)


__all__ = ["detect_language", "extract_code_text"]
