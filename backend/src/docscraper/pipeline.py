"""End-to-end pipeline orchestrator (Fase 35).

The orchestrator is the single entry point for kicking off a full
``discover → fetch → convert → validate → link_check → export`` run.
Both the CLI (``docscraper run``) and the API (``POST /v1/runs``) call
:func:`enqueue_run` so the two surfaces are always in sync.

Design choice: chain-in-handler. Each per-job handler in
:mod:`docscraper.worker.handlers` calls
:func:`enqueue_next_stage_for_page` once it has finished its work
successfully, so the next stage of the pipeline is queued without a
separate "scheduler" process. This keeps the orchestrator stateless
(SQLite is the only source of truth) and naturally recovers from
worker crashes (the lease-expiry loop re-claims the job and re-runs
the handler, which then re-enqueues the next stage — idempotent).

A recovery entry point :func:`recover_run` re-enqueues the unfinished
stages of an existing run by inspecting ``pages`` + ``jobs`` tables.
The CLI calls it on startup when a run with the same
``tech+version+idempotency_key`` already exists.
"""

from __future__ import annotations

import asyncio
import contextlib
import logging
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any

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
from docscraper.core.sites import site_config_path
from docscraper.store.connection import Store

logger = logging.getLogger("docscraper.pipeline")

# Stage → JobKind mapping for the per-page chain. ``LINK_CHECK`` is
# enqueued as a single run-scoped job, not per-page; see
# :func:`enqueue_stage_batch`.
_PER_PAGE_STAGE_TO_JOB_KIND: dict[RunStage, JobKind] = {
    RunStage.FETCH: JobKind.FETCH_PAGE,
    RunStage.CONVERT: JobKind.CONVERT_PAGE,
    RunStage.VALIDATE: JobKind.VALIDATE_PAGE,
}


@dataclass
class PipelineSummary:
    """Small summary returned by :func:`recover_run` for logging."""

    discovered: int = 0
    fetched: int = 0
    converted: int = 0
    validated: int = 0
    link_checked: int = 0
    exported: int = 0
    enqueued_jobs: int = 0


def _build_discover_job(run: Run, *, now: datetime | None = None) -> Job:
    """Build the ``DISCOVER`` job that bootstraps a site run."""
    return Job(
        id=new_id(),
        run_id=run.id,
        kind=JobKind.DISCOVER,
        payload={
            "run_id": run.id,
            "tech": run.tech,
            "version": run.version,
            "stages": [s.value for s in run.stages],
            "force": run.force,
            "limit": run.limit,
        },
        status=JobStatus.QUEUED,
        max_attempts=3,
        created_at=now or utcnow(),
    )


def enqueue_run(store: Store, run: Run) -> Job:
    """Kick off an end-to-end run.

    The run is persisted by the caller (this function does not insert
    the run row). Returns the single ``DISCOVER`` job that drives the
    rest of the pipeline. The run status is left in ``QUEUED``; the
    :func:`execute_job` wrapper in :mod:`docscraper.store._dispatch`
    transitions it to ``RUNNING`` when the first job of the run is
    claimed, and to ``SUCCEEDED`` when the last one completes.
    """
    now = utcnow()
    _append_event(
        store,
        run_id=run.id,
        level=EventLevel.INFO,
        type=EventType.RUN_CREATED,
        message=f"run {run.id} created for tech={run.tech} version={run.version}",
        context={
            "tech": run.tech,
            "version": run.version,
            "stages": [s.value for s in run.stages],
            "force": run.force,
            "limit": run.limit,
        },
    )

    job = _build_discover_job(run, now=now)
    store.jobs.enqueue(job)
    _append_event(
        store,
        run_id=run.id,
        job_id=job.id,
        level=EventLevel.INFO,
        type=EventType.JOB_ENQUEUED,
        message=f"job {job.id} ({JobKind.DISCOVER.value}) enqueued",
        context={"kind": JobKind.DISCOVER.value},
    )
    return job


def enqueue_discover_if_needed(store: Store, run: Run) -> Job | None:
    """Re-enqueue ``DISCOVER`` for a site run whose discovery was lost.

    Skips ad-hoc runs (they never discover), terminal runs, runs that
    already have pages, and runs with a ``DISCOVER`` job that is queued,
    running or already succeeded.
    """
    if run.tech == "adhoc":
        return None
    if run.status in (RunStatus.SUCCEEDED, RunStatus.FAILED, RunStatus.CANCELLED):
        return None
    if store.pages.list_for_run(run.id):
        return None
    existing = store.fetchone(
        "SELECT id FROM jobs WHERE run_id = ? AND kind = ? "
        "AND status IN ('queued', 'running', 'succeeded') LIMIT 1",
        (run.id, JobKind.DISCOVER.value),
    )
    if existing is not None:
        return None
    job = _build_discover_job(run)
    store.jobs.enqueue(job)
    _append_event(
        store,
        run_id=run.id,
        job_id=job.id,
        level=EventLevel.INFO,
        type=EventType.JOB_ENQUEUED,
        message=f"job {job.id} ({JobKind.DISCOVER.value}) re-enqueued for recovery",
        context={"kind": JobKind.DISCOVER.value, "reason": "recovery"},
    )
    return job


def enqueue_adhoc_run(
    store: Store,
    urls: Sequence[str | Any],
    *,
    tech: str = "adhoc",
    name: str | None = None,
    render_js: bool = False,
    stages: list[RunStage] | None = None,
    limit: int | None = None,
    source_type: str = "direct",
    idempotency_key: str | None = None,
    force: bool = False,
) -> tuple[Run, list[Page], list[Job]]:
    """Kick off an ad-hoc run for an arbitrary list of URLs.

    Accepts strings, ``ParsedLink``, or ``DiscoveredUrl`` instances.
    Deduplicates URLs, validates/normalizes them, persists a ``Run``
    with ``tech="adhoc"`` (or specified tech) and ``version="adhoc"``,
    creates corresponding ``Page`` rows, and enqueues initial per-page
    jobs (e.g. ``FETCH_PAGE``).
    """
    from pydantic import AnyHttpUrl

    from docscraper.discover.file_links import ParsedLink, parse_direct_urls

    clean_items: list[tuple[str, str | None]] = []
    seen: set[str] = set()

    for item in urls:
        raw_url = ""
        title_hint: str | None = None
        if isinstance(item, str):
            parsed_direct = parse_direct_urls([item])
            if parsed_direct.links:
                raw_url = parsed_direct.links[0].url
        elif isinstance(item, ParsedLink):
            raw_url = item.url
            title_hint = item.label
        elif hasattr(item, "url"):
            raw_url = str(item.url)
            title_hint = getattr(item, "title", None)

        if not raw_url or raw_url in seen:
            continue
        seen.add(raw_url)
        clean_items.append((raw_url, title_hint))

    if limit is not None and limit > 0:
        clean_items = clean_items[:limit]

    now = utcnow()
    run_id = new_id()
    effective_stages = (
        stages if stages is not None else [RunStage.FETCH, RunStage.CONVERT, RunStage.VALIDATE]
    )
    config_ref = f"source_type={source_type};name={name or ''}"
    version = "adhoc"

    run = Run(
        id=run_id,
        tech=tech,
        version=version,
        stages=effective_stages,
        force=force,
        limit=limit,
        config_ref=config_ref,
        idempotency_key=idempotency_key,
        created_at=now,
        updated_at=now,
    )
    store.runs.create(run)

    _append_event(
        store,
        run_id=run.id,
        level=EventLevel.INFO,
        type=EventType.RUN_CREATED,
        message=f"adhoc run {run.id} created for {len(clean_items)} URLs",
        context={
            "tech": run.tech,
            "version": run.version,
            "total_urls": len(clean_items),
            "source_type": source_type,
            "render_js": render_js,
            "stages": [s.value for s in run.stages],
        },
    )

    pages: list[Page] = []
    for order, (u, title) in enumerate(clean_items):
        page = Page(
            id=new_id(),
            tech=run.tech,
            version=run.version,
            source_url=AnyHttpUrl(u),
            title=title,
            status=PageStatus.PENDING,
            run_id=run.id,
            order=order,
            created_at=now,
            updated_at=now,
        )
        pages.append(page)

    if pages:
        store.pages.bulk_upsert(pages)

    jobs: list[Job] = []
    if RunStage.FETCH in run.stages:
        for page in pages:
            job = Job(
                id=new_id(),
                run_id=run.id,
                kind=JobKind.FETCH_PAGE,
                payload={
                    "run_id": run.id,
                    "tech": run.tech,
                    "version": run.version,
                    "page_id": page.id,
                    "render_js": render_js,
                },
                status=JobStatus.QUEUED,
                max_attempts=3,
                created_at=now,
            )
            store.jobs.enqueue(job)
            jobs.append(job)
            _append_event(
                store,
                run_id=run.id,
                job_id=job.id,
                level=EventLevel.INFO,
                type=EventType.JOB_ENQUEUED,
                message=f"job {job.id} (fetch_page) enqueued for {page.source_url}",
                context={
                    "kind": JobKind.FETCH_PAGE.value,
                    "page_id": page.id,
                    "url": str(page.source_url),
                },
            )
    elif RunStage.CONVERT in run.stages:
        for page in pages:
            job = Job(
                id=new_id(),
                run_id=run.id,
                kind=JobKind.CONVERT_PAGE,
                payload={
                    "run_id": run.id,
                    "tech": run.tech,
                    "version": run.version,
                    "page_id": page.id,
                },
                status=JobStatus.QUEUED,
                max_attempts=3,
                created_at=now,
            )
            store.jobs.enqueue(job)
            jobs.append(job)

    if not jobs:
        # A run with no jobs would sit QUEUED forever (e.g. a stage list
        # without FETCH/CONVERT, or an empty URL list). Close it
        # explicitly and leave an actionable event.
        _append_event(
            store,
            run_id=run.id,
            level=EventLevel.WARNING,
            type=EventType.RUN_FINISHED,
            message=(
                "adhoc run has no jobs to run; "
                f"stages={[s.value for s in run.stages]} urls={len(pages)}"
            ),
            context={
                "outcome": "failed",
                "stages": [s.value for s in run.stages],
                "urls": len(pages),
            },
        )
        with contextlib.suppress(Exception):
            store.runs.update_status(run.id, RunStatus.FAILED, finished_at=utcnow().isoformat())

    return run, pages, jobs


def enqueue_next_stage_for_page(
    store: Store,
    *,
    page: Page,
    run: Run,
    current_stage: RunStage,
) -> int:
    """Enqueue the next per-page stage for ``page`` after ``current_stage``.

    Returns the number of jobs enqueued (0 or 1). Skips stages that
    are not in ``run.stages`` and skips if the page is not in a state
    that allows advancing. The per-page chain is:
    ``FETCH → CONVERT → VALIDATE``; ``LINK_CHECK`` and ``EXPORT`` are
    run-scoped (one job that iterates all pages), so they are enqueued
    by :func:`enqueue_stage_batch` once the per-page chain is done.

    Special case: when called with ``current_stage=DISCOVER`` (right
    after the discoverer runs) we enqueue the first per-page stage,
    which is ``FETCH`` if the run includes it or ``CONVERT`` if the
    page already has a ``file_path`` and the run skips fetch.
    """
    # DISCOVER → enqueue the first per-page stage directly.
    if current_stage is RunStage.DISCOVER:
        if RunStage.FETCH in run.stages:
            kind = JobKind.FETCH_PAGE
            if page.status is PageStatus.SCRAPED and page.file_path:
                return 0
            return _enqueue_per_page_job(store, run, page, kind)
        if RunStage.CONVERT in run.stages and page.file_path:
            kind = JobKind.CONVERT_PAGE
            if not page.markdown_path:
                return _enqueue_per_page_job(store, run, page, kind)
        return 0
    stage_order: tuple[RunStage, ...] = (
        RunStage.FETCH,
        RunStage.CONVERT,
        RunStage.VALIDATE,
    )
    try:
        idx = stage_order.index(current_stage)
    except ValueError:
        return 0
    next_stage = stage_order[idx + 1] if idx + 1 < len(stage_order) else None
    if next_stage is None or next_stage not in run.stages:
        return 0
    next_kind = _PER_PAGE_STAGE_TO_JOB_KIND.get(next_stage)
    if next_kind is None:
        return 0
    # State guard: only advance if the page is ready for the next stage.
    if next_stage is RunStage.CONVERT and page.status is not PageStatus.SCRAPED:
        return 0
    if next_stage is RunStage.VALIDATE and not page.markdown_path:
        return 0
    if next_stage is RunStage.FETCH and page.status is PageStatus.SCRAPED and page.file_path:
        # Already fetched (idempotent re-run).
        return 0
    return _enqueue_per_page_job(store, run, page, next_kind)


def enqueue_stage_batch(
    store: Store,
    run: Run,
    stage: RunStage,
    *,
    include_succeeded: bool = False,
) -> int:
    """Enqueue a single run-scoped job for ``stage`` if it is not already queued.

    Used for ``LINK_CHECK`` (one job walks the corpus) and ``EXPORT``
    (one job iterates pages and posts to Notion). Returns 1 if a new
    job was enqueued, 0 otherwise. ``include_succeeded`` also treats an
    already-succeeded job as done, which is what the automatic
    advancement path wants (enqueue once per run).
    """
    if stage is RunStage.LINK_CHECK:
        kind = JobKind.LINK_CHECK
        payload_key = "run_id"
    elif stage is RunStage.EXPORT:
        kind = JobKind.EXPORT_NOTION
        payload_key = "tech"
    else:
        return 0
    statuses = "'queued', 'running'"
    if include_succeeded:
        statuses += ", 'succeeded'"
    with store.transaction():
        existing = store.fetchone(
            f"SELECT id FROM jobs WHERE run_id = ? AND kind = ? AND status IN ({statuses})",
            (run.id, kind.value),
        )
        if existing is not None:
            return 0
        payload: dict[str, Any] = {
            "run_id": run.id,
            "tech": run.tech,
            "version": run.version,
            "scope": "run",
        }
        job = Job(
            id=new_id(),
            run_id=run.id,
            kind=kind,
            payload=payload,
            status=JobStatus.QUEUED,
            max_attempts=3,
            created_at=utcnow(),
        )
        store.jobs.enqueue(job)
        _append_event(
            store,
            run_id=run.id,
            job_id=job.id,
            level=EventLevel.INFO,
            type=EventType.JOB_ENQUEUED,
            message=f"job {job.id} ({kind.value}) enqueued",
            context={"kind": kind.value, "scope": "run", "key": payload_key},
        )
    return 1


_RUN_SCOPED_STAGES: tuple[RunStage, ...] = (RunStage.LINK_CHECK, RunStage.EXPORT)


def enqueue_run_scoped_stages_if_ready(store: Store, run: Run) -> int:
    """Enqueue run-scoped stages once the per-page chain has no active jobs.

    ``LINK_CHECK`` and ``EXPORT`` iterate the whole corpus, so they must
    not start until every per-page job (``FETCH``/``CONVERT``/``VALIDATE``)
    is terminal. Each stage is enqueued at most once per run.
    """
    if (
        store.fetchone(
            "SELECT 1 FROM jobs WHERE run_id = ? AND status IN ('queued', 'running') LIMIT 1",
            (run.id,),
        )
        is not None
    ):
        return 0
    enqueued = 0
    for stage in _RUN_SCOPED_STAGES:
        if stage not in run.stages:
            continue
        kind = JobKind.LINK_CHECK if stage is RunStage.LINK_CHECK else JobKind.EXPORT_NOTION
        if (
            store.fetchone(
                "SELECT 1 FROM jobs WHERE run_id = ? AND kind = ? LIMIT 1",
                (run.id, kind.value),
            )
            is not None
        ):
            continue
        enqueued += enqueue_stage_batch(store, run, stage, include_succeeded=True)
    return enqueued


def enqueue_per_page_batch(
    store: Store,
    run: Run,
    stage: RunStage,
) -> int:
    """Enqueue one per-page job for each page already in the run.

    Used by :func:`recover_run` to catch up after a crash: if the
    ``DISCOVER`` job finished but a later stage was interrupted, this
    re-queues the per-page jobs for whatever is still pending.
    """
    if stage not in _PER_PAGE_STAGE_TO_JOB_KIND:
        return 0
    kind = _PER_PAGE_STAGE_TO_JOB_KIND[stage]
    pages = store.pages.list_for_run(run.id)
    enqueued = 0
    for page in pages:
        if not _page_ready_for_stage(page, stage):
            continue
        existing = store.fetchone(
            "SELECT id FROM jobs WHERE run_id = ? AND kind = ? "
            "AND json_extract(payload, '$.page_id') = ? "
            "AND status IN ('queued', 'running', 'succeeded')",
            (run.id, kind.value, page.id),
        )
        if existing is not None:
            continue
        enqueued += _enqueue_per_page_job(store, run, page, kind)
    return enqueued


def recover_run(store: Store, run_id: str) -> PipelineSummary:
    """Re-enqueue unfinished stages of an existing run.

    Inspects the ``pages`` and ``jobs`` tables; enqueues any per-page
    or run-scoped jobs that have not yet been queued, run, or
    succeeded. Idempotent: calling it twice is a no-op.
    """
    run = store.runs.find_by_id(run_id)
    if run is None:
        raise KeyError(f"run {run_id} not found")
    summary = PipelineSummary()
    discover_job = enqueue_discover_if_needed(store, run)
    if discover_job is not None:
        summary.enqueued_jobs += 1
    for stage in (
        RunStage.FETCH,
        RunStage.CONVERT,
        RunStage.VALIDATE,
    ):
        if stage not in run.stages:
            continue
        summary.enqueued_jobs += enqueue_per_page_batch(store, run, stage)
    from docscraper.store._dispatch import finalize_run_if_done

    finalize_run_if_done(store, run.id)
    summary.discovered = len(store.pages.list_for_run(run.id))
    return summary


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _enqueue_per_page_job(store: Store, run: Run, page: Page, kind: JobKind) -> int:
    job = Job(
        id=new_id(),
        run_id=run.id,
        kind=kind,
        payload={
            "run_id": run.id,
            "tech": run.tech,
            "version": run.version,
            "page_id": page.id,
        },
        status=JobStatus.QUEUED,
        max_attempts=3,
        created_at=utcnow(),
    )
    store.jobs.enqueue(job)
    _append_event(
        store,
        run_id=run.id,
        job_id=job.id,
        level=EventLevel.INFO,
        type=EventType.JOB_ENQUEUED,
        message=f"job {job.id} ({kind.value}) enqueued for {page.source_url}",
        context={"kind": kind.value, "page_id": page.id, "url": str(page.source_url)},
    )
    return 1


def _page_ready_for_stage(page: Page, stage: RunStage) -> bool:
    if stage is RunStage.FETCH:
        return page.status is PageStatus.PENDING or (page.status is PageStatus.FAILED)
    if stage is RunStage.CONVERT:
        return page.status is PageStatus.SCRAPED and bool(page.file_path) and not page.markdown_path
    if stage is RunStage.VALIDATE:
        return bool(page.markdown_path)
    return False


def _append_event(
    store: Store,
    *,
    run_id: str,
    level: EventLevel,
    type: EventType,
    message: str,
    context: dict[str, Any] | None = None,
    job_id: str | None = None,
) -> None:
    """Append a structured event, swallowing persistence errors defensively."""
    try:
        event = Event(
            id=new_id(),
            run_id=run_id,
            job_id=job_id,
            ts=datetime.now(UTC),
            level=level,
            type=type,
            message=message,
            context=context or {},
        )
        store.events.append(event)
    except Exception:  # pragma: no cover - defensive
        pass


def discover_sync(
    store: Store,
    *,
    run: Run,
    settings: Any | None = None,
) -> list[Page]:
    """Run the discoverer pipeline against the site config (sync wrapper).

    Resolves ``latest`` if needed, runs the discoverers, and upserts
    one :class:`Page` per discovered URL. Returns the list of pages.
    Used by the worker handler.
    """
    import yaml

    from docscraper.core.config import load_settings
    from docscraper.core.models import SiteConfig
    from docscraper.discover import DiscovererPipeline
    from docscraper.http import HttpClient
    from docscraper.versions import resolve_version

    if settings is None:
        settings = load_settings()

    config_path = site_config_path(run.tech)
    if not config_path.exists():
        if run.tech == "adhoc":
            return store.pages.list_for_run(run.id)
        existing_pages = store.pages.list_for_run(run.id)
        if existing_pages:
            return existing_pages
        raise FileNotFoundError(f"site config not found: {config_path}")
    raw = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    site = SiteConfig(**raw)
    site.tech = run.tech

    async def _run_async() -> tuple[str, Any]:
        client = HttpClient.from_settings(settings)
        try:
            if run.version in ("", "latest"):
                resolved = await resolve_version(site, client)
                version = resolved.version or run.version or "latest"
            else:
                version = run.version
            if version != run.version:
                with contextlib.suppress(Exception):
                    store.conn.execute(
                        "UPDATE runs SET version = ? WHERE id = ?",
                        (version, run.id),
                    )
            site2 = site.model_copy(update={"version": version})
            pipeline = DiscovererPipeline()
            result, _ = await pipeline.run(site2, client)
            return version, result
        finally:
            await client.aclose()

    version, result = asyncio.run(_run_async())
    if version != run.version:
        run = run.model_copy(update={"version": version})

    pages: list[Page] = []
    now = utcnow()
    limit = run.limit or site.max_pages
    for order, du in enumerate(list(result.urls.values())[:limit]):
        existing = store.pages.find_by_natural_key(run.tech, run.version, du.url, run_id=run.id)
        if existing is not None:
            pages.append(existing)
            continue
        page = Page(
            id=new_id(),
            tech=run.tech,
            version=run.version,
            source_url=du.url,
            status=PageStatus.PENDING,
            run_id=run.id,
            order=order,
            created_at=now,
            updated_at=now,
        )
        pages.append(store.pages.upsert(page))
    if pages:
        store.pages.bulk_upsert(pages)
    return pages


__all__ = [
    "PipelineSummary",
    "enqueue_run",
    "enqueue_adhoc_run",
    "enqueue_next_stage_for_page",
    "enqueue_stage_batch",
    "enqueue_run_scoped_stages_if_ready",
    "enqueue_discover_if_needed",
    "enqueue_per_page_batch",
    "recover_run",
    "discover_sync",
]
