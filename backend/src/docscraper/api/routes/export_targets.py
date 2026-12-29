"""Download endpoints for the Obsidian and AppFlowy export targets.

Both endpoints stream a ZIP built in a temporary directory (pages are
rendered in memory, assets streamed from disk) and remove the temp tree
when the stream finishes. Obsidian vault *writes* are intentionally
CLI-only; the API never writes to server paths.

This module does not use ``from __future__ import annotations`` because
Robyn's path-parameter resolver needs real class objects in handler
signatures (see ``routes/corpus.py`` and ``routes/notion_zip.py``).
"""

import asyncio
import shutil
import tempfile
from collections.abc import AsyncGenerator
from pathlib import Path
from typing import Any

from robyn import Headers, Robyn
from robyn.responses import StreamingResponse

from docscraper.api._streaming_zip import ZipEntry, stream_zip
from docscraper.api.deps import open_store
from docscraper.api.errors import problem_response
from docscraper.api.router_helper import make_router
from docscraper.core.config import Settings
from docscraper.export.appflowy import appflowy_options
from docscraper.export.archive import iter_files
from docscraper.export.options import ExportOptions
from docscraper.export.tree import build_export_tree
from docscraper.export.writer import materialize


def _options_for(target: str, tech: str, version: str) -> ExportOptions:
    if target == "appflowy":
        return appflowy_options(tech, version)
    return ExportOptions(
        target="obsidian",
        tech=tech,
        version=version,
        keep_frontmatter=True,
        attachment_dir="_attachments",
        wikilinks=False,
        download_images=False,
        include_moc=True,
    )


def _build_temp_tree(settings: Settings, tech: str, version: str, target: str) -> Path:
    """Render the corpus into a temp dir; return the tree root."""
    with open_store(settings) as store:
        pages = [
            page for page in store.pages.list_for_tech_version(tech, version) if page.markdown_path
        ]
    tmp = Path(tempfile.mkdtemp(prefix=f"docscraper-{target}-"))
    root = tmp / f"{tech}-{version}"
    tree = build_export_tree(
        settings,
        tech,
        version,
        pages,
        options=_options_for(target, tech, version),
        export_root=root,
    )
    materialize(tree, root, prune=False)
    return root


async def _stream_tree(root: Path) -> AsyncGenerator[bytes, None]:
    entries = [ZipEntry(arcname=arc, data=path) for arc, path in iter_files(root)]
    try:
        async for chunk in stream_zip(entries):
            yield chunk
    finally:
        shutil.rmtree(root.parent, ignore_errors=True)


def install(app: Robyn, settings: Settings) -> None:
    """Register ``/v1/export/{obsidian,appflowy}-zip/{tech}/{version}``."""

    v1, include_v1 = make_router(app, prefix="/v1")

    def _handler(target: str) -> Any:
        async def _export_zip(tech: str = "", version: str = "") -> Any:
            with open_store(settings) as store:
                page_count = len(store.pages.list_for_tech_version(tech, version))
            if page_count == 0:
                return problem_response(
                    404,
                    "Not Found",
                    f"no pages for ({tech}, {version})",
                    instance=f"/v1/export/{target}-zip/{tech}/{version}",
                )
            root = await asyncio.to_thread(_build_temp_tree, settings, tech, version, target)
            return StreamingResponse(
                _stream_tree(root),
                headers=Headers(
                    {
                        "content-type": "application/zip",
                        "content-disposition": (
                            f'attachment; filename="{tech}-{version}.{target}.zip"'
                        ),
                        "cache-control": "no-store",
                    }
                ),
                media_type="application/zip",
            )

        return _export_zip

    v1.get(
        "/export/obsidian-zip/:tech/:version",
        openapi_tags=["export"],
        openapi_name="download_obsidian_zip",
        status_code=200,
    )(_handler("obsidian"))
    v1.get(
        "/export/appflowy-zip/:tech/:version",
        openapi_tags=["export"],
        openapi_name="download_appflowy_zip",
        status_code=200,
    )(_handler("appflowy"))

    include_v1()


__all__ = ["install"]
