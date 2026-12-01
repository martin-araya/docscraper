"""Shared fixtures for the store unit tests.

The model factories (``make_run``, ``make_job``, ``make_page``,
``make_event``) are exposed both as module-level helpers (used in
``from .conftest import make_run``) and as pytest fixtures (``run``,
``page``, etc.). Tests can pick whichever style reads better.
"""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest

from docscraper.core.models import (
    Event,
    EventLevel,
    EventType,
    Job,
    JobKind,
    JobStatus,
    Page,
    PageStatus,
    Run,
    RunStage,
    RunStatus,
    new_id,
    utcnow,
)
from docscraper.store import Store


@pytest.fixture
def store() -> Iterator[Store]:
    """In-memory store, fresh for every test."""
    s = Store.in_memory()
    try:
        yield s
    finally:
        s.close()


@pytest.fixture
def tmp_store(tmp_path: Path) -> Iterator[Store]:
    """File-backed store under ``tmp_path``, fresh for every test."""
    s = Store.open(tmp_path / "store.sqlite")
    try:
        yield s
    finally:
        s.close()


def make_run(
    tech: str = "react",
    version: str = "19.0",
    *,
    idempotency_key: str | None = None,
    stages: list[RunStage] | None = None,
) -> Run:
    now = utcnow()
    return Run(
        id=new_id(),
        tech=tech,
        version=version,
        stages=stages or list(RunStage),
        force=False,
        limit=None,
        status=RunStatus.QUEUED,
        counters={},
        idempotency_key=idempotency_key,
        created_at=now,
        updated_at=now,
    )


def make_job(
    run_id: str,
    kind: JobKind = JobKind.DISCOVER,
    *,
    payload: dict | None = None,
    max_attempts: int = 3,
) -> Job:
    now = utcnow()
    return Job(
        id=new_id(),
        run_id=run_id,
        kind=kind,
        payload=payload or {},
        status=JobStatus.QUEUED,
        max_attempts=max_attempts,
        created_at=now,
    )


def make_page(
    tech: str = "react",
    version: str = "19.0",
    *,
    source_url: str = "https://react.dev/learn",
    run_id: str | None = None,
    status: PageStatus = PageStatus.SCRAPED,
    content_hash: str | None = "h1",
    order: int = 0,
    title: str | None = None,
) -> Page:
    now = utcnow()
    return Page(
        id=new_id(),
        tech=tech,
        version=version,
        source_url=source_url,  # type: ignore[arg-type]
        title=title,
        order=order,
        status=status,
        content_hash=content_hash,
        run_id=run_id,
        created_at=now,
        updated_at=now,
    )


def make_event(
    run_id: str | None = None,
    job_id: str | None = None,
    *,
    type: str = "run_started",
    message: str = "test event",
) -> Event:
    return Event(
        id=new_id(),
        run_id=run_id,
        job_id=job_id,
        ts=utcnow(),
        level=EventLevel.INFO,
        type=EventType(type),
        message=message,
    )


@pytest.fixture
def make() -> object:
    """Bundle of factories available as a fixture."""
    return _Factories()


class _Factories:
    run = staticmethod(make_run)
    job = staticmethod(make_job)
    page = staticmethod(make_page)
    event = staticmethod(make_event)
