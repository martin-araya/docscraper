"""Markdown preparation for the Notion exporter (Fase 33).

The exporter feeds each page's Markdown body to Notion's ``POST
/v1/pages`` ``markdown`` body parameter with ``markdown_version: "v2"``.
That endpoint does not understand our YAML frontmatter block, so we
strip it here, normalise line endings, and pre-flight the size: pages
exceeding the 100-block-per-request limit (or the 2_000-char rich text
limit) get split into chunks.
"""

from __future__ import annotations

import re
from collections.abc import Iterable

from docscraper.frontmatter import parse_frontmatter

# Notion's documented limit is 2_000 chars per ``rich_text`` item; we
# keep a safety margin to avoid edge-case rejections.
DEFAULT_MAX_RICH_TEXT = 1900
# The Pages API accepts up to 100 ``children`` blocks per request.
DEFAULT_MAX_BLOCKS = 100


def strip_frontmatter(text: str) -> tuple[dict[str, object], str]:
    """Return ``(frontmatter_dict, body)`` from a Markdown ``text``.

    Thin wrapper over :func:`docscraper.frontmatter.parse_frontmatter`
    so the rest of the Notion code does not need to know about
    :mod:`docscraper.frontmatter`. Falls back to ``({}, text)`` on
    malformed YAML.
    """
    return parse_frontmatter(text)


def prepare_markdown(text: str) -> str:
    """Return the Markdown body Notion's ``v2`` parser should accept.

    Steps:

    1. Strip the YAML frontmatter block (Notion can't parse it).
    2. Normalise line endings to ``\\n``.
    3. Trim trailing whitespace on every line (Notion is picky about
       trailing space in code blocks).
    """
    _, body = strip_frontmatter(text)
    body = body.replace("\r\n", "\n").replace("\r", "\n")
    cleaned_lines = [line.rstrip() for line in body.split("\n")]
    return "\n".join(cleaned_lines).strip("\n") + "\n"


def chunk_rich_text(text: str, max_len: int = DEFAULT_MAX_RICH_TEXT) -> list[str]:
    """Split ``text`` into chunks of at most ``max_len`` characters.

    The split prefers paragraph boundaries (``\\n\\n``), then single
    newlines, then sentence boundaries (``. ``), and finally hard-cuts
    on the last whitespace before the limit. An empty ``text`` returns
    an empty list so callers can iterate without a special case.
    """
    if not text:
        return []
    if len(text) <= max_len:
        return [text]
    chunks: list[str] = []
    remaining = text
    while len(remaining) > max_len:
        head = remaining[:max_len]
        # Try paragraph boundary.
        cut = head.rfind("\n\n")
        if cut < max_len // 2:
            # Try single newline.
            cut = head.rfind("\n")
        if cut < max_len // 2:
            # Try sentence boundary.
            cut = head.rfind(". ")
        if cut < max_len // 2:
            # Try whitespace.
            cut = head.rfind(" ")
        if cut < max_len // 2:
            cut = max_len
        chunks.append(remaining[:cut].rstrip())
        remaining = remaining[cut:].lstrip("\n")
    if remaining:
        chunks.append(remaining.rstrip())
    return chunks


def chunk_markdown_for_notion(
    text: str,
    *,
    max_blocks: int = DEFAULT_MAX_BLOCKS,
    max_rich_text: int = DEFAULT_MAX_RICH_TEXT,
) -> list[str]:
    """Split a long Markdown body into chunk strings that each fit
    in a single ``POST /v1/pages`` (or ``PATCH /blocks/{id}/children``)
    request.

    The chunker does **not** understand block structure (it doesn't
    parse the Markdown): it splits on paragraph boundaries so each
    chunk is a contiguous slice of the document. The caller is
    responsible for ensuring the underlying Notion API accepts the
    result. Returns ``[text]`` when the body fits in one request.
    """
    if not text:
        return [text]
    # Heuristic: each block takes ~one paragraph; we cap the chunk
    # size to ``max_blocks`` paragraphs * ``max_rich_text`` chars.
    char_cap = max_blocks * max_rich_text
    if len(text) <= char_cap:
        return [text]
    paragraphs = re.split(r"\n{2,}", text)
    chunks: list[str] = []
    current: list[str] = []
    current_blocks = 0
    for para in paragraphs:
        # Each paragraph is at least one block. If a single paragraph
        # exceeds the char cap, hard-split it on rich-text boundaries.
        para_blocks = max(1, len(para) // max_rich_text)
        if para_blocks >= max_blocks:
            # Hard-split the paragraph by rich-text chunks and flush
            # the current buffer first.
            if current:
                chunks.append("\n\n".join(current))
                current = []
                current_blocks = 0
            sub_chunks: Iterable[str] = chunk_rich_text(para, max_len=max_rich_text)
            # Each sub-chunk is one block (approximately). Group them
            # back up to ``max_blocks`` per request.
            buffer: list[str] = []
            for sub in sub_chunks:
                buffer.append(sub)
                if len(buffer) >= max_blocks:
                    chunks.append("\n\n".join(buffer))
                    buffer = []
            if buffer:
                chunks.append("\n\n".join(buffer))
            continue
        if current_blocks + para_blocks > max_blocks:
            chunks.append("\n\n".join(current))
            current = [para]
            current_blocks = para_blocks
        else:
            current.append(para)
            current_blocks += para_blocks
    if current:
        chunks.append("\n\n".join(current))
    return chunks


__all__ = [
    "DEFAULT_MAX_BLOCKS",
    "DEFAULT_MAX_RICH_TEXT",
    "strip_frontmatter",
    "prepare_markdown",
    "chunk_rich_text",
    "chunk_markdown_for_notion",
]
