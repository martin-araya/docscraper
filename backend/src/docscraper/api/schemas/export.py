"""Schemas for the export endpoints (Fase 34)."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class ExportNotionRequest(BaseModel):
    """Body of ``POST /v1/export/notion``."""

    model_config = ConfigDict(extra="forbid")

    tech: str = Field(min_length=1, pattern=r"^[a-z0-9][a-z0-9_-]*$")
    version: str | None = None
    limit: int | None = Field(default=None, ge=1, le=10_000)
    force: bool = False
    idempotency_key: str | None = Field(default=None, min_length=1, max_length=200)


class ExportNotionResponse(BaseModel):
    """202 response of ``POST /v1/export/notion``."""

    model_config = ConfigDict(extra="forbid")

    run_id: str
    job_id: str
    status: str


class ExportStatusResponse(BaseModel):
    """Response of ``GET /v1/export/notion/{run_id}/status``."""

    model_config = ConfigDict(extra="forbid")

    run_id: str
    status: str
    created: int = 0
    updated: int = 0
    skipped: int = 0
    failed: int = 0


__all__ = [
    "ExportNotionRequest",
    "ExportNotionResponse",
    "ExportStatusResponse",
]
