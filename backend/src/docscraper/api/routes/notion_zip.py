"""Route to download a Notion-native ZIP archive of a corpus (Phase 32, Phase 49).

The endpoint is ``GET /v1/export/notion-zip/{tech}/{version}``; it
returns a streamed ZIP following the layout Notion's *Convert ZIP to
pages* importer expects (Markdown files under ``{tech}/{version}/...``
plus sibling ``images/`` directories). It does **not** include a
top-level ``manifest.json`` (the importer would treat it as an
unknown file).

This module does NOT use ``from __future__ import annotations``
because Robyn's path-parameter resolver needs real class objects in
handler signatures, not string annotations (see Fase 21 and
``routes/corpus.py``).
"""

from collections.abc import AsyncGenerator
from typing import Any

from robyn import Headers, Robyn
from robyn.responses import StreamingResponse

from docscraper.api._streaming_zip import ZipEntry, stream_zip
from docscraper.api.deps import open_store
from docscraper.api.errors import problem_response
from docscraper.api.router_helper import make_router
from docscraper.core.config import Settings
from docscraper.notion.zip_export import collect_archive_files


async def notion_zip_stream(
    settings: Settings, tech: str, version: str
) -> AsyncGenerator[bytes, None]:
    """Stream a Notion-native ZIP for ``(tech, version)`` to the client.

    The 404 check runs **before** the pipe opens (in the handler),
    so reaching this generator implies the (tech, version) has at
    least one page. The list of files to include is reused from
    :mod:`docscraper.notion.zip_export` so the layout stays
    consistent with the CLI export and the in-process ZIP.
    """
    with open_store(settings) as store:
        pages = store.pages.list_for_tech_version(tech, version)
        assets = store.assets.list_for_tech_version(tech, version)

    files = collect_archive_files(settings, tech, version, pages, assets)
    entries: list[ZipEntry] = [ZipEntry(arcname=arc, data=path) for arc, path in files]
    async for chunk in stream_zip(entries):
        yield chunk


def install(app: Robyn, settings: Settings) -> None:
    """Register ``GET /v1/export/notion-zip/{tech}/{version}``."""

    v1, include_v1 = make_router(app, prefix="/v1")

    @v1.get(
        "/export/notion-zip/:tech/:version",
        openapi_tags=["export"],
        openapi_name="download_notion_zip",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    async def _zip(tech: str = "", version: str = "") -> Any:
        # 404 check upfront, same pattern as the corpus endpoint.
        with open_store(settings) as store:
            page_count = len(store.pages.list_for_tech_version(tech, version))
        if page_count == 0:
            return problem_response(
                404,
                "Not Found",
                f"no pages for ({tech}, {version})",
                instance=f"/v1/export/notion-zip/{tech}/{version}",
            )
        return StreamingResponse(
            notion_zip_stream(settings, tech, version),
            headers=Headers(
                {
                    "content-type": "application/zip",
                    "content-disposition": (f'attachment; filename="{tech}-{version}.notion.zip"'),
                    "cache-control": "no-store",
                }
            ),
            media_type="application/zip",
        )

    include_v1()


__all__ = ["install", "notion_zip_stream"]
