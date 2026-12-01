"""Schemas for the events SSE endpoint (Phase 23)."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from docscraper.core.models import Event, EventLevel, EventType


class EventMessage(BaseModel):
    """The JSON payload of a single SSE ``data:`` field.

    Mirrors :class:`docscraper.core.models.Event` but exposes
    ``EventLevel`` and ``EventType`` as plain strings so the JSON is
    trivially consumable by the frontend.
    """

    model_config = ConfigDict(extra="forbid")

    id: str
    ts: datetime
    level: EventLevel
    type: EventType
    message: str
    context: dict[str, Any] = Field(default_factory=dict)

    @classmethod
    def from_event(cls, event: Event) -> EventMessage:
        return cls(
            id=event.id,
            ts=event.ts,
            level=event.level,
            type=event.type,
            message=event.message,
            context=event.context,
        )


__all__ = ["EventMessage"]
