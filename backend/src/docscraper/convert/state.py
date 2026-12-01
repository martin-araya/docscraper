"""Internal state carried through a single conversion pass.

The state owns:

* a buffer of emitted Markdown lines (the block buffer),
* a stack of open block frames (lists, tables, pre, blockquote, details, footnotes),
* a list of footnote definitions appended at the very end of the document,
* counters exposed via :class:`docscraper.convert.convert.ConvertStats`.

It is intentionally not thread-safe — each call to :func:`convert` builds
its own :class:`ConvertState` and never shares it across threads.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

from docscraper.convert.context import ConvertContext


@dataclass(slots=True)
class BlockFrame:
    """A block-level element that owns the current indentation / list marker.

    ``slots=True`` (Phase 29 B.3) avoids the per-instance ``__dict__`` so
    each frame in :attr:`ConvertState.stack` costs ~40% less memory and
    attribute access is marginally faster. ``counter`` is mutated by the
    list emitters (``frame.counter += 1``); ``__slots__`` still allows
    that — it just removes the dict.
    """

    kind: Literal["ul", "ol", "pre", "table", "blockquote", "details", "dl"]
    depth: int = 0
    ordered: bool = False
    counter: int = 0
    indent: str = ""
    header_emitted: bool = False  # used for tables to know if the |---| row is due
    headers: list[str] = field(default_factory=list)
    aligns: list[str] = field(default_factory=list)
    details_open: bool = True  # used for <details> to know when the > summary is done


class ConvertState:
    """Mutable state used by all emitters while walking the HTML tree."""

    def __init__(self, ctx: ConvertContext) -> None:
        self.ctx = ctx
        self.lines: list[str] = []
        self.stack: list[BlockFrame] = []
        self.footnote_defs: list[tuple[str, str]] = []
        # Counters (mirrored in ConvertStats at flush time).
        self.code_blocks = 0
        self.code_blocks_unfenced = 0
        self.tables = 0
        self.images = 0
        self.footnotes = 0
        self.anchors = 0
        self.anchor_seen: dict[str, int] = {}
        self.anchor_map: dict[str, str] = {}
        # Inline buffer for the current paragraph / heading / list-item.
        self.inline_buf: list[str] = []
        # Did we just emit a blank line? Helps avoid >2 consecutive newlines.
        self.pending_blank = False
        # The current language for an open <pre>.
        self.in_pre = False
        self.pre_lang: str | None = None
        self.pre_lines: list[str] = []
        # Whether we are currently inside a <table> (suppresses blank-line
        # collapsing so each row is emitted on its own line).
        self.in_table = False
        # Current colspan/rowspan state for the table.
        self.table_cells: list[str] = []
        self.table_aligns: list[str] = []

    # --- block emission ----------------------------------------------------

    def emit_line(self, line: str) -> None:
        self.pending_blank = False
        self.lines.append(line)

    def emit_blank(self) -> None:
        if self.pending_blank:
            return
        if self.in_table:
            # Tables are joined with newlines; never emit a free blank.
            return
        self.lines.append("")
        self.pending_blank = True

    def emit_text(self, text: str) -> None:
        """Append ``text`` to the current inline buffer or, if none is open,
        to the block buffer (no surrounding newlines)."""
        if self.in_pre:
            # Not used in practice; <pre> text is captured in pre_lines.
            return
        if self.inline_buf or (self.stack and self.stack[-1].kind in {"ul", "ol"}):
            self.inline_buf.append(text)
        else:
            # A direct text node outside any block context: emit as a line.
            if text.strip():
                self.lines.append(text)

    def flush_inline(self) -> None:
        """Flush the current inline buffer as a single line in the block buffer."""
        if not self.inline_buf:
            return
        text = "".join(self.inline_buf)
        self.inline_buf.clear()
        text = text.rstrip()
        if not text:
            return
        if self.in_table:
            # Tables do not currently use the inline buffer; this is a guard.
            return
        # Apply the current list-item indent if any.
        if self.stack and self.stack[-1].kind in {"ul", "ol"}:
            frame = self.stack[-1]
            self.lines.append(f"{frame.indent}{self._list_marker(frame)}{text}")
        else:
            self.lines.append(text)

    @staticmethod
    def _list_marker(frame: BlockFrame) -> str:
        if frame.kind == "ul":
            return "- "
        # ordered list — use the running counter
        return f"{frame.counter}. "

    # --- pre block ---------------------------------------------------------

    def open_pre(self, lang: str | None) -> None:
        self.in_pre = True
        # If no language is detected, fall back to the context's
        # default_language (if any). Only "text" remains the catch-all.
        if lang is None and self.ctx.default_language:
            lang = self.ctx.default_language
        self.pre_lang = lang
        self.pre_lines = []

    def append_pre_line(self, line: str) -> None:
        self.pre_lines.append(line)

    def close_pre(self) -> None:
        fence = "```"
        lang = self.pre_lang or "text"
        self.flush_inline()
        self.emit_blank()
        self.emit_line(f"{fence}{lang}")
        for line in self.pre_lines:
            # Escape any internal fence that would close the block.
            if line.lstrip().startswith(fence):
                self.emit_line(line.replace(fence, f"{fence} ", 1))
            else:
                self.emit_line(line)
        self.emit_line(fence)
        self.code_blocks += 1
        if self.pre_lang is None:
            self.code_blocks_unfenced += 1
        self.in_pre = False
        self.pre_lang = None
        self.pre_lines = []

    # --- footnote API ------------------------------------------------------

    def add_footnote(self, label: str, text: str) -> None:
        self.footnote_defs.append((label, text))
        self.footnotes += 1

    # --- anchor API --------------------------------------------------------

    def normalize_anchor(self, raw: str) -> str:
        """Return a stable, unique anchor id for ``raw``.

        The first occurrence is returned unchanged and recorded in
        :attr:`anchor_map` as the canonical target for ``href="#raw"``.
        Subsequent collisions get the suffix ``-2``, ``-3``, ... but
        the map keeps pointing at the **first** occurrence so that
        links always resolve to the original target.
        """
        if not raw:
            return raw
        count = self.anchor_seen.get(raw, 0)
        self.anchor_seen[raw] = count + 1
        self.anchors += 1
        if count == 0:
            self.anchor_map[raw] = raw
            return raw
        return f"{raw}-{count + 1}"

    # --- final flush -------------------------------------------------------

    def flush(self) -> str:
        # Flush any pending inline content first.
        self.flush_inline()
        # Append footnote definitions, if any, separated by a blank line.
        if self.footnote_defs:
            self.emit_blank()
            for label, text in self.footnote_defs:
                # Each definition is multi-line; emit as a block.
                self.emit_line(f"[^{label}]: {text}")
        # Collapse 3+ consecutive blank lines into 1 and strip trailing blanks.
        out: list[str] = []
        prev_blank = False
        for line in self.lines:
            is_blank = line.strip() == ""
            if is_blank and prev_blank:
                continue
            out.append(line)
            prev_blank = is_blank
        # Strip trailing blanks
        while out and out[-1].strip() == "":
            out.pop()
        if out:
            out.append("")
        return "\n".join(out)


__all__ = ["ConvertState", "BlockFrame"]
