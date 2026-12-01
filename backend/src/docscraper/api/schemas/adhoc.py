from typing import Any

from pydantic import BaseModel, ConfigDict, Field, model_validator


class CreateAdhocLinksRequest(BaseModel):
    """Body of ``POST /v1/runs/links``."""

    model_config = ConfigDict(extra="forbid")

    urls: list[str] = Field(min_length=1, max_length=10_000)
    tech: str | None = Field(default=None, pattern=r"^[a-z0-9][a-z0-9_-]*$")
    name: str | None = None
    render_js: bool = False
    limit: int | None = Field(default=None, ge=1, le=10_000)

    @model_validator(mode="before")
    @classmethod
    def _remap_links_to_urls(cls, data: Any) -> Any:
        """Allow clients to provide 'links' as an alias for 'urls'."""
        if isinstance(data, dict) and "urls" not in data and "links" in data:
            data = dict(data)
            data["urls"] = data.pop("links")
        return data


class AdhocRunResponse(BaseModel):
    """Response of ``POST /v1/runs/links`` and ``POST /v1/runs/upload-links`` (202 Accepted)."""

    model_config = ConfigDict(extra="forbid")

    run_id: str
    total_links: int
    valid_links: int
    rejected_links: int
    status: str = "accepted"
    tech: str = "adhoc"
    enqueued_jobs: int = 0


__all__ = [
    "CreateAdhocLinksRequest",
    "AdhocRunResponse",
]
