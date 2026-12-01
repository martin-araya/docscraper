"""SSE endpoint for live run progress (Phase 23, 38, Fase 48).

Exposes ``GET /v1/runs/{run_id}/events`` as a Server-Sent Events
stream backed by :class:`EventRepository`. The handler returns a
:class:`robyn.responses.SSEResponse` whose content is an async
generator that:

* reads events for the run (filtered by ``Last-Event-ID`` when the
  client reconnects),
* yields each event as a JSON ``data:`` payload,
* emits a comment-only heartbeat at
  ``Settings.api_sse_heartbeat_seconds`` intervals to keep the
  connection alive,
* closes when the run reaches a terminal state (``succeeded``,
  ``failed`` or ``cancelled``) by emitting an ``event: end`` message
  before returning.

Authentication (Phase 38, generalised in Fase 48):

* The bearer token in ``Authorization`` is accepted as before.
* A short-lived stream token (issued by
  ``POST /v1/auth/stream-token``) can be passed via the
  ``?token=st_...`` query parameter so ``EventSource`` (which
  cannot set custom headers) can connect.
* The main ``api_token`` is **never** accepted via the query
  string; only tokens with the ``st_`` prefix go through that
  path.
* Tokens whose ``scope`` is not ``run:<run_id>`` are rejected
  (Fase 48 — scope-based authorisation). A token issued for
  ``errors`` or ``export:abc`` is refused here even if the
  signature is valid.

Note: this module does NOT use ``from __future__ import annotations``
because Robyn's path-parameter resolver needs real class objects in
handler signatures, not string annotations.
"""

import asyncio
import contextlib
import json
import logging
import time
from collections.abc import AsyncGenerator
from typing import Any

from robyn import Request, Response, Robyn
from robyn.responses import SSEMessage, SSEResponse

from docscraper.api.auth_stream import STREAM_TOKEN_PREFIX, get_stream_signer
from docscraper.api.deps import open_store
from docscraper.api.router_helper import make_router
from docscraper.api.schemas.events import EventMessage
from docscraper.core.config import Settings
from docscraper.core.models import Event, RunStatus

logger = logging.getLogger("docscraper.api.events")

_TERMINAL = (RunStatus.SUCCEEDED, RunStatus.FAILED, RunStatus.CANCELLED)


def _unauthorized(reason: str) -> Response:
    body = json.dumps(
        {
            "type": "about:blank/unauthorized",
            "title": "unauthorized",
            "status": 401,
            "detail": reason,
        }
    )
    return Response(
        status_code=401,
        body=body,
        headers={"content-type": "application/json", "www-authenticate": "Bearer"},
    )


def _authorize_stream_token(
    settings: Settings, request: Request, run_id: str
) -> tuple[bool, str | None]:
    """Validate a ``?token=st_...`` query parameter for the SSE stream.

    Returns ``(authorized, reason)``. ``authorized=False`` means the
    caller should receive 401; ``reason`` is the human-readable
    detail for the error envelope (never includes the token value).

    Fase 48 — the token must carry scope ``run:<run_id>`` for this
    endpoint. Any other scope (or an unbound ``errors`` token) is
    rejected.
    """
    token_raw = request.query_params.get("token", None)
    if not token_raw:
        return False, "stream token missing"
    # The main ``api_token`` is **only** accepted via the
    # ``Authorization`` header. Refuse to accept it via the query
    # string even when it would otherwise be valid.
    if settings.api_token and token_raw == settings.api_token:
        return False, "stream token required in query parameter"
    if not token_raw.startswith(STREAM_TOKEN_PREFIX):
        return False, "stream token has the wrong format"
    signer = get_stream_signer(settings)
    claims = signer.verify(token_raw)
    if claims is None:
        return False, "stream token is invalid or expired"
    expected_scope = f"run:{run_id}"
    if claims.scope != expected_scope:
        return False, f"stream token scope {claims.scope!r} not valid for this endpoint"
    return True, None


async def stream_events(
    settings: Settings,
    run_id: str,
    since_id: str | None = None,
    *,
    sleep: "Any" = asyncio.sleep,
) -> AsyncGenerator[str, None]:
    """Yield SSE-formatted strings for a run's events.

    Public so unit tests can drive the generator without going through
    the Robyn handler / ``TestClient`` (which currently does not
    support streaming responses).
    """
    cursor: str | None = since_id
    last_heartbeat = time.monotonic()
    # Heartbeat must be > 0; the caller's settings guarantee that.
    heartbeat = max(0.05, settings.api_sse_heartbeat_seconds)
    idle_sleep = max(0.05, settings.api_sse_idle_sleep_seconds)
    # Cap an inner iteration by a smaller of the two intervals so the
    # loop reacts promptly to either a heartbeat tick or a sleep tick.
    poll = min(heartbeat, idle_sleep)

    run_status: RunStatus | None = None
    first_iteration = True
    emitted_any = False
    while True:
        # ---- read new events ------------------------------------------------
        progress_payload = None
        with open_store(settings) as store:
            db_run = store.runs.find_by_id(run_id)
            if db_run is None:
                yield SSEMessage(
                    json.dumps({"error": "not_found", "run_id": run_id}),
                    event="error",
                    id=cursor or "",
                )
                return
            run_status = db_run.status
            events: list[Event] = store.events.list_for_run(run_id, since_id=cursor, limit=100)
            if emitted_any or first_iteration or events:
                with contextlib.suppress(Exception):
                    from docscraper.core.progress import calculate_run_progress

                    prog = calculate_run_progress(store, run_id)
                    progress_payload = prog.model_dump(mode="json")
        for evt in events:
            cursor = evt.id
            payload = EventMessage.from_event(evt).model_dump(mode="json")
            yield SSEMessage(
                json.dumps(payload, default=str),
                event=evt.type.value,
                id=evt.id,
            )
            emitted_any = True

        if progress_payload is not None:
            yield SSEMessage(
                json.dumps(progress_payload, default=str),
                event="progress",
                id=cursor or "",
            )

        # ---- heartbeat ------------------------------------------------------
        now = time.monotonic()
        if now - last_heartbeat >= heartbeat:
            yield ": heartbeat\n\n"
            last_heartbeat = now

        # ---- terminal close -------------------------------------------------
        if run_status in _TERMINAL and (first_iteration or emitted_any):
            yield SSEMessage(
                json.dumps({"status": run_status.value}, default=str),
                event="end",
                id=cursor or "",
            )
            return

        first_iteration = False
        await sleep(poll)


def install(app: Robyn, settings: Settings) -> None:
    """Register ``GET /v1/runs/{run_id}/events`` on ``app``."""

    v1, include_v1 = make_router(app, prefix="/v1")

    @v1.get(
        "/runs/:run_id/events",
        openapi_tags=["runs"],
        openapi_name="run_events_sse",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    async def _events(request: Request, run_id: str) -> Any:
        # ``?token=st_...`` authentication (Phase 38). The bearer
        # path is handled by the regular auth middleware before we
        # get here, so this is purely additive: a client with a
        # valid ``Authorization`` header never needs to send a
        # stream token.
        try:
            qp = request.query_params
        except Exception:
            qp = None
        if qp is not None and qp.get("token", None) is not None:
            ok, reason = _authorize_stream_token(settings, request, run_id)
            if not ok:
                return _unauthorized(reason or "stream token rejected")
        last_id = request.headers.get("last-event-id") or None
        if last_id is not None:
            last_id = last_id.strip() or None
        try:
            return SSEResponse(stream_events(settings, run_id, last_id))
        except Exception as exc:
            logger.warning("failed to start SSE stream: %s", exc)
            return Response(
                status_code=500,
                body=json.dumps({"error": "internal_error", "detail": str(exc)}),
                headers={"content-type": "application/json"},
            )

    # Route is registered above via the SubRouter; no duplicate
    # registration on the parent app.

    include_v1()


__all__ = ["install", "stream_events"]
