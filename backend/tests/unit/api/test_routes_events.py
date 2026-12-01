"""Tests for the SSE events endpoint (Phase 23).

The Robyn 0.88 ``TestClient`` does not support streaming responses
yet, so these tests drive :func:`stream_events` directly via
``asyncio``. The integration E2E (subprocess + curl) lives in
``tests/integration/api/test_sse_e2e.py`` (Fase 26).
"""

from __future__ import annotations

import asyncio
import json
from typing import Any

import pytest

from docscraper.api import create_app
from docscraper.api.routes.events import stream_events
from docscraper.core.config import Settings
from docscraper.core.models import (
    Event,
    EventLevel,
    EventType,
    Run,
    RunStatus,
    new_id,
    utcnow,
)
from docscraper.store.connection import Store


def _seed_run(
    store: Store,
    *,
    status: RunStatus = RunStatus.RUNNING,
) -> Run:
    run = Run(
        id=new_id(),
        tech="actix",
        version="1.0",
        stages=[],
        status=status,
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    store.runs.create(run)
    return run


def _seed_event(
    store: Store,
    run_id: str,
    *,
    type: EventType = EventType.RUN_STARTED,
    message: str = "hi",
) -> Event:
    event = Event(
        id=new_id(),
        run_id=run_id,
        job_id=None,
        ts=utcnow(),
        level=EventLevel.INFO,
        type=type,
        message=message,
        context={},
    )
    store.events.append(event)
    return event


def _parse_sse(message: str) -> dict[str, str]:
    """Parse an ``SSEMessage`` string into a dict of fields."""
    out: dict[str, str] = {}
    for line in message.splitlines():
        if not line or line.startswith(":"):
            continue
        if ":" in line:
            key, _, value = line.partition(":")
            out[key.strip()] = value.lstrip()
    return out


async def _collect(gen: Any, *, max_messages: int = 50, on_done: Any | None = None) -> list[str]:
    out: list[str] = []
    try:
        async for msg in gen:
            out.append(msg)
            if len(out) >= max_messages:
                await gen.aclose()
                break
    except (StopAsyncIteration, asyncio.CancelledError):
        pass
    return out


# ---------------------------------------------------------------------------
# async generator unit tests
# ---------------------------------------------------------------------------


async def test_stream_events_yields_events_in_order(api_settings: Settings) -> None:
    store = Store.open(api_settings.db_path)
    try:
        run = _seed_run(store)
        e1 = _seed_event(store, run.id, type=EventType.RUN_STARTED, message="start")
        e2 = _seed_event(store, run.id, type=EventType.PAGE_SCRAPED, message="scraped")
        e3 = _seed_event(store, run.id, type=EventType.RUN_FINISHED, message="done")
    finally:
        store.close()

    async def _no_sleep(_: float) -> None:
        return None

    # Mark the run as terminal AFTER seeding so the generator emits
    # the 3 events and then closes with the ``end`` marker.
    store = Store.open(api_settings.db_path)
    store.runs.update_status(run.id, RunStatus.SUCCEEDED)
    store.close()

    gen = stream_events(api_settings, run.id, sleep=_no_sleep)
    messages = await _collect(gen)

    assert len(messages) == 4
    parsed = [_parse_sse(m) for m in messages]
    assert parsed[0]["id"] == e1.id
    assert parsed[1]["id"] == e2.id
    assert parsed[2]["id"] == e3.id
    assert parsed[3]["event"] == "end"
    assert parsed[0]["event"] == EventType.RUN_STARTED.value
    assert parsed[1]["event"] == EventType.PAGE_SCRAPED.value
    payload = json.loads(parsed[0]["data"])
    assert payload["message"] == "start"
    assert payload["type"] == "run_started"


async def test_stream_events_respects_last_event_id(api_settings: Settings) -> None:
    store = Store.open(api_settings.db_path)
    try:
        run = _seed_run(store)
        e1 = _seed_event(store, run.id, type=EventType.RUN_STARTED, message="first")
        e2 = _seed_event(store, run.id, type=EventType.PAGE_SCRAPED, message="second")
    finally:
        store.close()

    # Mark terminal after seeding so the generator closes after the
    # filtered events have been emitted.
    store = Store.open(api_settings.db_path)
    store.runs.update_status(run.id, RunStatus.SUCCEEDED)
    store.close()

    async def _no_sleep(_: float) -> None:
        return None

    gen = stream_events(api_settings, run.id, since_id=e1.id, sleep=_no_sleep)
    messages = await _collect(gen)

    parsed = [_parse_sse(m) for m in messages]
    assert len(parsed) == 2
    assert parsed[0]["id"] == e2.id
    assert parsed[1]["event"] == "end"


async def test_stream_events_terminates_when_run_finished(api_settings: Settings) -> None:
    store = Store.open(api_settings.db_path)
    try:
        run = _seed_run(store, status=RunStatus.SUCCEEDED)
        _seed_event(store, run.id, type=EventType.RUN_STARTED, message="go")
    finally:
        store.close()

    async def _no_sleep(_: float) -> None:
        return None

    gen = stream_events(api_settings, run.id, sleep=_no_sleep)
    messages = await _collect(gen)

    parsed = [_parse_sse(m) for m in messages]
    assert len(parsed) == 2
    assert parsed[0]["event"] == EventType.RUN_STARTED.value
    assert parsed[1]["event"] == "end"
    end_data = json.loads(parsed[1]["data"])
    assert end_data["status"] == "succeeded"


async def test_stream_events_missing_run_returns_error_event(api_settings: Settings) -> None:
    async def _no_sleep(_: float) -> None:
        return None

    gen = stream_events(api_settings, "does-not-exist", sleep=_no_sleep)
    messages = await _collect(gen)

    parsed = [_parse_sse(m) for m in messages]
    assert len(parsed) == 1
    assert parsed[0]["event"] == "error"
    payload = json.loads(parsed[0]["data"])
    assert payload["error"] == "not_found"


async def test_stream_events_emits_heartbeat(api_settings: Settings) -> None:
    s = api_settings.model_copy(
        update={"api_sse_heartbeat_seconds": 0.05, "api_sse_idle_sleep_seconds": 0.05}
    )
    store = Store.open(s.db_path)
    try:
        run = _seed_run(store, status=RunStatus.RUNNING)
    finally:
        store.close()

    sleep_calls = {"n": 0}

    async def _sleep_then_stop(_: float) -> None:
        sleep_calls["n"] += 1
        if sleep_calls["n"] > 1:
            # Simulate the consumer ending the iteration.
            return
        return None

    gen = stream_events(s, run.id, sleep=_sleep_then_stop)
    out: list[str] = []

    # Drive the generator a few iterations, then aclose.
    for _ in range(5):
        try:
            out.append(await gen.__anext__())
        except StopAsyncIteration:
            break
    await gen.aclose()

    assert any(": heartbeat" in m for m in out)


# ---------------------------------------------------------------------------
# route registration smoke
# ---------------------------------------------------------------------------


def test_events_route_registered(api_settings: Settings) -> None:
    app = create_app(api_settings)
    paths = [getattr(r, "route", "") for r in app.router.get_routes()]
    assert any("/v1/runs/:run_id/events" in p for p in paths)
