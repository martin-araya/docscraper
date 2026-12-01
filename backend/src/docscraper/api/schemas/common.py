"""Common API schemas (Phase 21)."""

from __future__ import annotations

from typing import TypeVar

from pydantic import BaseModel, ConfigDict, Field

T = TypeVar("T")


class ErrorEnvelope(BaseModel):
    """RFC 9457 problem-details envelope.

    Robyn normalises the JSON body when it sees a Pydantic model
    annotated as the response, so we use this for the 4xx/5xx
    responses across the API.
    """

    model_config = ConfigDict(extra="forbid")

    type: str = "about:blank"
    title: str
    status: int
    detail: str = ""
    instance: str = ""


class Page[T](BaseModel):
    """Generic page wrapper for cursor-based pagination (Fase 24).

    Each list endpoint returns a ``Page[T]`` carrying the items plus
    the next-page cursor (or ``None`` for the last page).
    """

    model_config = ConfigDict(extra="forbid")

    items: list[T] = Field(default_factory=list)
    next_cursor: str | None = None


__all__ = ["ErrorEnvelope", "Page"]
