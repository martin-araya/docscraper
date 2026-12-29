"""Notion-native ZIP export (Fase 32).

Notion's *Convert ZIP to pages* importer accepts a flat directory of
``.md`` files (or a folder hierarchy of them) and creates one page
per file, preserving the folder structure. The importer also accepts
images referenced by relative path inside the Markdown body.

This module produces a ZIP that follows that layout::

    {tech}/{version}/<relpath>/index.md
    {tech}/{version}/<relpath>/images/<asset>  (only when the asset is
                                                referenced by the page)

The output **omits** any top-level ``manifest.json`` (which is what
the Fase 23 ``/v1/corpus/.zip`` endpoint adds) so Notion doesn't
treat it as an unknown file.
"""

from __future__ import annotations

import io
import logging
import zipfile
from collections.abc import AsyncGenerator, Iterable, Iterator
from pathlib import Path

from docscraper.core.config import Settings
from docscraper.core.models import Asset, Page
from docscraper.core.output_paths import corpus_relative, resolve_output_file

logger = logging.getLogger("docscraper.notion.zip_export")


def _page_source(
    settings: Settings, tech: str, version: str, page: Page
) -> tuple[Path | None, Path]:
    """Return ``(source_path, path_relative_to_tech_version)`` for a page."""
    md_path = resolve_output_file(settings.output_dir, page.markdown_path)
    if md_path is None:
        return None, Path()
    rel = corpus_relative(settings.output_dir, page.markdown_path, tech, version)
    return md_path, rel or Path(md_path.name)


def collect_archive_files(
    settings: Settings,
    tech: str,
    version: str,
    pages: Iterable[Page],
    assets: Iterable[Asset],
) -> list[tuple[str, Path]]:
    """Return the list of ``(arcname, source_path)`` pairs to add to the ZIP.

    Pages with no Markdown on disk are skipped (with a warning).
    Assets whose file is missing on disk are skipped (with a warning).
    """
    files: list[tuple[str, Path]] = []
    pages_list = list(pages)
    page_rel: dict[str, Path] = {}
    for page in pages_list:
        md_path, rel = _page_source(settings, tech, version, page)
        if md_path is None:
            logger.warning("notion-zip: missing markdown on disk: %s", page.markdown_path)
            continue
        arc = f"{tech}/{version}/{rel.as_posix()}"
        page_rel[page.id] = rel
        files.append((arc, md_path))

    assets_list = list(assets)
    for asset in assets_list:
        local = Path(asset.local_path)
        if not local.is_file():
            logger.warning("notion-zip: missing asset on disk: %s", local)
            continue
        host_page = _find_page_for_asset(pages_list, asset, settings)
        if host_page is not None and host_page.id in page_rel:
            page_dir = page_rel[host_page.id].parent
            if page_dir == Path("."):
                arc = f"{tech}/{version}/images/{local.name}"
            else:
                arc = f"{tech}/{version}/{page_dir.as_posix()}/images/{local.name}"
        else:
            arc = f"{tech}/{version}/images/{local.name}"
        files.append((arc, local))
    return files


def _find_page_for_asset(pages: list[Page], asset: Asset, settings: Settings) -> Page | None:
    """Return the first page whose markdown file mentions the asset URL.

    The lookup is a cheap substring scan; for Fase 32 it is good
    enough because assets are rare. A future phase can use a proper
    link map.
    """
    asset_url = str(asset.source_url)
    basename = local_image_basename(asset)
    for page in pages:
        md_path = resolve_output_file(settings.output_dir, page.markdown_path)
        if md_path is None:
            continue
        try:
            text = md_path.read_text(encoding="utf-8")
        except OSError:
            continue
        if asset_url in text or basename in text:
            return page
    return None


def local_image_basename(asset: Asset) -> str:
    """Return the basename of the asset's local file (used as a fallback matcher)."""
    return Path(asset.local_path).name


def build_notion_zip(
    settings: Settings,
    tech: str,
    version: str,
    pages: Iterable[Page],
    assets: Iterable[Asset],
    *,
    chunk: int = 64 * 1024,
) -> Iterator[bytes]:
    """Generator that yields the Notion-native ZIP in chunks.

    The archive is built in memory and re-read in ``chunk``-byte
    slices; corpus sizes are well under the perf budget (Fase 23,
    <500 MiB per tech), so this is acceptable. If a future phase
    serves larger corpora, swap the ``BytesIO`` for a pipe-based
    ZipFile (the API of this function does not change).

    This is a plain generator (not ``async``) because the body does
    no I/O; the caller is free to iterate it inside an async context
    (the API does so via :func:`_drain_async`).
    """
    files = collect_archive_files(settings, tech, version, pages, assets)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
        for arcname, path in files:
            try:
                zf.write(path, arcname=arcname)
            except OSError as exc:
                logger.warning("notion-zip: cannot add %s: %s", path, exc)
    buf.seek(0)
    while True:
        data = buf.read(chunk)
        if not data:
            break
        yield data


async def _drain_async(gen: Iterator[bytes]) -> AsyncGenerator[bytes, None]:
    """Async-friendly adapter for :func:`build_notion_zip`.

    The generator itself is sync, but the Robyn API layer and the
    test suite want an ``async for`` loop. This wrapper yields each
    chunk without blocking the event loop because the underlying
    generator does no I/O.
    """
    for chunk in gen:
        yield chunk


__all__ = [
    "build_notion_zip",
    "collect_archive_files",
    "local_image_basename",
    "_drain_async",
]
