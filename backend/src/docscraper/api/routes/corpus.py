"""Corpus ZIP download endpoint (Phase 23, Phase 49).

Exposes ``GET /v1/corpus/{tech}/{version}.zip`` as a
:class:`robyn.responses.StreamingResponse` that streams the archive
through an ``os.pipe()`` so the full ZIP never lives in memory. The
peak RSS delta during the stream is bounded by ``CHUNK + 1
ZipFile-internal entry`` (a few MB), regardless of the total corpus
size.

ZIP layout::

    {tech}/{version}/<relative path>.md
    {tech}/{version}/images/<asset name>
    {tech}/{version}/manifest.json   # written last

The endpoint returns 404 when the (tech, version) has no pages, so
the API can give the client a clean error instead of an empty
archive.

Note: this module does NOT use ``from __future__ import annotations``
because Robyn's path-parameter resolver (``inspect.signature`` +
``coerce_value``) needs real class objects in handler signatures,
not string annotations. The same pattern is used by ``routes/runs.py``
and ``routes/health.py`` (see Fase 21).
"""

import json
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
from docscraper.core.errors import NotFoundError
from docscraper.core.models import utcnow


async def corpus_zip_stream(
    settings: Settings, tech: str, version: str
) -> AsyncGenerator[bytes, None]:
    """Stream the corpus ZIP for ``(tech, version)`` to the client.

    Performs the 404 check **before** opening the pipe so a missing
    corpus maps to a proper 404 (not a partial stream). Once the
    pipe is open and the producer is running, any error is logged
    and surfaces as a truncated stream — the client has already
    received a 200 status.
    """
    with open_store(settings) as store:
        pages = store.pages.list_for_tech_version(tech, version)
        assets = store.assets.list_for_tech_version(tech, version)

    if not pages:
        raise NotFoundError(
            f"no pages for ({tech}, {version})",
            context={"tech": tech, "version": version},
        )

    page_index: list[dict[str, str]] = []
    entries: list[ZipEntry] = []
    prefix = f"{tech}/{version}/"
    for page in pages:
        if not page.markdown_path:
            continue
        raw_p = Path(page.markdown_path)
        md_path = raw_p if raw_p.is_file() else (settings.output_dir / raw_p)
        if not md_path.is_file():
            continue

        rel_str = str(page.markdown_path).replace("\\", "/")
        if rel_str.startswith(prefix):
            clean_rel = rel_str[len(prefix) :]
        elif raw_p.is_absolute():
            try:
                clean_rel = str(
                    md_path.resolve().relative_to((settings.output_dir / tech / version).resolve())
                ).replace("\\", "/")
            except ValueError:
                try:
                    clean_rel = str(
                        md_path.resolve().relative_to(settings.output_dir.resolve())
                    ).replace("\\", "/")
                    if clean_rel.startswith(prefix):
                        clean_rel = clean_rel[len(prefix) :]
                except ValueError:
                    clean_rel = md_path.name
        else:
            clean_rel = rel_str

        arcname = f"{tech}/{version}/{clean_rel.lstrip('/')}"
        entries.append(ZipEntry(arcname=arcname, data=md_path))
        page_index.append(
            {
                "id": page.id,
                "path": clean_rel.lstrip("/"),
                "title": page.title or "",
            }
        )

    for asset in assets:
        local = Path(asset.local_path)
        if not local.is_file():
            continue
        arcname = f"{tech}/{version}/images/{local.name}"
        entries.append(ZipEntry(arcname=arcname, data=local))

    manifest = {
        "tech": tech,
        "version": version,
        "generated_at": utcnow().isoformat(),
        "page_count": len(page_index),
        "pages": page_index,
    }
    entries.append(
        ZipEntry(
            arcname=f"{tech}/{version}/manifest.json",
            data=json.dumps(manifest, indent=2).encode("utf-8"),
        )
    )

    async for chunk in stream_zip(entries):
        yield chunk


def install(app: Robyn, settings: Settings) -> None:
    """Register ``GET /v1/corpus/{tech}/{version}`` on ``app``.

    Robyn interprets ``:name`` as a path parameter; the trailing
    ``.zip`` literal must be in a separate route segment to avoid a
    malformed regex. We register ``/v1/corpus/{tech}/{version}`` and
    the handler strips a trailing ``.zip`` from the version.

    The 404 check runs **inside** the async generator, **before** the
    pipe opens. Robyn's exception handler maps :class:`NotFoundError`
    to a ``404 application/problem+json`` envelope (Fase 39), so the
    client sees a clean error instead of a half-open stream.
    """

    v1, include_v1 = make_router(app, prefix="/v1")

    @v1.get(
        "/corpus/:tech/:version",
        openapi_tags=["corpus"],
        openapi_name="download_corpus",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    async def _corpus_route(
        tech: str = "",
        version: str = "",
    ) -> Any:
        actual_version = version[:-4] if version.endswith(".zip") else version
        # 404 check upfront, **before** constructing the
        # StreamingResponse. Doing the check inside the generator
        # would raise after the 200 status is already on the wire.
        with open_store(settings) as store:
            page_count = len(store.pages.list_for_tech_version(tech, actual_version))
        if page_count == 0:
            return problem_response(
                404,
                "Not Found",
                f"no pages for ({tech}, {actual_version})",
                instance=f"/v1/corpus/{tech}/{actual_version}",
            )
        return StreamingResponse(
            corpus_zip_stream(settings, tech, actual_version),
            headers=Headers(
                {
                    "content-type": "application/zip",
                    "content-disposition": (f'attachment; filename="{tech}-{actual_version}.zip"'),
                    "cache-control": "no-store",
                }
            ),
            media_type="application/zip",
        )

    include_v1()


__all__ = ["install", "corpus_zip_stream"]
