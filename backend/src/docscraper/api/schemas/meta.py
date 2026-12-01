"""Schemas for the ``/v1/meta/*`` endpoints (Fase 44).

These endpoints expose operational metadata: version, non-sensitive
config, the route inventory and the service topology. The fields are
deliberately curated to avoid leaking secrets (``api_token``,
``stream_token_secret``, ``notion_token`` are redacted to ``"***"``).
"""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class MetaVersionResponse(BaseModel):
    """Body of ``GET /v1/meta/version``."""

    model_config = ConfigDict(extra="forbid")

    name: str
    version: str
    commit: str | None = None
    build_date: str | None = None
    python_version: str
    robyn_version: str


class MetaConfigResponse(BaseModel):
    """Body of ``GET /v1/meta/config``.

    Subset of :class:`docscraper.core.config.Settings` deemed safe to
    expose. Secret-bearing fields are redacted to ``"***"``.
    """

    model_config = ConfigDict(extra="forbid")

    api_host: str
    api_port: int
    api_workers: int
    api_processes: int
    api_max_body_bytes: int
    api_rate_limit_per_minute: int
    cors_origins: list[str]
    cors_allow_credentials: bool
    log_level: str
    log_format: str
    data_dir: str
    output_dir: str
    http_user_agent: str
    http_timeout_seconds: float
    http_concurrent_per_host: int
    convert_backend: str
    debug: bool
    extras: dict[str, Any] = Field(
        default_factory=dict,
        description=(
            "Other non-sensitive settings (paths, render config, notion "
            "timeouts). Secrets are redacted to '***'."
        ),
    )


class MetaRouteEntry(BaseModel):
    """One row of the route inventory.

    Sourced from the introspector over ``app.router.get_routes()``;
    matches what the OpenAPI spec exposes plus a couple of internal
    fields that don't appear in the spec (``handler``, ``auth_required``,
    ``include_in_schema``).
    """

    model_config = ConfigDict(extra="forbid")

    method: str
    path: str
    tag: str
    openapi_name: str
    summary: str
    description: str = ""
    deprecated: bool = False
    auth_required: bool = True
    include_in_schema: bool = True
    response_statuses: list[int] = Field(default_factory=list)


class MetaRoutesResponse(BaseModel):
    """Body of ``GET /v1/meta/routes``."""

    model_config = ConfigDict(extra="forbid")

    routes: list[MetaRouteEntry]
    total: int


class ServiceInfo(BaseModel):
    """Per-service connectivity info (one entry of :class:`MetaServicesResponse`)."""

    model_config = ConfigDict(extra="forbid")

    name: str
    base_url: str
    host: str
    port: int
    docs_url: str
    openapi_url: str
    cors_origins: list[str] = Field(default_factory=list)
    expected_frontend_origin: str | None = None
    workers: int
    processes: int
    mode: str = "standard"


class MetaServicesResponse(BaseModel):
    """Body of ``GET /v1/meta/services``."""

    model_config = ConfigDict(extra="forbid")

    api: ServiceInfo


__all__ = [
    "MetaConfigResponse",
    "MetaRouteEntry",
    "MetaRoutesResponse",
    "MetaServicesResponse",
    "MetaVersionResponse",
    "ServiceInfo",
]
