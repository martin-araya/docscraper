"""Schemas for the quality endpoint (Phase 24)."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class QualityResultModel(BaseModel):
    """Serialized view of a single ``quality_results`` row."""

    model_config = ConfigDict(extra="forbid")

    id: str
    page_id: str
    run_id: str | None
    status: str
    reason: str
    sample_path: str | None
    created_at: datetime


class QualityReport(BaseModel):
    """Response of ``GET /v1/quality/{run_id}``."""

    model_config = ConfigDict(extra="forbid")

    run_id: str
    total: int = 0
    ok: int = 0
    suspicious: int = 0
    failed: int = 0
    results: list[QualityResultModel] = Field(default_factory=list)
    next_cursor: str | None = None


__all__ = ["QualityReport", "QualityResultModel"]
