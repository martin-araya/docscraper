"""Errors audit endpoints (Phase 41 — Bloque K, generalised in Fase 48).

Routes:

* ``GET    /v1/errors``                    filtered list (cursor pagination)
* ``GET    /v1/errors/:id``                detail + recent occurrences
* ``PATCH  /v1/errors/:id``                update status / note
* ``GET    /v1/errors/stats``               grouped counters + top fingerprints
* ``GET    /v1/errors/export.ndjson``       NDJSON stream of every error
* ``GET    /v1/errors/stream``              SSE of new errors (scope ``errors``)
* ``GET    /v1/errors/:id/sample``          download the gzipped sample
* ``POST   /v1/errors/:id/promote-fixture`` sample → ``tests/fixtures/<tech>/<name>.html``
* ``POST   /v1/errors/client``              frontend-reported exception

This module does NOT use ``from __future__ import annotations``
because Robyn's path/query parameter resolver (and the Pydantic
body detection) needs real class objects, not string annotations.
"""

import json
import logging
from collections.abc import AsyncGenerator
from datetime import UTC, datetime
from typing import Any

from robyn import Headers, Response, Robyn
from robyn.responses import SSEResponse, StreamingResponse

from docscraper.api.auth_stream import STREAM_TOKEN_PREFIX, get_stream_signer
from docscraper.api.deps import open_store
from docscraper.api.fixtures import PromoteError, promote_sample_to_fixture
from docscraper.api.router_helper import make_router
from docscraper.api.schemas.errors import (
    ClientErrorRequest,
    ErrorPatchRequest,
    ErrorStatsResponse,
    PromoteFixtureRequest,
    PromoteFixtureResponse,
)
from docscraper.api.sse import stream_errors
from docscraper.core.config import Settings
from docscraper.core.fingerprint import fingerprint, normalize_url

logger = logging.getLogger("docscraper.api.errors")

_VALID_ERROR_STATUSES = {"open", "ack", "ignored", "resolved"}


def _authorize_errors_stream_token(settings: Settings, request: Any) -> tuple[bool, str | None]:
    """Validate a ``?token=st_...`` query parameter for ``/v1/errors/stream``.

    Returns ``(authorized, reason)``. ``authorized=False`` means the
    caller should receive 401. A bearer token in the
    ``Authorization`` header is enforced upstream by the auth
    middleware; this helper only inspects the ``?token=`` query
    parameter when one is present.
    """
    try:
        qp = request.query_params
    except Exception:
        qp = None
    if qp is None:
        return True, None
    token_raw = qp.get("token", None)
    if not token_raw:
        return True, None
    if settings.api_token and token_raw == settings.api_token:
        return False, "stream token required in query parameter"
    if not token_raw.startswith(STREAM_TOKEN_PREFIX):
        return False, "stream token has the wrong format"
    signer = get_stream_signer(settings)
    claims = signer.verify(token_raw)
    if claims is None:
        return False, "stream token is invalid or expired"
    if claims.scope != "errors":
        return False, f"stream token scope {claims.scope!r} not valid for this endpoint"
    return True, None


def _json(status: int, payload: Any) -> Response:
    return Response(
        status_code=status,
        body=json.dumps(payload, default=str),
        headers={"content-type": "application/json"},
    )


def _bad_request(detail: str) -> Response:
    return _json(400, {"error": "bad_request", "detail": detail})


def _not_found(detail: str) -> Response:
    return _json(404, {"error": "not_found", "detail": detail})


def _conflict(detail: str) -> Response:
    return _json(409, {"error": "conflict", "detail": detail})


def _encode_cursor(last_seen: str, err_id: str) -> str:
    """Build the opaque cursor returned to the client."""
    import base64

    raw = f"{last_seen}|{err_id}".encode()
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def _decode_cursor(value: str) -> tuple[str, str] | None:
    """Reverse of :func:`_encode_cursor`. Returns ``None`` on garbage input."""
    import base64

    if not value:
        return None
    padding = "=" * (-len(value) % 4)
    try:
        raw = base64.urlsafe_b64decode(value + padding).decode("utf-8")
    except (ValueError, UnicodeDecodeError):
        return None
    if "|" not in raw:
        return None
    last_seen, err_id = raw.split("|", 1)
    if not last_seen or not err_id:
        return None
    return (last_seen, err_id)


def install(app: Robyn, settings: Settings) -> None:
    """Register all ``/v1/errors*`` routes on ``app``.

    Robyn matches routes in registration order, so the
    static-path routes (``/stats``, ``/stream``, ``/export.ndjson``,
    ``/client``) MUST be registered **before** the
    parameterised ``/:error_id`` routes; otherwise ``stats``
    gets matched as ``error_id`` and the 404 handler kicks in.
    """

    v1, include_v1 = make_router(app, prefix="/v1")

    # ------------------------------------------------------------ static paths
    # (must come before the /:error_id routes)

    @v1.get("/errors", openapi_tags=["errors"], openapi_name="list_errors", status_code=200)  # type: ignore[untyped-decorator]
    def _list_errors(
        category: str = "",
        stage: str = "",
        severity: str = "",
        status: str = "",
        tech: str = "",
        version: str = "",
        run_id: str = "",
        adapter: str = "",
        since: str = "",
        q: str = "",
        limit: int = 50,
        cursor: str = "",
    ) -> Response:
        try:
            cap = max(1, min(int(settings.api_pages_max_limit), int(limit)))
        except (TypeError, ValueError):
            return _bad_request(f"invalid limit: {limit!r}")
        if status and status not in _VALID_ERROR_STATUSES:
            return _bad_request(
                f"invalid status {status!r}; expected one of {sorted(_VALID_ERROR_STATUSES)}"
            )
        after = _decode_cursor(cursor) if cursor else None
        with open_store(settings) as store:
            rows = store.errors.list(
                category=category or None,
                stage=stage or None,
                severity=severity or None,
                status=status or None,
                tech=tech or None,
                version=version or None,
                run_id=run_id or None,
                adapter=adapter or None,
                since=since or None,
                q=q or None,
                limit=cap,
                after=after,
            )
        next_cursor = (
            _encode_cursor(rows[-1].last_seen.isoformat(), rows[-1].id)
            if len(rows) == cap
            else None
        )
        return _json(
            200,
            {
                "items": [r.model_dump(mode="json") for r in rows],
                "next_cursor": next_cursor,
            },
        )

    @v1.get("/errors/stats", openapi_tags=["errors"], openapi_name="error_stats", status_code=200)  # type: ignore[untyped-decorator]
    def _stats(
        since: str = "",
        tech: str = "",
        run_id: str = "",
    ) -> Response:
        with open_store(settings) as store:
            payload = ErrorStatsResponse(
                by_category=store.errors.stats(
                    group_by="category",
                    since=since or None,
                    tech=tech or None,
                    run_id=run_id or None,
                ),
                by_stage=store.errors.stats(
                    group_by="stage", since=since or None, tech=tech or None, run_id=run_id or None
                ),
                by_tech=store.errors.stats(
                    group_by="tech", since=since or None, tech=tech or None, run_id=run_id or None
                ),
                by_severity=store.errors.stats(
                    group_by="severity",
                    since=since or None,
                    tech=tech or None,
                    run_id=run_id or None,
                ),
                top_fingerprints=store.errors.top_fingerprints(since=since or None, limit=10),
            )
        return _json(200, payload.model_dump())

    @v1.get(
        "/errors/export.ndjson",
        openapi_tags=["errors"],
        openapi_name="error_export_ndjson",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    async def _export_ndjson(
        category: str = "",
        stage: str = "",
        severity: str = "",
        status: str = "",
        tech: str = "",
        version: str = "",
        run_id: str = "",
    ) -> Any:
        # Build the streaming generator first; the cursor lives
        # inside ``open_store``'s context manager which Robyn keeps
        # alive while iterating the StreamingResponse.
        async def _gen() -> AsyncGenerator[bytes, None]:
            with open_store(settings) as store:
                for record in store.errors.iter_for_export(
                    category=category or None,
                    stage=stage or None,
                    severity=severity or None,
                    status=status or None,
                    tech=tech or None,
                    version=version or None,
                    run_id=run_id or None,
                    batch=500,
                ):
                    line = json.dumps(record.model_dump(mode="json"), default=str).encode("utf-8")
                    yield line + b"\n"

        return StreamingResponse(
            _gen(),
            headers=Headers(
                {
                    "content-type": "application/x-ndjson",
                    "content-disposition": (
                        f'attachment; filename="errors-{datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")}.ndjson"'
                    ),
                    "cache-control": "no-store",
                }
            ),
            media_type="application/x-ndjson",
        )

    @v1.get(
        "/errors/stream", openapi_tags=["errors"], openapi_name="error_stream_sse", status_code=200
    )  # type: ignore[untyped-decorator]
    async def _stream(request: Any) -> Any:
        ok, reason = _authorize_errors_stream_token(settings, request)
        if not ok:
            return _json(
                401, {"error": "unauthorized", "detail": reason or "stream token rejected"}
            )
        last_event_id = request.headers.get("last-event-id") or ""
        try:
            return SSEResponse(stream_errors(settings, last_event_id))
        except Exception as exc:  # pragma: no cover - defensive
            logger.warning("failed to start errors SSE: %s", exc)
            return _json(500, {"error": "internal_error", "detail": str(exc)})

    @v1.post(
        "/errors/client", openapi_tags=["errors"], openapi_name="post_client_error", status_code=201
    )  # type: ignore[untyped-decorator]
    def _client_error(body: ClientErrorRequest, request: Any) -> Response:
        from datetime import UTC, datetime

        # Build a DocscraperError-like exception so the existing
        # capture path dedupes correctly (the fingerprint is
        # category=client, stage=client, exception_type=<kind>,
        # normalised message).
        context_json = body.context or {}
        message = f"[client] {body.kind}: {body.message}"
        url = body.url
        fp = fingerprint(
            category="client",
            stage="client",
            exception_type=body.kind,
            message=message,
            url_pattern=url or "",
        )
        from docscraper.core.models import new_id

        error_id = new_id()
        with open_store(settings) as store:
            store.errors.upsert_by_fingerprint(
                fingerprint=fp,
                category="client",
                stage="client",
                severity=body.severity,
                exception_type=body.kind,
                message=message,
                stack=body.stack,
                context={"context": context_json},
                ts=datetime.now(UTC),
                url=url,
                url_pattern=normalize_url(url) if url else None,
                new_id=error_id,
            )
            store.errors.record_occurrence(
                error_id=error_id,
                ts=datetime.now(UTC),
            )
            rec = store.errors.get(error_id)
        if rec is None:
            return _json(500, {"error": "internal_error", "detail": "client error not persisted"})
        return _json(201, rec.model_dump(mode="json"))

    # ------------------------------------------------------------ /:error_id

    @v1.get("/errors/:error_id", openapi_tags=["errors"], openapi_name="get_error", status_code=200)  # type: ignore[untyped-decorator]
    def _get_error(error_id: str) -> Response:
        with open_store(settings) as store:
            rec = store.errors.get(error_id)
            if rec is None:
                return _not_found(f"error {error_id} not found")
            occurrences = store.errors.list_occurrences(error_id, limit=50)
        return _json(
            200,
            {
                "error": rec.model_dump(mode="json"),
                "occurrences": [o.model_dump(mode="json") for o in occurrences],
            },
        )

    @v1.patch(
        "/errors/:error_id", openapi_tags=["errors"], openapi_name="patch_error", status_code=200
    )  # type: ignore[untyped-decorator]
    def _patch_error(error_id: str, body: ErrorPatchRequest) -> Response:
        with open_store(settings) as store:
            rec = store.errors.get(error_id)
            if rec is None:
                return _not_found(f"error {error_id} not found")
            store.errors.set_status(error_id, body.status, note=body.note)
            rec = store.errors.get(error_id) or rec
        return _json(200, rec.model_dump(mode="json"))

    @v1.get(
        "/errors/:error_id/sample",
        openapi_tags=["errors"],
        openapi_name="get_error_sample",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _sample(error_id: str) -> Response:
        from pathlib import Path

        with open_store(settings) as store:
            rec = store.errors.get(error_id)
            if rec is None:
                return _not_found(f"error {error_id} not found")
            if not rec.sample_path:
                return _not_found("this error has no sample attached")
            path = Path(rec.sample_path)
            if not path.is_file():
                return _not_found(f"sample file missing: {path}")
            data = path.read_bytes()
        # Re-encode so the response is a fresh copy of the bytes.
        is_html = ".html" in path.name
        content_type = "text/html" if is_html else "text/markdown"
        return Response(
            status_code=200,
            body=data,
            headers={
                "content-type": content_type,
                "content-encoding": "gzip",
                "content-disposition": f'attachment; filename="{path.name}"',
            },
        )

    @v1.post(
        "/errors/:error_id/promote-fixture",
        openapi_tags=["errors"],
        openapi_name="promote_error_fixture",
        status_code=201,
    )  # type: ignore[untyped-decorator]
    def _promote(error_id: str, body: PromoteFixtureRequest) -> Response:
        with open_store(settings) as store:
            rec = store.errors.get(error_id)
            if rec is None:
                return _not_found(f"error {error_id} not found")
            if not rec.sample_path:
                return _not_found("this error has no sample attached")
            sample_path = rec.sample_path
        try:
            result = promote_sample_to_fixture(
                sample_path=sample_path,
                tech=body.tech,
                name=body.name,
                target_dir=body.target_dir,
                force=body.force,
            )
        except PromoteError as exc:
            status = int(getattr(exc, "status", 400) or 400)
            return _json(
                status,
                {
                    "error": type(exc).__name__.lower(),
                    "detail": str(exc),
                    "context": getattr(exc, "context", None) or {},
                },
            )
        return _json(201, PromoteFixtureResponse(**result).model_dump())

    include_v1()


__all__ = ["install"]
