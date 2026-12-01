"""Schemas for the error and audit endpoints (Phase 41-42)."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

# Status / severity / category enums (kept as ``Literal`` to avoid an
# import cycle with ``core.errors`` — the validators are duplicated
# there).
ErrorStatus = Literal["open", "ack", "ignored", "resolved"]
SeverityLevel = Literal["info", "warning", "error", "critical"]


class ErrorPatchRequest(BaseModel):
    """Body of ``PATCH /v1/errors/:id``."""

    model_config = ConfigDict(extra="forbid")

    status: ErrorStatus
    note: str | None = Field(default=None, max_length=1024)


class ClientErrorRequest(BaseModel):
    """Body of ``POST /v1/errors/client``.

    Used by the frontend to report exceptions. Field lengths are
    bounded so a malicious client can't blow up the audit log;
    the handler also redacts Authorization/Cookie headers via
    ``core.sanitize`` when a ``context`` dict is provided.
    """

    model_config = ConfigDict(extra="forbid")

    kind: str = Field(min_length=1, max_length=64)
    message: str = Field(min_length=1, max_length=2048)
    stack: str | None = Field(default=None, max_length=16384)
    severity: SeverityLevel = "warning"
    context: dict[str, str] | None = None
    url: str | None = Field(default=None, max_length=2048)


class PromoteFixtureRequest(BaseModel):
    """Body of ``POST /v1/errors/:id/promote-fixture``."""

    model_config = ConfigDict(extra="forbid")

    tech: str = Field(min_length=1, max_length=64, pattern=r"^[a-z0-9][a-z0-9_-]*$")
    name: str = Field(min_length=1, max_length=128, pattern=r"^[A-Za-z0-9][A-Za-z0-9_-]*$")
    target_dir: str = Field(default="tests/fixtures", max_length=512)
    force: bool = False


class PromoteFixtureResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    fixture_path: str
    test_path: str
    sample_bytes: int
    tech: str
    name: str


class ErrorStatsResponse(BaseModel):
    """Response body of ``GET /v1/errors/stats``."""

    model_config = ConfigDict(extra="forbid")

    by_category: dict[str, int]
    by_stage: dict[str, int]
    by_tech: dict[str, int]
    by_severity: dict[str, int]
    top_fingerprints: list[dict[str, object]]


class ErrorSummary(BaseModel):
    """Compact error entry returned in list responses."""

    model_config = ConfigDict(extra="forbid")

    id: int
    fingerprint: str
    category: str
    stage: str
    severity: str
    tech: str | None = None
    version: str | None = None
    url: str | None = None
    adapter: str | None = None
    exception_type: str
    message: str
    first_seen: str
    last_seen: str
    count: int
    status: str
    has_sample: bool = False


class ErrorListResponse(BaseModel):
    """Body of ``GET /v1/errors``."""

    model_config = ConfigDict(extra="forbid")

    items: list[ErrorSummary]
    next_cursor: str | None = None


class ErrorOccurrence(BaseModel):
    """One row of the per-error occurrence log."""

    model_config = ConfigDict(extra="forbid")

    ts: str
    run_id: str | None = None
    job_id: str | None = None


class ErrorDetailResponse(BaseModel):
    """Body of ``GET /v1/errors/:id``."""

    model_config = ConfigDict(extra="forbid")

    error: ErrorSummary
    context: dict[str, object]
    occurrences: list[ErrorOccurrence]
    note: str | None = None


class ErrorSampleResponse(BaseModel):
    """Metadata of the sample for ``GET /v1/errors/:id/sample``."""

    model_config = ConfigDict(extra="forbid")

    content_type: str
    bytes: int
    compressed: bool


class ClientErrorResponse(BaseModel):
    """Body of ``POST /v1/errors/client``."""

    model_config = ConfigDict(extra="forbid")

    fingerprint: str
    count: int
    error_id: int


__all__ = [
    "ErrorStatus",
    "SeverityLevel",
    "ErrorPatchRequest",
    "ClientErrorRequest",
    "ClientErrorResponse",
    "PromoteFixtureRequest",
    "PromoteFixtureResponse",
    "ErrorStatsResponse",
    "ErrorSummary",
    "ErrorListResponse",
    "ErrorOccurrence",
    "ErrorDetailResponse",
    "ErrorSampleResponse",
]
