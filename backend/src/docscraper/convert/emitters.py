"""Block-level HTML emitters for the conversion walker (Phase 10).

Each emitter receives the lexbor ``Node`` and the :class:`ConvertState`
and is responsible for emitting the corresponding Markdown into the
state. Emitters that need the inline renderer import
:func:`docscraper.convert.inline.render_inline` lazily to avoid a
circular import.
"""

from __future__ import annotations

import re
from typing import Any

from docscraper.convert.code import extract_code_text
from docscraper.convert.state import BlockFrame, ConvertState

# Regex helpers
_HEADING_RE = re.compile(r"^h[1-6]$")
_ANCHOR_WITH_ID_RE = re.compile(r"<a[^>]*\bid=[\"']([^\"']+)[\"'][^>]*>")
_FOOTREF_RE = re.compile(
    r"<sup[^>]*\bid=['\"]fnref-([\w-]+)['\"][^>]*>"
    r".*?<a[^>]*\bhref=['\"]#fn-\1['\"][^>]*>([\d\w]+)</a>",
    re.IGNORECASE | re.DOTALL,
)
_FOOTDEF_RE = re.compile(
    r"<li[^>]*\bid=['\"]fn-([\w-]+)['\"][^>]*>(.*?)</li>",
    re.IGNORECASE | re.DOTALL,
)

# Admonition class names and their canonical labels.
_ADMONITION_KIND_MAP: dict[str, str] = {
    "note": "NOTE",
    "info": "NOTE",
    "tip": "TIP",
    "hint": "TIP",
    "warning": "WARNING",
    "warn": "WARNING",
    "caution": "WARNING",
    "attention": "WARNING",
    "important": "IMPORTANT",
    "danger": "DANGER",
    "error": "DANGER",
}

_ADMONITION_BASES: tuple[str, ...] = (
    "admonition",
    "callout",
    "alert",
    "callout-block",
    "callout-blockquote",
    "notice",
)


def handle_heading(node: Any, state: ConvertState) -> None:
    from docscraper.convert.inline import render_inline

    level = int(node.tag[1])
    text = render_inline(node, state).strip()
    if not text:
        return
    anchor_id = _extract_anchor_id(node)
    state.flush_inline()
    state.emit_blank()
    if anchor_id:
        norm = state.normalize_anchor(anchor_id)
        if norm != anchor_id:
            anchor_id = norm
        # Inject the normalized id back into the heading as an inline HTML
        # anchor so external links keep working until Fase 12 rewrites them.
        text = f'{text} <a id="{anchor_id}"></a>'
    state.emit_line(f"{'#' * level} {text}")


def handle_paragraph(node: Any, state: ConvertState) -> None:
    from docscraper.convert.inline import render_inline

    text = render_inline(node, state)
    if not text.strip():
        return
    state.flush_inline()
    state.emit_blank()
    # Open a new inline buffer; flush_inline() will emit the result.
    state.inline_buf.append(text)
    state.flush_inline()


def handle_pre(node: Any, state: ConvertState) -> None:
    lines, lang = extract_code_text(node)
    if not lines and not lang:
        # If the pre is empty after stripping, skip it.
        if not node.text():
            return
        lines = [""]
    state.flush_inline()
    state.open_pre(lang)
    for ln in lines:
        state.append_pre_line(ln)
    state.close_pre()


def handle_hr(node: Any, state: ConvertState) -> None:
    state.flush_inline()
    state.emit_blank()
    state.emit_line("---")


def handle_blockquote(node: Any, state: ConvertState) -> None:
    from docscraper.convert.walker import walk

    state.flush_inline()
    state.emit_blank()
    # Render the blockquote by buffering its children's output and
    # prefixing each line with "> ".
    buffer: list[str] = []
    saved_lines = state.lines
    saved_inline = state.inline_buf
    saved_blank = state.pending_blank
    state.lines = buffer
    state.inline_buf = []
    state.pending_blank = False
    state.stack.append(BlockFrame(kind="blockquote"))
    try:
        for child in _iter_block_children(node):
            walk(child, state)
        state.flush_inline()
    finally:
        state.stack.pop()
        state.lines = saved_lines
        state.inline_buf = saved_inline
        state.pending_blank = saved_blank
    for line in buffer:
        if line.strip():
            state.emit_line(f"> {line}")
        else:
            state.emit_line(">")


def handle_ul(node: Any, state: ConvertState) -> None:
    from docscraper.convert.walker import walk

    depth = _current_list_depth(state)
    indent = "  " * depth
    state.flush_inline()
    state.emit_blank()
    frame = BlockFrame(kind="ul", depth=depth, indent=indent)
    state.stack.append(frame)
    try:
        for child in _iter_block_children(node):
            if _tag(child) == "li":
                walk(child, state)
            else:
                # Stray <div> etc. inside a list — walk but keep frame open.
                walk(child, state)
    finally:
        state.stack.pop()


def handle_ol(node: Any, state: ConvertState) -> None:
    from docscraper.convert.walker import walk

    start = 1
    if node.attributes and node.attributes.get("start"):
        try:
            start = int(node.attributes.get("start", "1"))
        except ValueError:
            start = 1
    depth = _current_list_depth(state)
    indent = "  " * depth
    state.flush_inline()
    state.emit_blank()
    frame = BlockFrame(
        kind="ol",
        depth=depth,
        ordered=True,
        counter=start - 1,
        indent=indent,
    )
    state.stack.append(frame)
    try:
        for child in _iter_block_children(node):
            if _tag(child) == "li":
                walk(child, state)
            else:
                walk(child, state)
    finally:
        state.stack.pop()


def handle_li(node: Any, state: ConvertState) -> None:
    from docscraper.convert.inline import render_children, render_inline
    from docscraper.convert.walker import walk

    if not state.stack or state.stack[-1].kind not in {"ul", "ol"}:
        # Stray <li>: treat as a paragraph.
        handle_paragraph(node, state)
        return
    frame = state.stack[-1]
    if frame.ordered:
        frame.counter += 1
    # Check for task list: <input type="checkbox" disabled checked> as first child.
    checked = _detect_task_checkbox(node)
    children = list(_iter_block_children(node))
    inline_only = _looks_inline_only(children)
    if inline_only:
        text = render_children(node, state)
        if checked is not None:
            mark = "[x]" if checked else "[ ]"
            cleaned = text.strip()
            text = f"{mark} {cleaned}" if cleaned else mark
        state.flush_inline()
        marker = f"{frame.counter}. " if frame.ordered else "- "
        state.emit_line(f"{frame.indent}{marker}{text}")
        return
    # Mixed content: gather inline children for the marker line, then walk
    # block children afterwards.
    inline_parts: list[str] = []
    block_children: list[Any] = []
    for child in children:
        if _tag(child) in {
            "ul",
            "ol",
            "table",
            "blockquote",
            "pre",
            "details",
            "section",
            "article",
            "div",
            "figure",
        }:
            block_children.append(child)
        else:
            inline_parts.append(render_inline(child, state))
    inline_text = "".join(inline_parts).strip()
    if checked is not None:
        mark = "[x]" if checked else "[ ]"
        # The input element renders as nothing; the trailing text often
        # starts with whitespace. Normalise to a single space after the
        # marker.
        cleaned = inline_text.strip()
        inline_text = f"{mark} {cleaned}" if cleaned else mark
    marker = f"{frame.counter}. " if frame.ordered else "- "
    if inline_text:
        state.emit_line(f"{frame.indent}{marker}{inline_text}")
    else:
        state.emit_line(f"{frame.indent}{marker}")
    for child in block_children:
        walk(child, state)


def handle_table(node: Any, state: ConvertState) -> None:

    # Capture every row's cells as we go, then emit a single GFM table.
    state.flush_inline()
    state.emit_blank()
    rows: list[list[str]] = []
    aligns: list[list[str]] = []  # per row
    for tr in node.css("tr"):
        cells: list[str] = []
        cell_aligns: list[str] = []
        for cell in tr.css("th,td"):
            text = _inline_for_cell(cell, state).replace("|", "\\|")
            text = text.replace("\n", " ").strip()
            cells.append(text or " ")
            cell_aligns.append(_cell_align(cell))
        if not cells:
            continue
        rows.append(cells)
        aligns.append(cell_aligns)
    if not rows:
        return
    # Determine the header row: first row is header iff any <th> in it.
    is_header_row = (
        any((cell.tag or "").lower() == "th" for cell in node.css("tr")[0].css("th,td"))
        if node.css_first("tr")
        else False
    )
    if is_header_row:
        headers = rows[0]
        body_rows = rows[1:]
        header_aligns = aligns[0]
    else:
        headers = rows[0]
        body_rows = rows[1:]
        header_aligns = aligns[0] if aligns else [""] * len(headers)
    # Pad shorter rows so the separator line has a column per cell.
    col_counts = [len(headers), *(len(r) for r in body_rows)]
    ncols = max(col_counts) if col_counts else 0
    while len(headers) < ncols:
        headers.append("")
        header_aligns.append("")
    for r in body_rows:
        while len(r) < ncols:
            r.append(" ")
    # Build the alignment string for the separator.
    sep_parts: list[str] = []
    for i in range(ncols):
        a = header_aligns[i] if i < len(header_aligns) else ""
        sep_parts.append(_align_to_sep(a))

    import os

    mermaid_enabled = (
        getattr(state.ctx, "tables_as_mermaid", False)
        or os.environ.get("DOCSCRAPER_MERMAID_TABLES", "0") == "1"
    )
    if mermaid_enabled:
        from docscraper.convert.mermaid_table import convert_table_to_mermaid

        mermaid_diag = convert_table_to_mermaid(headers, body_rows)
        if mermaid_diag:
            state.emit_line(mermaid_diag)
            state.emit_blank()

    state.emit_line("| " + " | ".join(headers) + " |")
    state.emit_line("|" + "|".join(sep_parts) + "|")
    for r in body_rows:
        state.emit_line("| " + " | ".join(r) + " |")
    state.tables += 1


def handle_details(node: Any, state: ConvertState) -> None:
    from docscraper.convert.walker import walk

    state.flush_inline()
    state.emit_blank()
    summary = ""
    body_children: list[Any] = []
    for child in _iter_block_children(node):
        if _tag(child) == "summary" and not summary:
            from docscraper.convert.inline import render_inline

            summary = render_inline(child, state).strip()
            continue
        body_children.append(child)
    if summary:
        state.emit_line(f"> **{summary}**")
    state.stack.append(BlockFrame(kind="details"))
    try:
        for child in body_children:
            walk(child, state)
    finally:
        state.stack.pop()


def handle_admonition(node: Any, state: ConvertState) -> None:
    from docscraper.convert.walker import walk

    # Determine the kind from classes.
    kind = _detect_admonition_kind(node)
    state.flush_inline()
    state.emit_blank()
    state.emit_line(f"> [!{kind}]")
    # Render children; prepend "> " to every emitted line.
    saved_lines = state.lines
    saved_inline = state.inline_buf
    saved_blank = state.pending_blank
    buffer: list[str] = []
    state.lines = buffer
    state.inline_buf = []
    state.pending_blank = False
    state.stack.append(BlockFrame(kind="blockquote"))
    try:
        for child in _iter_block_children(node):
            walk(child, state)
        state.flush_inline()
    finally:
        state.stack.pop()
        state.lines = saved_lines
        state.inline_buf = saved_inline
        state.pending_blank = saved_blank
    for line in buffer:
        if line.strip():
            state.emit_line(f"> {line}")
        else:
            state.emit_line(">")


def handle_div(node: Any, state: ConvertState) -> None:
    from docscraper.convert.walker import walk

    # If the <div> is a known tab container, route to handle_tablist.
    if _is_tablist(node):
        handle_tablist(node, state)
        return
    if _is_admonition(node):
        handle_admonition(node, state)
        return
    # Default: walk children transparently.
    for child in _iter_block_children(node):
        walk(child, state)


def handle_section(node: Any, state: ConvertState) -> None:
    from docscraper.convert.walker import walk

    if _is_admonition(node):
        handle_admonition(node, state)
        return
    for child in _iter_block_children(node):
        walk(child, state)


def handle_aside(node: Any, state: ConvertState) -> None:
    from docscraper.convert.walker import walk

    if _is_admonition(node):
        handle_admonition(node, state)
        return
    for child in _iter_block_children(node):
        walk(child, state)


def handle_footnote_def(node: Any, state: ConvertState, *, label: str) -> None:
    """Record a footnote definition. The body is rendered as inline Markdown."""
    from docscraper.convert.inline import render_children

    text = render_children(node, state).strip()
    if text:
        state.add_footnote(label, text)


def handle_tablist(node: Any, state: ConvertState) -> None:
    """Emit a labelled code block per tab panel."""
    from docscraper.convert.code import extract_code_text

    # Collect tab labels in order; collect panels in order.
    tab_labels = _tab_labels(node)
    panels = _tab_panels(node)
    if not panels:
        # Fall back to a normal block walk.
        from docscraper.convert.walker import walk

        for child in _children(node):
            walk(child, state)
        return
    state.flush_inline()
    state.emit_blank()
    for label, panel in zip(tab_labels + [None] * len(panels), panels, strict=False):
        tab_label = label if label is not None else "default"
        # Each panel may contain one or more <pre> blocks.
        pre_nodes = panel.css("pre") if hasattr(panel, "css") else []
        if not pre_nodes:
            from docscraper.convert.walker import walk

            state.emit_line(f"<!-- tab: {tab_label} -->")
            for child in _iter_block_children(panel):
                walk(child, state)
            continue
        for pre in pre_nodes:
            state.emit_line(f"<!-- tab: {tab_label} -->")
            lines, lang = extract_code_text(pre)
            if not lines:
                continue
            if lang is None:
                from docscraper.convert.mintlify import infer_language_from_content

                lang = infer_language_from_content(lines, tab_label=tab_label)
            state.open_pre(lang)
            for ln in lines:
                state.append_pre_line(ln)
            state.close_pre()


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _children(node: Any) -> list[Any]:
    """Iterate all descendants (DFS) via lexbor's ``iter()``.

    Kept for callers that want a flat list of every element below a node.
    """
    if hasattr(node, "iter"):
        try:
            return [c for c in node.iter() if c is not node]
        except Exception:  # pragma: no cover - defensive
            return []
    return []


def _iter_block_children(node: Any) -> Any:
    """Iterate direct children, including text nodes, via first_child/next.

    Block emitters need to see text nodes (e.g. a stray text node inside
    a <li>) so they can call :func:`render_inline` on them.
    """
    if node is None:
        return
    c = getattr(node, "first_child", None)
    while c is not None:
        yield c
        c = getattr(c, "next", None)


def _tag(node: Any) -> str:
    if not hasattr(node, "tag"):
        return ""
    return (node.tag or "").lower()


def _extract_anchor_id(node: Any) -> str | None:
    """Look for ``id="…"`` on ``node`` itself or on a child ``<a>``."""
    attrs = getattr(node, "attributes", None) or {}
    if "id" in attrs:
        return str(attrs["id"])
    if hasattr(node, "css"):
        a = node.css_first("a[id]")
        if a is not None:
            aid = a.attributes.get("id")
            return str(aid) if aid is not None else None
    return None


def _current_list_depth(state: ConvertState) -> int:
    depth = 0
    for f in state.stack:
        if f.kind in {"ul", "ol"}:
            depth += 1
    return depth


def _detect_task_checkbox(li: Any) -> bool | None:
    """Return True/False for a leading <input type=checkbox>, or None."""
    for child in _iter_block_children(li):
        if _tag(child) == "input" and child.attributes.get("type") == "checkbox":
            return "checked" in child.attributes
    return None


def _looks_inline_only(children: list[Any]) -> bool:
    for c in children:
        tag = _tag(c)
        if tag in {
            "p",
            "div",
            "ul",
            "ol",
            "table",
            "blockquote",
            "pre",
            "details",
            "section",
            "article",
        }:
            return False
    return True


def _inline_for_cell(cell: Any, state: ConvertState) -> str:
    from docscraper.convert.inline import render_inline

    return render_inline(cell, state)


def _cell_align(cell: Any) -> str:
    attrs = getattr(cell, "attributes", None) or {}
    style = str(attrs.get("style") or "")
    if "text-align:center" in style.replace(" ", ""):
        return "center"
    if "text-align:right" in style.replace(" ", ""):
        return "right"
    if "text-align:left" in style.replace(" ", ""):
        return "left"
    align = attrs.get("align")
    if isinstance(align, str) and align in {"left", "right", "center"}:
        return align
    return ""


def _align_to_sep(align: str) -> str:
    if align == "center":
        return ":---:"
    if align == "right":
        return "---:"
    if align == "left":
        return ":---"
    return "---"


def _detect_admonition_kind(node: Any) -> str:
    attrs = getattr(node, "attributes", None) or {}
    cls = (attrs.get("class") or "").lower()
    tokens = set(re.findall(r"[a-z0-9_-]+", cls))
    # Strip known base tokens.
    for base in _ADMONITION_BASES:
        tokens.discard(base)
    # Look for a kind token.
    for token in tokens:
        if token in _ADMONITION_KIND_MAP:
            return _ADMONITION_KIND_MAP[token]
    # Fall back: if the class contains "admonition" alone, default to NOTE.
    if any(base in cls.split() for base in _ADMONITION_BASES):
        return "NOTE"
    return "NOTE"


def _is_admonition(node: Any) -> bool:
    attrs = getattr(node, "attributes", None) or {}
    cls = (attrs.get("class") or "").lower()
    if not cls:
        return False
    tokens = cls.split()
    for base in _ADMONITION_BASES:
        if base in tokens:
            return True
    # Direct <aside role="note">-style detection.
    role = attrs.get("role") or ""
    return role in {"note", "alert", "alertdialog"}


def _is_tablist(node: Any) -> bool:
    attrs = getattr(node, "attributes", None) or {}
    role = attrs.get("role") or ""
    cls = (attrs.get("class") or "").lower()
    if role == "tablist":
        return True
    if "tablist" in cls.split() or "tabs" in cls.split():
        return True
    tag = _tag(node)
    if tag == "starlight-tabs":
        return True
    # Generic custom elements (e.g. <my-tabs>) wrapping a ARIA tablist + panels.
    if "-" in tag and hasattr(node, "css"):
        return bool(node.css('[role="tablist"]') and node.css('[role="tabpanel"]'))
    return False


def _tab_labels(node: Any) -> list[str]:
    labels: list[str] = []
    if hasattr(node, "css"):
        # role="tab" elements (ARIA standard)
        for tab in node.css('[role="tab"]'):
            text = tab.text() if hasattr(tab, "text") else ""
            labels.append((text or "").strip() or "tab")
        if labels:
            return labels
        # class-based: <button class="tab"> or <a class="tab-link">
        for tab in node.css(".tab, .tab-link, .tabs__tab"):
            text = tab.text() if hasattr(tab, "text") else ""
            labels.append((text or "").strip() or "tab")
    return labels


def _tab_panels(node: Any) -> list[Any]:
    panels: list[Any] = []
    if hasattr(node, "css"):
        for sel in ('[role="tabpanel"]', ".tab-content", ".tab-pane", ".tabs__panel"):
            ps = node.css(sel)
            if ps:
                panels = ps
                break
    return panels


__all__ = [
    "handle_heading",
    "handle_paragraph",
    "handle_pre",
    "handle_hr",
    "handle_blockquote",
    "handle_ul",
    "handle_ol",
    "handle_li",
    "handle_table",
    "handle_details",
    "handle_admonition",
    "handle_div",
    "handle_section",
    "handle_aside",
    "handle_tablist",
    "handle_footnote_def",
]
