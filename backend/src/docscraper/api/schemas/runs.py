"""Schemas for the runs endpoints (Phase 21)."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from docscraper.core.models import Run, RunStage


class CreateRunRequest(BaseModel):
    """Body of ``POST /v1/runs``.

    The full set of stages runs by default; callers can pin a subset
    via ``stages``. ``limit`` caps the number of pages each stage
    touches; ``force`` overrides any skip-on-no-change heuristic the
    worker may add in a future phase.
    """

    model_config = ConfigDict(extra="forbid")

    tech: str = Field(min_length=1, pattern=r"^[a-z0-9][a-z0-9_-]*$")
    version: str | None = None
    stages: list[RunStage] | None = None
    force: bool = False
    limit: int | None = Field(default=None, ge=1, le=10_000)


class RunResponse(BaseModel):
    """Response wrapper for any endpoint that returns a single ``Run``."""

    model_config = ConfigDict(extra="forbid")

    run: Run


class RunListResponse(BaseModel):
    """Response of ``GET /v1/runs``."""

    model_config = ConfigDict(extra="forbid")

    items: list[Run] = Field(default_factory=list)
    next_cursor: str | None = None


class FailureDiagnosticItem(BaseModel):
    """Structured details for a single failure item in run diagnostics."""

    model_config = ConfigDict(extra="ignore")

    url: str
    stage: str
    error_type: str
    friendly_message: str
    root_cause: str
    action_taken: str
    clean_trace: str | None = None
    suggested_fix: str | None = None


class RunDiagnosticsResponse(BaseModel):
    """Response of ``GET /v1/runs/:id/diagnostics``."""

    model_config = ConfigDict(extra="ignore")

    run_id: str
    total_links: int = 0
    processed: int = 0
    succeeded: int = 0
    suspicious: int = 0
    skipped: int = 0
    duplicates: int = 0
    failed: int = 0
    duration_seconds: float = 0.0
    failures: list[FailureDiagnosticItem] = Field(default_factory=list)


class StructuredLogEntryItem(BaseModel):
    """A single structured log record from .ndjson."""

    model_config = ConfigDict(extra="ignore")

    timestamp: str
    run_id: str
    stage: str
    level: str
    url: str | None = None
    message: str
    details: dict[str, Any] = Field(default_factory=dict)
    cursor: int | None = Field(default=None, alias="_cursor")


class StructuredLogResponse(BaseModel):
    """Response of ``GET /v1/runs/:id/log/structured``."""

    model_config = ConfigDict(extra="ignore")

    run_id: str
    items: list[StructuredLogEntryItem] = Field(default_factory=list)
    next_cursor: int | None = None
    total_returned: int = 0


class ProgressMetricsSchema(BaseModel):
    model_config = ConfigDict(extra="ignore")

    total_pages: int = 0
    processed_pages: int = 0
    percent: float = 0.0
    speed_pages_per_sec: float = 0.0
    elapsed_seconds: float = 0.0
    eta_seconds: float | None = None


class ProgressCountsSchema(BaseModel):
    model_config = ConfigDict(extra="ignore")

    pending: int = 0
    scraped: int = 0
    converted: int = 0
    failed: int = 0
    skipped: int = 0
    cancelled: int = 0


class JobCountsSchema(BaseModel):
    model_config = ConfigDict(extra="ignore")

    queued: int = 0
    running: int = 0
    succeeded: int = 0
    failed: int = 0
    cancelled: int = 0


class ActiveTaskSchema(BaseModel):
    model_config = ConfigDict(extra="ignore")

    job_id: str
    kind: str
    url: str | None = None
    started_at: str | None = None
    elapsed_seconds: float = 0.0


class RecentActivitySchema(BaseModel):
    model_config = ConfigDict(extra="ignore")

    url: str
    status: str
    http_status: int | None = None
    stage: str | None = None
    elapsed_ms: float | None = None
    timestamp: str | None = None
    error: str | None = None


class RunProgressResponse(BaseModel):
    """Response of ``GET /v1/runs/:id/progress``."""

    model_config = ConfigDict(extra="ignore")

    run_id: str
    tech: str
    version: str
    status: str
    current_stage: str
    progress: ProgressMetricsSchema
    counts: ProgressCountsSchema
    jobs: JobCountsSchema
    active_tasks: list[ActiveTaskSchema] = Field(default_factory=list)
    recent_activity: list[RecentActivitySchema] = Field(default_factory=list)


class RunSummaryResponse(BaseModel):
    """Response of ``GET /v1/runs/:id/summary``."""

    model_config = ConfigDict(extra="ignore")

    run_id: str
    tech: str
    status: str
    total_planned: int = 0
    successful_count: int = 0
    failed_count: int = 0
    skipped_count: int = 0
    duration_seconds: float = 0.0
    speed_pages_per_sec: float = 0.0
    sections: dict[str, int] = Field(default_factory=dict)
    failures: list[FailureDiagnosticItem] = Field(default_factory=list)
    log_file: str | None = None
    plan_file: str | None = None


__all__ = [
    "CreateRunRequest",
    "RunResponse",
    "RunListResponse",
    "FailureDiagnosticItem",
    "RunDiagnosticsResponse",
    "StructuredLogEntryItem",
    "StructuredLogResponse",
    "RunProgressResponse",
    "RunSummaryResponse",
]
