"""Schemas for the health endpoints (Fase 20, extended in Fase 43)."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class HealthResponse(BaseModel):
    """Body of ``GET /health``."""

    model_config = ConfigDict(extra="forbid")

    status: str = "ok"


class ReadyResponse(BaseModel):
    """Body of ``GET /ready``.

    ``status`` is ``"ready"`` when the process can serve traffic and
    ``"not_ready"`` otherwise. ``checks`` carries the per-subsystem
    result so operators can pinpoint what's blocking readiness.
    """

    model_config = ConfigDict(extra="forbid")

    status: str
    checks: dict[str, str] = {}


__all__ = ["HealthResponse", "ReadyResponse"]
