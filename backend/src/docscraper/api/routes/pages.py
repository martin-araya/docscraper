"""Pages endpoints (Phase 24).

* ``GET /v1/pages`` — list pages with filters and cursor pagination.
* ``GET /v1/pages/{id}`` — return the page, its Markdown body, and
  the parsed frontmatter.

This module does NOT use ``from __future__ import annotations``
because Robyn's path/query parameter resolver needs real class
objects in handler signatures, not string annotations.
"""

import json
import logging
from pathlib import Path
from typing import Any

from robyn import Response, Robyn

from docscraper.api.deps import open_store
from docscraper.api.router_helper import make_router
from docscraper.core.config import Settings
from docscraper.core.models import Page, PageStatus
from docscraper.frontmatter import parse_frontmatter

logger = logging.getLogger("docscraper.api.pages")

_VALID_STATUSES = {s.value for s in PageStatus}


def _json_response(status: int, payload: Any) -> Response:
    return Response(
        status_code=status,
        body=json.dumps(payload, default=str),
        headers={"content-type": "application/json"},
    )


def _bad_request(detail: str) -> Response:
    return _json_response(400, {"error": "bad_request", "detail": detail})


def _not_found(detail: str) -> Response:
    return _json_response(404, {"error": "not_found", "detail": detail})


def install(app: Robyn, settings: Settings) -> None:
    """Register the pages routes on ``app``."""

    v1, include_v1 = make_router(app, prefix="/v1")

    @v1.get("/pages", openapi_tags=["pages"], openapi_name="list_pages", status_code=200)  # type: ignore[untyped-decorator]
    def _list_pages(
        tech: str = "",
        version: str = "",
        status: str = "",
        q: str = "",
        limit: int = 50,
        after: str = "",
    ) -> Response:
        # Validate and clamp inputs that aren't already validated by
        # Robyn's parameter resolver.
        try:
            limit = max(1, min(int(settings.api_pages_max_limit), int(limit)))
        except (TypeError, ValueError):
            return _bad_request(f"invalid limit: {limit!r}")
        page_status: PageStatus | None = None
        if status:
            if status not in _VALID_STATUSES:
                return _bad_request(
                    f"invalid status {status!r}; expected one of {sorted(_VALID_STATUSES)}"
                )
            page_status = PageStatus(status)
        with open_store(settings) as store:
            pages = store.pages.list_pages(
                tech=tech or None,
                version=version or None,
                status=page_status,
                q=q or None,
                limit=limit,
                after=after or None,
            )
        next_cursor = pages[-1].id if len(pages) == limit else None
        return _json_response(
            200,
            {
                "items": [p.model_dump(mode="json") for p in pages],
                "next_cursor": next_cursor,
            },
        )

    @v1.get("/pages/:page_id", openapi_tags=["pages"], openapi_name="get_page", status_code=200)  # type: ignore[untyped-decorator]
    def _get_page(page_id: str) -> Response:
        markdown_text = ""
        frontmatter: dict[str, Any] = {}
        with open_store(settings) as store:
            page: Page | None = store.pages.find_by_id(page_id)
            if page is None:
                return _not_found(f"page {page_id} not found")
            if page.markdown_path:
                p = Path(page.markdown_path)
                md_file = p if p.is_file() else (settings.output_dir / p)
                if md_file.exists() and md_file.is_file():
                    try:
                        markdown_text = md_file.read_text(encoding="utf-8")
                    except OSError as exc:
                        logger.warning("cannot read %s: %s", md_file, exc)
                    else:
                        frontmatter, markdown_text = parse_frontmatter(markdown_text)
        return _json_response(
            200,
            {
                "page": page.model_dump(mode="json"),
                "markdown": markdown_text,
                "frontmatter": frontmatter,
            },
        )

    include_v1()


__all__ = ["install"]
