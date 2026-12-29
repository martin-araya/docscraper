"""Inline walker used by block emitters to render the children of
``<p>``, ``<h*>``, ``<li>``, ``<a>``, etc. as inline Markdown.
"""

from __future__ import annotations

import re
from typing import Any

from docscraper.convert.state import ConvertState

_INLINE_TAG_DISPATCH: dict[str, str] = {
    "strong": "strong",
    "b": "strong",
    "em": "em",
    "i": "em",
    "code": "code",
    "a": "a",
    "img": "img",
    "br": "br",
    "sub": "sub",
    "sup": "sup",
    "span": "span",
    "mark": "mark",
    "kbd": "kbd",
    "small": "small",
    "del": "del",
    "s": "del",
    "u": "u",
}

_TAG_STRIP: frozenset[str] = frozenset(
    {
        "script",
        "style",
        "noscript",
        "template",
        "iframe",
    }
)

# Characters that need escaping when they appear in plain text.
_ESCAPE_RE = re.compile(r"([\\`*_{}\[\]<>])")


def render_inline(node: Any, state: ConvertState) -> str:
    """Render ``node`` (a Node or text) and its inline descendants as Markdown.

    The result is a single string, **without** trailing newlines. Used by
    block emitters to produce the body of a paragraph, heading, list item,
    etc.
    """
    parts: list[str] = []

    def visit(n: Any) -> None:
        if n is None:
            return
        # raw text nodes (lexbor exposes them as is_text_node==True)
        if getattr(n, "is_text_node", False):
            txt = n.text() if hasattr(n, "text") else ""
            parts.append(_escape(txt or ""))
            return
        if not hasattr(n, "tag"):
            return
        tag = (n.tag or "").lower()
        if tag in _TAG_STRIP:
            return
        if tag == "br":
            parts.append("  \n")
            return
        if tag == "img":
            parts.append(_render_img(n, state))
            return
        if tag == "a":
            parts.append(_render_a(n, state))
            return
        if tag in {"strong", "b"}:
            inner = render_children(n, state)
            if inner:
                parts.append(f"**{inner}**")
            return
        if tag in {"em", "i"}:
            inner = render_children(n, state)
            if inner:
                parts.append(f"*{inner}*")
            return
        if tag == "code":
            parts.append(_render_code_inline(n))
            return
        if tag == "sub":
            inner = render_children(n, state)
            parts.append(f"~{inner}~" if inner else "")
            return
        if tag == "sup":
            # Footnote reference: <sup id="fnref-N"><a href="#fn-N">N</a></sup>
            attrs = getattr(n, "attributes", None) or {}
            sup_id = attrs.get("id")
            if isinstance(sup_id, str) and sup_id.startswith("fnref-"):
                label = sup_id[len("fnref-") :]
                parts.append(f"[^{label}]")
                return
            inner = render_children(n, state)
            parts.append(f"^{inner}^" if inner else "")
            return
        if tag == "del" or tag == "s":
            inner = render_children(n, state)
            parts.append(f"~~{inner}~~" if inner else "")
            return
        if tag == "u":
            inner = render_children(n, state)
            parts.append(inner)
            return
        if tag == "mark":
            inner = render_children(n, state)
            parts.append(f"=={inner}==" if inner else "")
            return
        if tag == "kbd":
            inner = render_children(n, state)
            parts.append(f"`{inner}`" if inner else "")
            return
        if tag == "small":
            inner = render_children(n, state)
            parts.append(inner)
            return
        if tag == "span":
            # Pass through — used by some doc themes for inline styling.
            for child in iter_with_text(n):
                visit(child)
            return
        # Default: walk children and concatenate text.
        for child in iter_with_text(n):
            visit(child)

    visit(node)
    return _normalize_inline("".join(parts))


def render_children(node: Any, state: ConvertState) -> str:
    """Render only the inline children of ``node`` (skip the node's tag)."""
    parts: list[str] = []

    def visit(n: Any) -> None:
        if n is None:
            return
        if getattr(n, "is_text_node", False):
            txt = n.text() if hasattr(n, "text") else ""
            parts.append(_escape(txt or ""))
            return
        if not hasattr(n, "tag"):
            return
        tag = (n.tag or "").lower()
        if tag in _TAG_STRIP:
            return
        if tag == "br":
            parts.append("  \n")
            return
        if tag == "img":
            parts.append(_render_img(n, state))
            return
        if tag == "a":
            parts.append(_render_a(n, state))
            return
        if tag in {"strong", "b"}:
            inner = render_children(n, state)
            if inner:
                parts.append(f"**{inner}**")
            return
        if tag in {"em", "i"}:
            inner = render_children(n, state)
            if inner:
                parts.append(f"*{inner}*")
            return
        if tag == "code":
            parts.append(_render_code_inline(n))
            return
        if tag == "sub":
            inner = render_children(n, state)
            parts.append(f"~{inner}~" if inner else "")
            return
        if tag == "sup":
            inner = render_children(n, state)
            parts.append(f"^{inner}^" if inner else "")
            return
        if tag == "del" or tag == "s":
            inner = render_children(n, state)
            parts.append(f"~~{inner}~~" if inner else "")
            return
        if tag == "mark":
            inner = render_children(n, state)
            parts.append(f"=={inner}==" if inner else "")
            return
        if tag == "kbd":
            inner = render_children(n, state)
            parts.append(f"`{inner}`" if inner else "")
            return
        # Default: recurse into children.
        for child in iter_with_text(n):
            visit(child)

    for child in iter_with_text(node):
        visit(child)
    return _normalize_inline("".join(parts))


def iter_with_text(node: Any) -> Any:
    """Iterate the direct children of ``node`` in document order, including text nodes.

    Lexbor's ``iter()`` only yields element children, so we use
    ``first_child`` / ``next`` to walk the sibling chain and surface
    text nodes too.
    """
    if node is None:
        return
    c = getattr(node, "first_child", None)
    while c is not None:
        yield c
        c = getattr(c, "next", None)


def _escape(text: str) -> str:
    if not text:
        return ""
    # Normalize whitespace runs to single spaces in plain text.
    return _ESCAPE_RE.sub(r"\\\1", text)


def _normalize_inline(text: str) -> str:
    """Trim and collapse newlines that come from <br>."""
    if not text:
        return ""
    # <br> produces "  \n"; the trailing newline should not leak out of
    # the inline render. We keep the "two-space line break" semantic
    # because callers wrap the result with their own newlines.
    return text


def _render_a(node: Any, state: ConvertState) -> str:
    href = node.attributes.get("href") if hasattr(node, "attributes") else None
    inner = render_children(node, state)
    if href is None:
        return inner
    href = str(href).strip()
    if not href:
        return inner
    if href.startswith("#"):
        if not inner.strip():
            return ""
        # Internal anchor — resolve via the state's anchor map so the
        # link points at the canonical id.
        raw = href[1:]
        # If we have already seen this id, use the canonical mapping.
        canonical = state.anchor_map.get(raw, raw)
        # Register the lookup as an anchor reference (does NOT create a
        # duplicate anchor — only counts it for stats).
        if raw not in state.anchor_seen:
            state.anchor_seen[raw] = 0
        return f"[{inner}](#{canonical})"
    return f"[{inner}]({href})"


def _render_img(node: Any, state: ConvertState) -> str:
    attrs = node.attributes if hasattr(node, "attributes") else {}
    src = (attrs.get("src") or "").strip()
    alt = (attrs.get("alt") or "").strip()
    title = (attrs.get("title") or "").strip()
    if not src:
        return ""
    if src.startswith("data:") and not state.ctx.keep_data_urls:
        return f"![{alt or 'image'}]()"
    out = f'![{alt}]({src} "{title}")' if title else f"![{alt}]({src})"
    state.images += 1
    return out


def _render_code_inline(node: Any) -> str:
    raw = node.text() if hasattr(node, "text") else ""
    if raw is None:
        raw = ""
    # Collapse internal newlines; <code> is inline.
    raw = raw.replace("\n", " ").strip()
    if not raw:
        return ""
    if "`" in raw:
        return f"`` {raw} ``"
    return f"`{raw}`"


__all__ = ["render_inline"]
