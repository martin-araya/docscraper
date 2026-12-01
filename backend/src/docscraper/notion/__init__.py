"""Notion export (Bloque I, Fases 32-34).

Public surface:

* :class:`NotionClientWrapper` — a thin layer over ``notion_client.Client``
  that adds the per-worker concurrency cap (``notion_concurrent_requests``)
  and exposes only the endpoints the exporter needs.
* :class:`IdempotencyMap` — SQLite-backed record of ``(tech, version,
  md_path) -> NotionPageRef`` so re-exports are deterministic and the
  rewriter can update in place.
* :func:`export_page` / :class:`PageExporter` — convert one Markdown
  file into a Notion page, archive-and-replace when the content hash
  changes, skip when it is unchanged.
* :func:`build_notion_zip` — synchronous generator that yields a Notion-
  compatible ZIP archive for offline "Convert ZIP to pages" imports.
* :func:`chunk_markdown_for_notion` — split a long Markdown body into
  block-sized chunks that respect the 100-blocks-per-request and
  2000-chars-per-rich-text limits.

This module does not import Robyn; the API lives in
:mod:`docscraper.api.routes.notion_zip` and
:mod:`docscraper.api.routes.export`.
"""

from __future__ import annotations

from docscraper.notion.client import (
    NotionAPIError,
    NotionClientWrapper,
    RateLimitedSemaphore,
)
from docscraper.notion.exporter import (
    NotionExportError,
    PageExporter,
    export_page,
)
from docscraper.notion.idempotency import IdempotencyMap, NotionPageRef
from docscraper.notion.markdown import (
    chunk_markdown_for_notion,
    chunk_rich_text,
    prepare_markdown,
    strip_frontmatter,
)
from docscraper.notion.zip_export import build_notion_zip

__all__ = [
    "NotionClientWrapper",
    "NotionAPIError",
    "RateLimitedSemaphore",
    "IdempotencyMap",
    "NotionPageRef",
    "PageExporter",
    "NotionExportError",
    "export_page",
    "build_notion_zip",
    "chunk_markdown_for_notion",
    "chunk_rich_text",
    "prepare_markdown",
    "strip_frontmatter",
]
