"""Tree walker that dispatches HTML nodes to emitters (Phase 10).

The walker is the heart of the conversion: it walks the lexbor tree in
document order and calls the appropriate handler from
:mod:`docscraper.convert.emitters` based on the tag name.

The walker does not visit ``<head>`` content (style/script/meta) — those
are stripped at parse time and are not interesting for Markdown.
"""

from __future__ import annotations

from typing import Any

from docscraper.convert import emitters as E
from docscraper.convert.inline import render_inline
from docscraper.convert.state import ConvertState

# Tags that are stripped wholesale.
_STRIP_TAGS: frozenset[str] = frozenset(
    {
        "head",
        "script",
        "style",
        "noscript",
        "template",
        "iframe",
    }
)

# Tags whose content is ignored for footnotes (handled inline).
_SKIP_INLINE: frozenset[str] = frozenset(
    {
        "head",
        "title",
        "meta",
        "link",
        "script",
        "style",
        "noscript",
    }
)


def walk(node: Any, state: ConvertState) -> None:
    """Walk ``node`` recursively, dispatching to emitters."""
    if node is None:
        return
    if getattr(node, "is_text_node", False):
        text = node.text() if hasattr(node, "text") else ""
        if text:
            _emit_text(state, text)
        return
    if not hasattr(node, "tag"):
        return
    tag = (node.tag or "").lower()
    if tag in _STRIP_TAGS:
        return
    if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
        E.handle_heading(node, state)
        return
    if tag == "p":
        E.handle_paragraph(node, state)
        return
    if tag == "pre":
        E.handle_pre(node, state)
        return
    if tag == "hr":
        E.handle_hr(node, state)
        return
    if tag == "blockquote":
        E.handle_blockquote(node, state)
        return
    if tag == "ul":
        E.handle_ul(node, state)
        return
    if tag == "ol":
        E.handle_ol(node, state)
        return
    if tag == "li":
        # Footnote definition: <li id="fn-N">…</li>
        attrs = getattr(node, "attributes", None) or {}
        li_id = attrs.get("id")
        if isinstance(li_id, str) and li_id.startswith("fn-") and not li_id.startswith("fnref-"):
            E.handle_footnote_def(node, state, label=li_id[len("fn-") :])
            return
        E.handle_li(node, state)
        return
    if tag == "table":
        E.handle_table(node, state)
        return
    if tag == "details":
        E.handle_details(node, state)
        return
    if tag == "div" or "-" in tag:
        E.handle_div(node, state)
        return
    if tag == "section" or tag == "article":
        E.handle_section(node, state)
        return
    if tag == "aside":
        E.handle_aside(node, state)
        return
    if tag == "figure":
        _handle_figure(node, state)
        return
    if tag == "figcaption":
        _handle_figcaption(node, state)
        return
    if tag == "img":
        _emit_text(state, render_inline(node, state))
        return
    if tag == "a":
        _emit_text(state, render_inline(node, state))
        return
    if tag in {
        "code",
        "strong",
        "em",
        "b",
        "i",
        "sub",
        "sup",
        "del",
        "s",
        "u",
        "span",
        "mark",
        "kbd",
        "small",
        "br",
    }:
        _emit_text(state, render_inline(node, state))
        return
    # Default: walk element children (skip text nodes; those are not block
    # elements).
    if hasattr(node, "iter"):
        for child in node.iter():
            if child is node:
                continue
            walk(child, state)


def _text(node: Any) -> str:
    if hasattr(node, "text"):
        try:
            return node.text() or ""
        except Exception:  # pragma: no cover - defensive
            return ""
    return str(node)


def _emit_text(state: ConvertState, text: str) -> None:
    if not text:
        return
    if state.in_pre:
        # Not used: <pre> is handled by handle_pre directly.
        return
    # If we are inside a list, accumulate inline; else emit as a line.
    if state.stack and state.stack[-1].kind in {"ul", "ol"}:
        state.inline_buf.append(text)
    else:
        if text.strip():
            state.lines.append(text)


def _handle_figure(node: Any, state: ConvertState) -> None:
    from docscraper.convert.walker import walk as _walk

    # A figure often wraps an image + caption. We render the children
    # in order; <figcaption> becomes an italic line.
    state.flush_inline()
    state.emit_blank()
    if hasattr(node, "iter"):
        for child in node.iter():
            if child is node:
                continue
            tag = (getattr(child, "tag", "") or "").lower()
            if tag == "img":
                state.emit_line(render_inline(child, state))
            else:
                _walk(child, state)


def _handle_figcaption(node: Any, state: ConvertState) -> None:
    text = render_inline(node, state).strip()
    if not text:
        return
    state.flush_inline()
    state.emit_line(f"*{text}*")


__all__ = ["walk"]
