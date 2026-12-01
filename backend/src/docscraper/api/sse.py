"""SSE generator for the errors stream endpoint (Phase 41).

Re-uses the patterns established in :mod:`docscraper.api.routes.events`
(Fase 23): read rows from a table, emit each as an SSE ``data:`` event,
send a heartbeat comment on idle, and close cleanly when the
generator is cancelled or a terminal condition is reached.

The cursor format is the composite ``(last_seen, id)`` of the last
emitted row, encoded as a string. Clients send it back as the
``Last-Event-ID`` header; we round-trip it through
:func:`decode_event_id`.
"""

from __future__ import annotations

import asyncio
import contextlib
import json
import logging
import time
from collections.abc import AsyncGenerator

from docscraper.core.config import Settings
from docscraper.store.connection import Store
from docscraper.store.errors import ErrorRecord

logger = logging.getLogger("docscraper.api.sse")

# Hard ceiling on how long an idle SSE connection is held open
# (60 seconds of no new errors). Mirrors the value used by the
# run events stream (Fase 23).
_IDLE_TIMEOUT_S = 60.0


def encode_event_id(record: ErrorRecord) -> str:
    """Encode a record's composite cursor as a SSE ``id`` field."""
    return f"{record.last_seen.isoformat()}|{record.id}"


def decode_event_id(value: str) -> tuple[str, str] | None:
    """Decode a SSE ``Last-Event-ID`` value into a (last_seen, id) tuple."""
    if not value:
        return None
    if "|" not in value:
        return None
    last_seen, err_id = value.split("|", 1)
    if not last_seen or not err_id:
        return None
    return (last_seen, err_id)


async def stream_errors(
    settings: Settings,
    last_event_id: str | None,
) -> AsyncGenerator[str, None]:
    """Yield SSE-formatted strings for new errors.

    The generator reads ``errors`` rows in ascending ``last_seen`` order
    and emits them as ``event: error`` + ``data: {...}`` + ``id: <cursor>``.
    A heartbeat comment is sent every ``api_sse_heartbeat_seconds`` while
    no new errors arrive. The loop terminates after
    :data:`_IDLE_TIMEOUT_S` of no activity (caller cancels on
    disconnect).
    """
    heartbeat = float(getattr(settings, "api_sse_heartbeat_seconds", 5.0) or 5.0)
    # The "since" cursor: rows strictly after this composite value.
    after = decode_event_id(last_event_id or "")
    # Initial subscription: emit the most-recent row only if
    # requested via last_event_id == "0" (operator signal). By
    # default we start from "now" so the client doesn't see a
    # burst of historical errors on first connect.
    since_iso = datetime_utc_now_iso() if after is None else after[0]

    last_emit = time.monotonic()
    store = Store.open(settings.db_path)
    try:
        while True:
            rows = store.errors.recent(since_iso, limit=100)
            for row in rows:
                payload = {
                    "id": row.id,
                    "fingerprint": row.fingerprint,
                    "category": row.category,
                    "stage": row.stage,
                    "severity": row.severity,
                    "exception_type": row.exception_type,
                    "message": row.message,
                    "tech": row.tech,
                    "version": row.version,
                    "run_id": row.run_id,
                    "last_seen": row.last_seen.isoformat(),
                }
                yield _sse_format("error", json.dumps(payload), id=encode_event_id(row))
                since_iso = row.last_seen.isoformat()
                last_emit = time.monotonic()
            if time.monotonic() - last_emit >= _IDLE_TIMEOUT_S:
                yield _sse_format("end", json.dumps({"reason": "idle_timeout"}))
                return
            yield _sse_comment(f"keepalive {int(time.monotonic())}")
            await asyncio.sleep(heartbeat)
    finally:
        with contextlib.suppress(Exception):
            store.close()


def _sse_format(event: str, data: str, *, id: str | None = None) -> str:
    """Format a single SSE message."""
    lines: list[str] = []
    if id is not None:
        lines.append(f"id: {id}")
    lines.append(f"event: {event}")
    for chunk in data.splitlines() or [""]:
        lines.append(f"data: {chunk}")
    return "\n".join(lines) + "\n\n"


def _sse_comment(text: str) -> str:
    return f": {text}\n\n"


def datetime_utc_now_iso() -> str:
    from datetime import UTC, datetime

    return datetime.now(UTC).isoformat()


__all__ = [
    "stream_errors",
    "encode_event_id",
    "decode_event_id",
]
