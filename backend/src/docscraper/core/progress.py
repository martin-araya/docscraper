"""Real-time progress calculation and monitoring for pipeline and ad-hoc runs.

Aggregates state directly from SQLite (runs, pages, jobs) to produce accurate,
real-time metrics (speed, ETA, stage transitions, counts, active tasks, recent activity)
for both REST API polling/streaming and rich CLI displays.
"""

from __future__ import annotations

import contextlib
import json
from datetime import UTC, datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class ProgressMetrics(BaseModel):
    """Timing and velocity metrics for a run."""

    model_config = ConfigDict(extra="ignore")

    total_pages: int = 0
    processed_pages: int = 0
    percent: float = 0.0
    speed_pages_per_sec: float = 0.0
    elapsed_seconds: float = 0.0
    eta_seconds: float | None = None


class ProgressCounts(BaseModel):
    """Categorized page counts by status."""

    model_config = ConfigDict(extra="ignore")

    pending: int = 0
    scraped: int = 0
    converted: int = 0
    failed: int = 0
    skipped: int = 0
    cancelled: int = 0


class JobCounts(BaseModel):
    """Categorized job counts by status."""

    model_config = ConfigDict(extra="ignore")

    queued: int = 0
    running: int = 0
    succeeded: int = 0
    failed: int = 0
    cancelled: int = 0


class ActiveTaskItem(BaseModel):
    """A currently executing in-flight task."""

    model_config = ConfigDict(extra="ignore")

    job_id: str
    kind: str
    url: str | None = None
    started_at: str | None = None
    elapsed_seconds: float = 0.0


class RecentActivityItem(BaseModel):
    """A recently processed page item."""

    model_config = ConfigDict(extra="ignore")

    url: str
    status: str
    http_status: int | None = None
    stage: str | None = None
    elapsed_ms: float | None = None
    timestamp: str | None = None
    error: str | None = None


class RunProgress(BaseModel):
    """Complete aggregated progress payload for REST API and UI consumers."""

    model_config = ConfigDict(extra="ignore")

    run_id: str
    tech: str
    version: str
    status: str
    current_stage: str
    progress: ProgressMetrics
    counts: ProgressCounts
    jobs: JobCounts
    active_tasks: list[ActiveTaskItem] = Field(default_factory=list)
    recent_activity: list[RecentActivityItem] = Field(default_factory=list)


def calculate_run_progress(store: Any, run_id: str) -> RunProgress:
    """Calculate aggregated real-time progress for a run directly from SQLite."""
    now = datetime.now(UTC)

    run = store.runs.find_by_id(run_id) if hasattr(store, "runs") else None
    if run is None:
        return RunProgress(
            run_id=run_id,
            tech="unknown",
            version="unknown",
            status="not_found",
            current_stage="unknown",
            progress=ProgressMetrics(),
            counts=ProgressCounts(),
            jobs=JobCounts(),
        )

    # 1. Page status counts
    page_rows = store.fetchall(
        """
        SELECT status, COUNT(*) AS count,
               SUM(CASE WHEN markdown_path IS NOT NULL AND markdown_path != '' THEN 1 ELSE 0 END) AS converted_count
        FROM pages
        WHERE run_id = ?
        GROUP BY status
        """,
        (run_id,),
    )

    counts = ProgressCounts()
    total_pages = 0
    converted_total = 0

    for r in page_rows:
        st = str(r["status"]).lower()
        cnt = int(r["count"])
        total_pages += cnt
        conv = int(r["converted_count"] or 0)
        converted_total += conv

        if st == "pending":
            counts.pending = cnt
        elif st == "scraped":
            counts.scraped = cnt
        elif st == "failed":
            counts.failed = cnt
        elif st in ("skipped", "duplicate", "excluded"):
            counts.skipped += cnt
        elif st == "cancelled":
            counts.cancelled = cnt

    counts.converted = converted_total

    # 2. Job status counts
    job_rows = store.fetchall(
        """
        SELECT status, COUNT(*) AS count
        FROM jobs
        WHERE run_id = ?
        GROUP BY status
        """,
        (run_id,),
    )
    jobs = JobCounts()
    for r in job_rows:
        jst = str(r["status"]).lower()
        jcnt = int(r["count"])
        if jst == "queued":
            jobs.queued = jcnt
        elif jst == "running":
            jobs.running = jcnt
        elif jst == "succeeded":
            jobs.succeeded = jcnt
        elif jst in ("failed", "dead_letter"):
            jobs.failed += jcnt
        elif jst == "cancelled":
            jobs.cancelled = jcnt

    # 3. Active in-flight tasks
    active_rows = store.fetchall(
        """
        SELECT id, kind, started_at, payload
        FROM jobs
        WHERE run_id = ? AND status = 'running'
        LIMIT 10
        """,
        (run_id,),
    )
    active_tasks: list[ActiveTaskItem] = []
    for ar in active_rows:
        target_url = None
        with contextlib.suppress(Exception):
            pld = (
                json.loads(ar["payload"])
                if isinstance(ar["payload"], str)
                else (ar["payload"] or {})
            )
            target_url = pld.get("url") or pld.get("source_url")
            if not target_url and "page_id" in pld:
                page_row = store.fetchone(
                    "SELECT source_url FROM pages WHERE id = ?", (pld["page_id"],)
                )
                if page_row:
                    target_url = str(page_row["source_url"])

        start_dt = None
        elapsed_t = 0.0
        if ar["started_at"]:
            with contextlib.suppress(Exception):
                start_dt = datetime.fromisoformat(str(ar["started_at"]).replace("Z", "+00:00"))
                elapsed_t = max(0.0, (now - start_dt).total_seconds())

        active_tasks.append(
            ActiveTaskItem(
                job_id=str(ar["id"]),
                kind=str(ar["kind"]),
                url=target_url,
                started_at=str(ar["started_at"]) if ar["started_at"] else None,
                elapsed_seconds=round(elapsed_t, 1),
            )
        )

    # 4. Recent activity (last 10 pages processed)
    recent_rows = store.fetchall(
        """
        SELECT source_url, status, http_status, updated_at, error, adapter
        FROM pages
        WHERE run_id = ? AND status != 'pending'
        ORDER BY updated_at DESC
        LIMIT 10
        """,
        (run_id,),
    )
    recent_activity: list[RecentActivityItem] = []
    for rr in recent_rows:
        recent_activity.append(
            RecentActivityItem(
                url=str(rr["source_url"]),
                status=str(rr["status"]),
                http_status=int(rr["http_status"]) if rr["http_status"] is not None else None,
                stage="convert" if rr["status"] == "scraped" and rr["adapter"] else "fetch",
                timestamp=str(rr["updated_at"]) if rr["updated_at"] else None,
                error=str(rr["error"]) if rr["error"] else None,
            )
        )

    # 5. Timing, Speed & ETA
    start_time = run.started_at or run.created_at
    end_time = run.finished_at if run.status.value in ("succeeded", "failed", "cancelled") else now
    elapsed_seconds = max(0.0, (end_time - start_time).total_seconds()) if start_time else 0.0

    # Processed pages is pages that reached a non-pending state (scraped, converted, failed, skipped)
    processed_pages = (total_pages - counts.pending) if total_pages > 0 else 0
    if processed_pages < 0:
        processed_pages = 0

    percent = round((processed_pages / total_pages * 100.0), 1) if total_pages > 0 else 0.0
    if run.status.value == "succeeded" and total_pages > 0:
        percent = 100.0

    speed = (
        round(processed_pages / elapsed_seconds, 2)
        if elapsed_seconds > 0.5 and processed_pages > 0
        else 0.0
    )

    remaining = max(0, total_pages - processed_pages)
    eta_seconds: float | None = None
    if run.status.value in ("queued", "running") and speed > 0 and remaining > 0:
        eta_seconds = round(remaining / speed, 1)

    # 6. Current stage detection
    current_stage = "idle"
    if run.status.value == "queued":
        current_stage = "queued"
    elif run.status.value == "running":
        if active_tasks:
            kind_first = active_tasks[0].kind.lower()
            if "discover" in kind_first:
                current_stage = "discover"
            elif "fetch" in kind_first:
                current_stage = "fetch"
            elif "convert" in kind_first:
                current_stage = "convert"
            elif "validate" in kind_first:
                current_stage = "validate"
            elif "export" in kind_first:
                current_stage = "export"
            else:
                current_stage = kind_first
        elif counts.pending > 0:
            current_stage = "fetch"
        elif counts.scraped > counts.converted:
            current_stage = "convert"
        else:
            current_stage = "processing"
    else:
        current_stage = run.status.value

    return RunProgress(
        run_id=run.id,
        tech=run.tech,
        version=run.version,
        status=run.status.value,
        current_stage=current_stage,
        progress=ProgressMetrics(
            total_pages=total_pages,
            processed_pages=processed_pages,
            percent=percent,
            speed_pages_per_sec=speed,
            elapsed_seconds=round(elapsed_seconds, 1),
            eta_seconds=eta_seconds,
        ),
        counts=counts,
        jobs=jobs,
        active_tasks=active_tasks,
        recent_activity=recent_activity,
    )


__all__ = [
    "ProgressMetrics",
    "ProgressCounts",
    "JobCounts",
    "ActiveTaskItem",
    "RecentActivityItem",
    "RunProgress",
    "calculate_run_progress",
]
