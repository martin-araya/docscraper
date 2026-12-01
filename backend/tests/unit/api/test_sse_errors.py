"""Tests for the SSE helper used by ``GET /v1/errors/stream`` (Phase 41)."""

from __future__ import annotations

import asyncio
from datetime import UTC, datetime
from pathlib import Path

import pytest

from docscraper.api.sse import decode_event_id, encode_event_id, stream_errors
from docscraper.core.config import Settings
from docscraper.store.connection import Store
from docscraper.store.errors import ErrorRecord


@pytest.fixture
def settings(tmp_path: Path) -> Settings:
    return Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
    )


def _seed(store: Store, *, error_id: str, fingerprint: str, message: str = "boom") -> str:
    record, _ = store.errors.upsert_by_fingerprint(
        fingerprint=fingerprint,
        category="network",
        stage="fetch",
        severity="error",
        exception_type="NetworkError",
        message=message,
        ts=datetime.now(UTC),
        new_id=error_id,
    )
    return record.id


# ---------------------------------------------------------------------------
# encode / decode roundtrip
# ---------------------------------------------------------------------------


def test_encode_decode_event_id_roundtrip() -> None:
    record = ErrorRecord(
        id="err-1",
        fingerprint="abcdef0123456789",
        category="x",
        stage="y",
        severity="error",
        tech=None,
        version=None,
        url=None,
        url_pattern=None,
        adapter=None,
        run_id=None,
        job_id=None,
        exception_type="X",
        message="m",
        stack=None,
        context_json="{}",
        sample_path=None,
        first_seen=datetime(2026, 10, 11, tzinfo=UTC),
        last_seen=datetime(2026, 10, 11, 12, 0, tzinfo=UTC),
        count=1,
        status="open",
        note=None,
    )
    encoded = encode_event_id(record)
    decoded = decode_event_id(encoded)
    assert decoded is not None
    assert decoded[0] == record.last_seen.isoformat()
    assert decoded[1] == record.id


def test_decode_event_id_rejects_garbage() -> None:
    assert decode_event_id("") is None
    assert decode_event_id("no-pipe") is None
    assert decode_event_id("|missing-left") is None
    assert decode_event_id("missing-right|") is None


# ---------------------------------------------------------------------------
# stream_errors generator
# ---------------------------------------------------------------------------


@pytest.mark.asyncio
async def test_stream_errors_yields_initial_rows(settings: Settings) -> None:
    """Without a cursor, the generator starts at "now" so the
    initial subscription doesn't dump the entire history. We
    therefore test the "with cursor" path: subscribe to errors
    that have already happened by setting ``last_event_id`` to
    "0" (a sentinel)."""
    store = Store.open(settings.db_path)
    try:
        _seed(store, error_id="err-1", fingerprint="fp-1", message="first")
        _seed(store, error_id="err-2", fingerprint="fp-2", message="second")
    finally:
        store.close()
    # Use last_event_id = "0" sentinel: the helper treats
    # unparseable cursors as "from now", so we use a real
    # timestamp from before the rows were inserted.
    cursor = "2020-01-01T00:00:00+00:00|none"
    chunks: list[str] = []
    async for chunk in stream_errors(settings, cursor):
        chunks.append(chunk)
    # We expect at least one ``event: error`` chunk.
    assert any("event: error" in c for c in chunks)
    # And at least one of our IDs appears in the data.
    assert any('"err-1"' in c or '"err-2"' in c for c in chunks)


@pytest.mark.asyncio
async def test_stream_errors_emits_heartbeat(settings: Settings) -> None:
    """A subscription with no new errors still produces a
    keepalive comment within the heartbeat window.
    """
    # Set a far-future cursor so the helper sees no new rows.
    cursor = "2099-01-01T00:00:00+00:00|none"
    gen = stream_errors(settings, cursor)
    # We don't want to wait 60s for the idle timeout; instead
    # we just consume one chunk and check the shape. With a
    # far-future cursor, the first iteration sees no new rows
    # and immediately yields a keepalive.
    first = await gen.__anext__()
    # The keepalive chunk is a comment line beginning with ``:``.
    assert first.startswith(": ")
    await gen.aclose()
