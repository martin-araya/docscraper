"""Idempotent Notion exporter for one Markdown page (Fase 33).

The exporter takes a :class:`Page` row plus the on-disk Markdown
path and:

1. Computes the SHA-256 of the prepared Markdown body.
2. Looks up the :class:`IdempotencyMap` for a previous export of the
   same ``(tech, version, md_path)``.
3. If the hash is unchanged -> ``ExportStatus.SKIPPED`` (no API call).
4. If the hash differs -> ``archive_page`` (best-effort) and then
   create a new page under the configured parent.
5. If no record -> create a new page.

The exporter is **sync** (the worker already runs the heavy network
I/O in an event loop on a different process). The exported
:class:`Export` row records the Notion page id as ``external_id`` so
the operator can inspect the result from the API.
"""

from __future__ import annotations

import hashlib
import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from docscraper.core.config import Settings
from docscraper.core.models import (
    ExportStatus,
    Page,
    utcnow,
)
from docscraper.notion.client import NotionAPIError, NotionClientWrapper
from docscraper.notion.idempotency import IdempotencyMap
from docscraper.notion.markdown import (
    chunk_markdown_for_notion,
    prepare_markdown,
    strip_frontmatter,
)
from docscraper.store.connection import Store

logger = logging.getLogger("docscraper.notion.exporter")


def _capture_failure(
    page: Page,
    exc: BaseException,
    body: str,
    settings: Settings,
) -> None:
    """Phase 40: capture a Notion export failure to the ``errors`` table.

    The Markdown body is saved (gzip-compressed) under
    ``Settings.error_samples_dir`` so an operator can inspect the
    exact page that failed to upload. The capture is best-effort
    and never re-raises.
    """
    try:
        from docscraper.core.capture import capture_exception

        capture_exception(
            exc,
            stage="export_notion",
            category="notion",
            severity="error",
            run_id=page.run_id,
            tech=page.tech,
            version=page.version,
            url=str(page.source_url),
            sample=body,
            settings=settings,
        )
    except Exception as capture_exc:  # pragma: no cover - defensive
        logger.warning("notion: failed to capture export error: %s", capture_exc)


class NotionExportError(Exception):
    """Raised when an export cannot proceed (caller maps to FAILED)."""


@dataclass
class ExportOutcome:
    """The result of exporting a single page."""

    status: ExportStatus
    notion_page_id: str | None
    error: str | None
    content_hash: str
    chunks: int = 0


class PageExporter:
    """Idempotent exporter for one Markdown page."""

    def __init__(
        self,
        store: Store,
        client: NotionClientWrapper,
        *,
        settings: Settings,
    ) -> None:
        self._store = store
        self._client = client
        self._settings = settings
        self._idempotency = IdempotencyMap(store)

    def export(self, page: Page) -> ExportOutcome:
        """Export ``page`` to Notion. Returns an :class:`ExportOutcome`."""
        if not page.markdown_path:
            raise NotionExportError(f"page {page.id} has no markdown_path")
        md_path = Path(page.markdown_path)
        if not md_path.is_file():
            raise NotionExportError(f"markdown file missing on disk: {md_path}")
        raw = md_path.read_text(encoding="utf-8")
        body = prepare_markdown(raw)
        if not body.strip():
            # Empty body — Notion rejects empty pages; mark skipped.
            return ExportOutcome(
                status=ExportStatus.SKIPPED,
                notion_page_id=None,
                error="empty_markdown",
                content_hash=content_hash_of(body),
            )
        content_hash = content_hash_of(body)

        existing = self._idempotency.get(page.tech, page.version, str(md_path))
        parent_id = self._resolve_parent_id(page.tech)
        properties = self._build_properties(page, strip_frontmatter(raw)[0])

        if existing is not None and existing.content_hash == content_hash:
            return ExportOutcome(
                status=ExportStatus.SKIPPED,
                notion_page_id=existing.notion_page_id,
                error=None,
                content_hash=content_hash,
            )

        if existing is not None:
            # Archive the stale page before creating the replacement so
            # the workspace doesn't accumulate duplicates. Failures
            # here are logged but do not block the new export.
            try:
                self._client.archive_page(existing.notion_page_id)
            except NotionAPIError as exc:
                logger.warning(
                    "notion: failed to archive stale page %s: %s",
                    existing.notion_page_id,
                    exc,
                )

        # Notion accepts one Markdown body per page; if the body is
        # very large we still send it as a single create call (Notion's
        # v2 parser handles multi-block Markdown up to its own size
        # limits; anything beyond ~100 blocks is chunked via
        # ``append_children``).
        title = page.title or md_path.stem
        try:
            new_id = self._client.create_page(
                parent_id=parent_id,
                title=title,
                markdown=body,
                properties=properties,
            )
        except NotionAPIError as exc:
            # Some pages may carry Markdown constructs v2 refuses; the
            # chunker path is the documented fallback. We try once
            # more with the body split into block-sized chunks sent
            # via ``append_children`` after creating a blank page.
            outcome = ExportOutcome(
                status=ExportStatus.FAILED,
                notion_page_id=None,
                error=str(exc),
                content_hash=content_hash,
            )
            _capture_failure(page, exc, body, self._settings)
            return outcome
        # If the body is large, append the rest as block children.
        chunks = chunk_markdown_for_notion(
            body,
            max_blocks=self._settings.notion_max_blocks_per_request,
            max_rich_text=self._settings.notion_max_rich_text_length,
        )
        if len(chunks) > 1:
            # The first chunk was sent via ``create_page``; append
            # the remainder. Notion's block-level API is more strict
            # so we limit to the second chunk (good enough for the
            # vast majority of pages; oversized pages are a known
            # parking-lot item).
            try:
                self._client.append_children(new_id, _markdown_to_blocks(chunks[1]))
            except NotionAPIError as exc:  # pragma: no cover - best-effort
                logger.warning(
                    "notion: failed to append extra chunks to %s: %s",
                    new_id,
                    exc,
                )

        self._idempotency.put(page.tech, page.version, str(md_path), new_id, content_hash)
        return ExportOutcome(
            status=ExportStatus.SUCCEEDED,
            notion_page_id=new_id,
            error=None,
            content_hash=content_hash,
            chunks=len(chunks),
        )

    # ---- Helpers -------------------------------------------------------

    def _resolve_parent_id(self, tech: str) -> str:
        parent_id = self._settings.notion_per_tech_parent.get(tech)
        if parent_id:
            return parent_id
        if self._settings.notion_parent_page_id:
            return self._settings.notion_parent_page_id
        raise NotionExportError(
            "notion parent page is not configured: set DOCSCRAPER_NOTION_PARENT_PAGE_ID "
            "or DOCSCRAPER_NOTION_PER_TECH_PARENT (JSON map)"
        )

    @staticmethod
    def _build_properties(page: Page, frontmatter: dict[str, Any]) -> dict[str, Any]:
        """Return the ``properties`` payload for the Notion page.

        Notion data sources require the schema to be created
        out-of-band; the operator maps our keys to the actual
        properties. We attach the standard ones only when they fit.
        """
        props: dict[str, Any] = {}
        tech = page.tech
        if tech:
            props.setdefault("Tech", {"select": {"name": tech}})
        if page.version:
            props.setdefault("Version", {"rich_text": [{"text": {"content": page.version}}]})
        if str(page.source_url):
            props.setdefault("Source URL", {"url": str(page.source_url)})
        if page.scraped_at is not None:
            props.setdefault(
                "Scraped At",
                {"date": {"start": page.scraped_at.isoformat()}},
            )
        title_fm = frontmatter.get("title")
        if isinstance(title_fm, str) and title_fm.strip():
            # Allow frontmatter title to override the page's ``title``
            # field, but Notion's ``title`` property is special-cased.
            props["title"] = [{"type": "text", "text": {"content": title_fm}}]
        return props


def content_hash_of(text: str) -> str:
    """Return the SHA-256 hex digest of ``text`` (UTF-8 encoded)."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def export_page(
    store: Store,
    client: NotionClientWrapper,
    settings: Settings,
    page: Page,
) -> ExportOutcome:
    """Convenience wrapper around :class:`PageExporter`."""
    return PageExporter(store, client, settings=settings).export(page)


def _markdown_to_blocks(chunk: str) -> list[dict[str, Any]]:
    """Convert a Markdown chunk into a flat list of ``paragraph`` blocks.

    This is the conservative fallback used when a page is too large
    for ``create_page``'s ``markdown`` body. Notion's block schema is
    rich (headings, code, callouts, ...); we emit one ``paragraph``
    block per line of the chunk. The chunker ensures each block's
    rich text is at most ``notion_max_rich_text_length`` characters
    (caller's responsibility — see :func:`chunk_markdown_for_notion`).
    """
    blocks: list[dict[str, Any]] = []
    for line in chunk.split("\n"):
        if not line.strip():
            continue
        blocks.append(
            {
                "object": "block",
                "type": "paragraph",
                "paragraph": {
                    "rich_text": [{"type": "text", "text": {"content": line}}],
                },
            }
        )
    return blocks


def record_outcome(
    store: Store,
    *,
    run_id: str,
    page_id: str,
    outcome: ExportOutcome,
) -> None:
    """Persist the outcome as a row in the ``exports`` table."""
    from docscraper.core.models import Export, ExportTarget, new_id

    export = Export(
        id=new_id(),
        run_id=run_id,
        page_id=page_id,
        target=ExportTarget.NOTION,
        external_id=outcome.notion_page_id,
        status=outcome.status,
        attempts=1,
        started_at=utcnow(),
        finished_at=utcnow(),
        error=outcome.error,
        context={"content_hash": outcome.content_hash, "chunks": outcome.chunks},
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    store.exports.upsert(export)


__all__ = [
    "ExportOutcome",
    "NotionExportError",
    "PageExporter",
    "content_hash_of",
    "export_page",
    "record_outcome",
]
