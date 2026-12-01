"""Ad-hoc scraping routes for links and file uploads (Fase 63).

Routes
------
* ``POST /v1/runs/links`` — Enqueue an ad-hoc run for arbitrary URLs.
* ``POST /v1/runs/upload-links`` — Enqueue an ad-hoc run from an uploaded .txt or .md file.

Note: this module does NOT use ``from __future__ import annotations``
because Robyn's pydantic detection (``inspect.isclass(ann)``) requires
annotations to be real class objects, not strings.
"""

import json
import logging
import re
from typing import Any

from robyn import Request, Response, Robyn

from docscraper.api.deps import open_store
from docscraper.api.errors import problem_response
from docscraper.api.router_helper import make_router
from docscraper.api.schemas.adhoc import AdhocRunResponse, CreateAdhocLinksRequest
from docscraper.core.config import Settings
from docscraper.discover.file_links import parse_direct_urls, parse_links_source
from docscraper.pipeline import enqueue_adhoc_run

logger = logging.getLogger("docscraper.api.adhoc")


def _json_response(status: int, payload: Any) -> Response:
    body = json.dumps(payload, default=str)
    return Response(
        status_code=status,
        body=body,
        headers={"content-type": "application/json"},
    )


def install(app: Robyn, settings: Settings) -> None:
    """Register ad-hoc link ingestion routes on ``app``."""
    v1, include_v1 = make_router(app, prefix="/v1")

    # ---- POST /v1/runs/links --------------------------------------------

    @v1.post(
        "/runs/links",
        openapi_tags=["runs"],
        openapi_name="create_adhoc_links_run",
        status_code=202,
    )  # type: ignore[untyped-decorator]
    def _create_links_run(request: Request, body: CreateAdhocLinksRequest) -> Response:
        raw_urls = body.urls
        if not raw_urls:
            return problem_response(
                422,
                "validation_error",
                "urls list must not be empty",
                instance="/v1/runs/links",
                settings=settings,
            )

        parsed = parse_direct_urls(raw_urls)
        if not parsed.links:
            err_details = [{"raw": err.raw_line, "error": err.error} for err in parsed.errors]
            return problem_response(
                422,
                "invalid_links",
                "No valid http/https URLs found in request",
                instance="/v1/runs/links",
                errors=err_details,
                settings=settings,
            )

        tech = body.tech or "adhoc"
        with open_store(settings) as store:
            run, pages, jobs = enqueue_adhoc_run(
                store,
                parsed.links,
                tech=tech,
                name=body.name,
                render_js=body.render_js,
                limit=body.limit,
                source_type="direct",
            )

        total = len(raw_urls)
        valid = len(pages)
        rejected = total - valid

        resp = AdhocRunResponse(
            run_id=run.id,
            total_links=total,
            valid_links=valid,
            rejected_links=rejected if rejected >= 0 else 0,
            status="accepted",
            tech=run.tech,
            enqueued_jobs=len(jobs),
        )
        return _json_response(202, resp.model_dump(mode="json"))

    # ---- POST /v1/runs/upload-links -------------------------------------

    @v1.post(
        "/runs/upload-links",
        openapi_tags=["runs"],
        openapi_name="upload_links_run",
        status_code=202,
    )  # type: ignore[untyped-decorator]
    def _upload_links_run(request: Request) -> Response:
        filename = "links.txt"
        file_bytes: bytes | None = None

        if hasattr(request, "files") and isinstance(request.files, dict) and request.files:
            for fname, val in request.files.items():
                if isinstance(val, tuple):
                    filename = val[0] or fname or "links.txt"
                    file_bytes = (
                        val[1]
                        if isinstance(val[1], (bytes, bytearray))
                        else str(val[1]).encode("utf-8")
                    )
                elif isinstance(val, (bytes, bytearray)):
                    filename = fname or "links.txt"
                    file_bytes = bytes(val)
                elif isinstance(val, str):
                    filename = fname or "links.txt"
                    file_bytes = val.encode("utf-8")
                break

        if file_bytes is None and hasattr(request, "body") and request.body:
            body_val = request.body
            if isinstance(body_val, str):
                raw_bytes = body_val.encode("utf-8")
            elif isinstance(body_val, (bytes, bytearray)):
                raw_bytes = bytes(body_val)
            else:
                raw_bytes = b""

            cd = request.headers.get("content-disposition") or ""
            if "filename=" in cd:
                m = re.search(r'filename=["\']?([^"\';\r\n]+)', cd)
                if m:
                    filename = m.group(1).strip()

            # Handle basic multipart boundary extraction if present in raw body
            content_type = request.headers.get("content-type") or ""
            if "multipart/form-data" in content_type and b"------" in raw_bytes:
                # Find body payload after headers delimiter \r\n\r\n
                header_delim = b"\r\n\r\n"
                delim_idx = raw_bytes.find(header_delim)
                if delim_idx != -1:
                    preamble = raw_bytes[:delim_idx].decode("utf-8", errors="replace")
                    m = re.search(r'filename=["\']?([^"\';\r\n]+)', preamble)
                    if m:
                        filename = m.group(1).strip()
                    payload_part = raw_bytes[delim_idx + len(header_delim) :]
                    boundary_idx = payload_part.find(b"\r\n--")
                    file_bytes = payload_part[:boundary_idx] if boundary_idx != -1 else payload_part
                else:
                    file_bytes = raw_bytes
            else:
                file_bytes = raw_bytes

        if file_bytes is None or not file_bytes.strip():
            return problem_response(
                422,
                "missing_file",
                "No file or content uploaded in request",
                instance="/v1/runs/upload-links",
                settings=settings,
            )

        # Decode content
        text_content = file_bytes.decode("utf-8", errors="replace")

        # Query / form parameters
        query: Any = request.query_params or {}
        form: Any = getattr(request, "form_data", {}) or {}

        tech_param = query.get("tech", "") if hasattr(query, "get") else ""
        form_tech = form.get("tech", "") if hasattr(form, "get") else ""
        tech = tech_param or form_tech or "adhoc"

        q_rjs = query.get("render_js", "") if hasattr(query, "get") else ""
        f_rjs = form.get("render_js", "") if hasattr(form, "get") else ""
        render_js_val = str(q_rjs or f_rjs or "").lower()
        render_js = render_js_val in ("true", "1", "yes")

        q_name = query.get("name", "") if hasattr(query, "get") else ""
        f_name = form.get("name", "") if hasattr(form, "get") else ""
        name = q_name or f_name or filename

        parsed = parse_links_source(filename, content=text_content)
        if not parsed.links:
            err_details = [
                {"line": err.line_number, "raw": err.raw_line, "error": err.error}
                for err in parsed.errors
            ]
            return problem_response(
                422,
                "no_valid_links",
                f"No valid URLs found in uploaded {filename}",
                instance="/v1/runs/upload-links",
                errors=err_details,
                settings=settings,
            )

        with open_store(settings) as store:
            run, pages, jobs = enqueue_adhoc_run(
                store,
                parsed.links,
                tech=tech,
                name=name,
                render_js=render_js,
                source_type="file",
            )

        resp = AdhocRunResponse(
            run_id=run.id,
            total_links=parsed.total_lines_read or (len(parsed.links) + len(parsed.errors)),
            valid_links=len(pages),
            rejected_links=len(parsed.errors),
            status="accepted",
            tech=run.tech,
            enqueued_jobs=len(jobs),
        )
        return _json_response(202, resp.model_dump(mode="json"))

    include_v1()
