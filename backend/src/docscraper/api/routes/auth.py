"""Authentication routes for ephemeral stream tokens (Phase 38, Fase 48).

The frontend (Fase 45) needs to open an SSE connection to
``GET /v1/runs/:id/events`` from a browser. Two options exist:

1. ``fetch`` with ``ReadableStream`` so the bearer token can ride
   on a custom header.
2. ``EventSource``, which only accepts a query string parameter for
   authentication.

This module exposes ``POST /v1/auth/stream-token``: a caller
authenticated with the regular ``api_token`` may exchange it for a
short-lived ``st_...`` token bound to a specific scope
(``run:<id>``/``export:<id>``/``audit:<id>``/``errors``). The SSE
endpoints accept that token via ``?token=`` and validate the
scope against the path (see :mod:`docscraper.api.routes.events`,
:mod:`docscraper.api.routes.errors`,
:mod:`docscraper.api.routes.audit` and
:mod:`docscraper.api.routes.export`).

The endpoint itself sits behind the regular auth middleware (it
needs an ``api_token`` or be in dev mode); it is **not** a public
path.

Note: this module does NOT use ``from __future__ import annotations``
because Robyn's pydantic-body detection (used for the ``body: StreamTokenRequest``
parameter) needs real class objects, not string annotations.
"""

import json
import logging
from typing import Any

from pydantic import ValidationError
from robyn import Request, Response, Robyn

from docscraper.api.auth_stream import (
    STREAM_TOKEN_PREFIX,
    get_stream_signer,
    parse_scope,
)
from docscraper.api.deps import open_store
from docscraper.api.router_helper import make_router
from docscraper.api.schemas.auth import StreamTokenRequest, StreamTokenResponse
from docscraper.core.config import Settings

logger = logging.getLogger("docscraper.api.auth")


def _normalise_scope(req_scope: str | None, req_run_id: str | None) -> str:
    """Return the canonical scope string from a request body.

    Resolves the ``run_id`` shortcut to ``run:<run_id>`` and validates
    the resulting scope format via :func:`parse_scope`. Raises
    :class:`ValueError` with a human-readable message on malformed
    input.
    """
    raw = req_scope if req_scope is not None else f"run:{req_run_id}"
    # ``parse_scope`` raises ``ValueError`` for malformed scopes.
    parse_scope(raw)
    return raw


def _resource_exists(settings: Settings, kind: str, resource_id: str | None) -> bool:
    """Return ``True`` if the resource referenced by the scope exists.

    Run-bound scopes (``run``, ``export``, ``audit``) reference a
    ``run_id``; the run must exist. ``errors`` is resource-free and
    always returns ``True``.
    """
    if kind == "errors":
        return True
    if resource_id is None:
        return False
    with open_store(settings) as store:
        return store.runs.find_by_id(resource_id) is not None


def install(app: Robyn, settings: Settings) -> None:
    """Register ``POST /v1/auth/stream-token`` on ``app``."""

    router, include_router = make_router(app, prefix="/v1/auth")

    @router.post(
        "/stream-token", openapi_tags=["auth"], openapi_name="issue_stream_token", status_code=200
    )  # type: ignore[untyped-decorator]
    def _issue(request: Request, body: StreamTokenRequest) -> Any:
        # Auth happens in middleware (``_auth`` before_request). If
        # we got here, the caller has a valid ``api_token`` (or
        # ``api_token`` is unset in dev).
        try:
            scope = _normalise_scope(body.scope, body.run_id)
        except ValueError as exc:
            return _bad_request(str(exc))

        kind, resource_id = parse_scope(scope)
        if not _resource_exists(settings, kind, resource_id):
            return _not_found(scope)

        signer = get_stream_signer(settings)
        ttl = int(settings.stream_token_ttl_seconds)
        token, expires_at = signer.issue_scope(scope, ttl_seconds=ttl)
        logger.info(
            "issued stream token: scope=%s ttl=%ds prefix=%s",
            scope,
            ttl,
            STREAM_TOKEN_PREFIX,
        )
        return StreamTokenResponse(
            token=token,
            scope=scope,
            expires_at=expires_at,
            ttl_seconds=ttl,
        )

    include_router()


def _bad_request(detail: str) -> Response:
    body = json.dumps(
        {
            "type": "about:blank/bad_request",
            "title": "bad_request",
            "status": 400,
            "detail": detail,
        }
    )
    return Response(
        status_code=400,
        body=body.encode("utf-8"),
        headers={"content-type": "application/json"},
    )


def _not_found(scope: str) -> Response:
    body = json.dumps(
        {
            "type": "about:blank/not_found",
            "title": "not_found",
            "status": 404,
            "detail": f"resource for scope {scope!r} not found",
        }
    )
    return Response(
        status_code=404,
        body=body.encode("utf-8"),
        headers={"content-type": "application/json"},
    )


__all__ = [
    "STREAM_TOKEN_PREFIX",
    "StreamTokenRequest",
    "StreamTokenResponse",
    "install",
]


# Re-exported for tests that import these names from the route module.
_ = (ValidationError,)
