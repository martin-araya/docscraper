"""Per-``JobKind`` executor for the Fase 3 worker.

Real handlers live in :mod:`docscraper.worker.handlers`. The
dispatcher entry point is :func:`execute_job`, which the worker
CLI uses after ``Queue.claim_next``. Handlers return a status string
(``"ok"``, ``"skipped"``, or ``"failed"``).
"""

from __future__ import annotations

import contextlib
import logging
from collections.abc import Callable

from docscraper.core import EventLevel, EventType, get_logger, log_event
from docscraper.core.models import Event, Job, JobKind, JobStatus, RunStatus, new_id, utcnow
from docscraper.store.connection import Store

logger = logging.getLogger("docscraper.store._dispatch")


def _stub(store: Store, job: Job, *, planned_phase: int) -> str:
    log_event(
        get_logger("worker"),
        logging.INFO,
        "job_stub",
        f"{job.kind.value} stub executed (Fase {planned_phase} pending)",
        job_id=job.id,
        kind=job.kind.value,
    )
    store.events.append(
        Event(
            id=new_id(),
            run_id=job.run_id,
            job_id=job.id,
            ts=utcnow(),
            level=EventLevel.INFO,
            type=EventType.JOB_SUCCEEDED,
            message=f"{job.kind.value} stub executed (Fase {planned_phase} pending)",
            context={"kind": job.kind.value, "planned_phase": planned_phase},
        )
    )
    return "ok"


def _run_fetch(store: Store, job: Job) -> str:
    from docscraper.worker.handlers import run_fetch

    return run_fetch(store, job)


def _run_convert(store: Store, job: Job) -> str:
    from docscraper.worker.handlers import run_convert

    return run_convert(store, job)


def _run_discover(store: Store, job: Job) -> str:
    from docscraper.worker.handlers import run_discover

    return run_discover(store, job)


def _run_validate(store: Store, job: Job) -> str:
    from docscraper.worker.handlers import run_validate

    return run_validate(store, job)


def _run_link_check(store: Store, job: Job) -> str:
    from docscraper.worker.handlers import run_link_check

    return run_link_check(store, job)


def _run_export_notion(store: Store, job: Job) -> str:
    from docscraper.worker.handlers import run_export_notion

    return run_export_notion(store, job)


def _run_audit_links(store: Store, job: Job) -> str:
    from docscraper.worker.handlers import run_audit_links

    return run_audit_links(store, job, settings=None)


_DISPATCH: dict[JobKind, Callable[[Store, Job], str]] = {
    JobKind.DISCOVER: _run_discover,
    JobKind.FETCH_PAGE: _run_fetch,
    JobKind.CONVERT_PAGE: _run_convert,
    JobKind.VALIDATE_PAGE: _run_validate,
    JobKind.LINK_CHECK: _run_link_check,
    JobKind.EXPORT_NOTION: _run_export_notion,
    JobKind.AUDIT_LINKS: _run_audit_links,
}


def execute_job(store: Store, job: Job) -> str:
    """Dispatch a claimed job to its handler.

    Returns the handler's status string (``"ok"``, ``"skipped"``,
    ``"failed"``, ``"cancelled"``). Raises the underlying exception if a
    handler raises, so the worker can apply the retry policy.

    Side effect: transitions the run to ``RUNNING`` on the first
    claimed job. Finalizing the run (``SUCCEEDED``/``FAILED``) is the
    worker's job, via :func:`finalize_run_if_done`, *after* it has
    persisted the job's terminal state.
    """
    if job.run_id:
        try:
            run = store.runs.find_by_id(job.run_id)
            if run is not None and run.status == RunStatus.CANCELLED:
                with contextlib.suppress(Exception):
                    store.jobs.mark_status(job.id, JobStatus.CANCELLED)
                return "cancelled"
        except Exception:
            pass

    handler = _DISPATCH.get(job.kind)
    if handler is None:
        raise NotImplementedError(f"no handler for job kind {job.kind!r}")
    _maybe_mark_run_running(store, job)
    return handler(store, job)


def _maybe_mark_run_running(store: Store, job: Job) -> None:
    """Transition the run to ``RUNNING`` if it is still ``QUEUED``."""
    if not job.run_id:
        return
    try:
        run = store.runs.find_by_id(job.run_id)
    except Exception:
        return
    if run is None:
        return
    if run.status.value != "queued":
        return
    with contextlib.suppress(Exception):
        store.runs.update_status(
            run.id,
            RunStatus.RUNNING,
            started_at=utcnow().isoformat(),
        )


def record_job_outcome(
    store: Store,
    job: Job,
    status: str,
    *,
    worker_id: str,
    error: str | None = None,
) -> JobStatus:
    """Persist a handler outcome and emit its terminal event once.

    Shared by the in-process worker and the CLI worker so both apply the
    same retry/dead-letter policy and observability.
    """
    if status == "failed":
        try:
            outcome = store.queue.fail(job.id, worker_id, error or "handler reported failure")
        except Exception:
            # Lost ownership (reaped/reclaimed): report the real state and
            # let the caller finalize the run without crashing.
            outcome = store.jobs.get(job.id).status
        if outcome in (JobStatus.QUEUED, JobStatus.DEAD_LETTER):
            dead = outcome is JobStatus.DEAD_LETTER
            detail = f": {error}" if error else ""
            with contextlib.suppress(Exception):
                store.append_event(
                    run_id=job.run_id,
                    job_id=job.id,
                    level="error" if dead else "warning",
                    type="job_dead_letter" if dead else "job_failed",
                    message=f"job {job.id} ({job.kind.value}) failed{detail}",
                    kind=job.kind.value,
                )
        return outcome
    completed = store.queue.complete(job.id, worker_id)
    if completed:
        with contextlib.suppress(Exception):
            store.append_event(
                run_id=job.run_id,
                job_id=job.id,
                level="info",
                type="job_succeeded",
                message=f"job {job.id} ({job.kind.value}) succeeded",
                kind=job.kind.value,
            )
        return JobStatus.SUCCEEDED
    return store.jobs.get(job.id).status


def _has_active_jobs(store: Store, run_id: str) -> bool:
    return (
        store.fetchone(
            "SELECT 1 FROM jobs WHERE run_id = ? AND status IN ('queued', 'running') LIMIT 1",
            (run_id,),
        )
        is not None
    )


def _has_any_job(store: Store, run_id: str) -> bool:
    return store.fetchone("SELECT 1 FROM jobs WHERE run_id = ? LIMIT 1", (run_id,)) is not None


def finalize_run_if_done(store: Store, run_id: str | None) -> RunStatus | None:
    """Advance and, when everything is terminal, finalize the run.

    Call this *after* the worker has persisted the job's terminal state
    (``Queue.complete`` / ``Queue.fail``). Once no per-page job is
    ``queued``/``running``, this enqueues the run-scoped stages
    (``LINK_CHECK``/``EXPORT``) if they are still missing, so they never
    run before the per-page chain finishes. When those are terminal too
    it marks the run ``FAILED`` (any ``failed``/``dead_letter``) or
    ``SUCCEEDED`` via the atomic :meth:`RunRepository.finish_if_running`.

    Runs that are not ``RUNNING`` or that have no jobs are left
    untouched (an empty run needs discovery recovery, not success).

    Returns the new status when a transition happened, else ``None``.
    """
    if not run_id:
        return None
    try:
        run = store.runs.find_by_id(run_id)
        if run is None or run.status != RunStatus.RUNNING:
            return None
        if not _has_any_job(store, run_id):
            return None
        if _has_active_jobs(store, run_id):
            return None
        from docscraper.pipeline import enqueue_run_scoped_stages_if_ready

        if enqueue_run_scoped_stages_if_ready(store, run) > 0:
            return None
        if _has_active_jobs(store, run_id):
            return None
        failed = store.fetchone(
            "SELECT 1 FROM jobs WHERE run_id = ? AND status IN ('failed', 'dead_letter') LIMIT 1",
            (run_id,),
        )
        outcome = RunStatus.FAILED if failed is not None else RunStatus.SUCCEEDED
    except Exception as exc:  # pragma: no cover - defensive
        logger.warning("dispatch: run finalization query failed: %s", exc)
        return None
    try:
        applied = store.runs.finish_if_running(run_id, outcome, finished_at=utcnow().isoformat())
    except Exception as exc:  # pragma: no cover - defensive
        logger.warning("dispatch: run finalization update failed: %s", exc)
        return None
    return outcome if applied else None


def reconcile_running_runs(store: Store) -> int:
    """Recover or finalize stale non-terminal runs.

    - ``QUEUED``/``RUNNING`` site runs with no jobs and no pages get a
      fresh ``DISCOVER`` job (their discovery was lost).
    - ``QUEUED`` ad-hoc runs with no jobs are marked ``FAILED`` (they
      can never make progress).
    - ``RUNNING`` runs whose jobs are all terminal are finalized.
    """
    from docscraper.pipeline import enqueue_discover_if_needed

    try:
        rows = store.fetchall("SELECT id, status FROM runs WHERE status IN ('queued', 'running')")
    except Exception as exc:  # pragma: no cover - defensive
        logger.warning("dispatch: reconciliation query failed: %s", exc)
        return 0
    finalized = 0
    for row in rows:
        run = store.runs.find_by_id(row["id"])
        if run is None:
            continue
        if (run.config_ref or "").startswith("source_type=crawl;"):
            # Site crawls run in their own process and never enqueue jobs.
            continue
        if not _has_any_job(store, run.id):
            if run.tech == "adhoc":
                with contextlib.suppress(Exception):
                    store.runs.update_status(
                        run.id, RunStatus.FAILED, finished_at=utcnow().isoformat()
                    )
                continue
            if not store.pages.list_for_run(run.id):
                enqueue_discover_if_needed(store, run)
            continue
        if row["status"] == "running" and finalize_run_if_done(store, run.id) is not None:
            finalized += 1
    return finalized


__all__ = [
    "execute_job",
    "finalize_run_if_done",
    "record_job_outcome",
    "reconcile_running_runs",
]
