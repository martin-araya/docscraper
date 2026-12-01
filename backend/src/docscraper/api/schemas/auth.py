"""Authentication schemas (Phase 38, expanded in Fase 48).

The :class:`StreamTokenRequest` body is the input to
``POST /v1/auth/stream-token``. Since Fase 48 the body may carry
either a ``scope`` field (``run:<id>``/``export:<id>``/
``audit:<id>``/``errors``) or the legacy ``run_id`` shortcut
(``run:<run_id>``). Exactly one of the two is required.
"""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StreamTokenRequest(BaseModel):
    """Body of ``POST /v1/auth/stream-token``."""

    model_config = ConfigDict(extra="forbid")

    scope: str | None = Field(default=None, min_length=1, max_length=256)
    run_id: str | None = Field(default=None, min_length=1, max_length=128)

    @model_validator(mode="after")
    def _exactly_one(self) -> StreamTokenRequest:
        if (self.scope is None) == (self.run_id is None):
            raise ValueError("exactly one of 'scope' or 'run_id' must be provided (Fase 48)")
        return self


class StreamTokenResponse(BaseModel):
    """Response of ``POST /v1/auth/stream-token``."""

    model_config = ConfigDict(extra="forbid")

    token: str
    scope: str
    expires_at: int
    ttl_seconds: int


__all__ = ["StreamTokenRequest", "StreamTokenResponse"]
