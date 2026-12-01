"""``/v1/meta/*`` endpoints (Fase 44).

Exposes operational metadata for orchestration, health probes, and
the frontend handoff:

* ``GET /v1/meta/version``  — service identity (name, version, commit).
* ``GET /v1/meta/config``   — non-sensitive ``Settings`` snapshot.
* ``GET /v1/meta/routes``   — full route inventory (incl. infra routes).
* ``GET /v1/meta/services`` — connectivity info (URLs, ports, CORS).

All endpoints require auth (consistent with the rest of ``/v1``) and
are subject to body-size and rate-limit middleware. They never return
secrets: ``api_token``, ``stream_token_secret``, ``notion_token`` and
other sensitive fields are redacted to ``"***"`` in :class:`MetaConfigResponse`.
"""

from __future__ import annotations

import json
import logging
import os
import platform
import subprocess
from typing import Any

from pydantic import TypeAdapter
from robyn import Response

from docscraper.api.introspect import introspect_routes
from docscraper.api.router_helper import make_router
from docscraper.api.schemas.meta import (
    MetaConfigResponse,
    MetaRouteEntry,
    MetaRoutesResponse,
    MetaServicesResponse,
    MetaVersionResponse,
    ServiceInfo,
)

_META_ROUTE_ADAPTER: TypeAdapter[MetaRouteEntry] = TypeAdapter(MetaRouteEntry)
from docscraper.core.config import Settings  # noqa: E402
from docscraper.core.sanitize import _REDACTED as REDACTED  # noqa: E402

logger = logging.getLogger("docscraper.api.meta")

# Fields that must never leave the API surface. Redacted to ``REDACTED``
# (the same sentinel used by ``core.sanitize``) so logs/clients can't
# infer the original value.
_SECRET_SETTINGS_KEYS: frozenset[str] = frozenset(
    {
        "api_token",
        "stream_token_secret",
        "notion_token",
        "notion_per_tech_parent",
    }
)

# Settings keys we explicitly surface in MetaConfigResponse (others
# live under ``extras`` once the secret check has run).
_TOP_LEVEL_KEYS: tuple[str, ...] = (
    "api_host",
    "api_port",
    "api_workers",
    "api_processes",
    "api_max_body_bytes",
    "api_rate_limit_per_minute",
    "cors_origins",
    "cors_allow_credentials",
    "log_level",
    "log_format",
    "data_dir",
    "output_dir",
    "http_user_agent",
    "http_timeout_seconds",
    "http_concurrent_per_host",
    "convert_backend",
    "debug",
)


def _safe_extras(settings: Settings) -> dict[str, Any]:
    """Return a redacted view of all settings not in the top-level set.

    Path and string fields are returned as ``str(path)`` so JSON
    serialization is unambiguous; everything else uses ``model_dump``.
    Secret-bearing fields are replaced with ``REDACTED``.
    """
    data = settings.model_dump(mode="json")
    extras: dict[str, Any] = {}
    for key, value in data.items():
        if key in _TOP_LEVEL_KEYS or key in _SECRET_SETTINGS_KEYS:
            continue
        if isinstance(value, str) and value and ("token" in key or "secret" in key):
            extras[key] = REDACTED
            continue
        extras[key] = value
    return extras


def _git_commit() -> str | None:
    """Return the short git commit hash, or ``None`` if unavailable."""
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"],
            stderr=subprocess.DEVNULL,
            timeout=1.0,
        )
    except (subprocess.SubprocessError, FileNotFoundError, OSError):
        return None
    return out.decode("utf-8", errors="replace").strip() or None


def _package_version() -> str:
    """Return the docscraper package version, falling back to ``"0.0.0"``."""
    try:
        from importlib.metadata import PackageNotFoundError, version

        return version("docscraper")
    except (PackageNotFoundError, ImportError):
        return "0.0.0"


def _robyn_version() -> str:
    try:
        from robyn import __version__ as version

        return str(version)
    except (ImportError, AttributeError):
        return "unknown"


def _json_response(status: int, payload: Any) -> Response:
    return Response(
        status_code=status,
        body=json.dumps(payload, default=str),
        headers={"content-type": "application/json"},
    )


def install(app: Any, settings: Settings) -> Any:
    """Register the meta routes on ``app``."""

    router, include_router = make_router(app, prefix="/v1/meta")

    @router.get("/version", openapi_tags=["meta"], openapi_name="meta_version", status_code=200)  # type: ignore[untyped-decorator]
    def _version() -> Response:
        body = MetaVersionResponse(
            name="docscraper",
            version=_package_version(),
            commit=_git_commit(),
            build_date=os.environ.get("DOCSCRAPER_BUILD_DATE"),
            python_version=platform.python_version(),
            robyn_version=_robyn_version(),
        )
        return _json_response(200, body.model_dump(mode="json"))

    @router.get("/config", openapi_tags=["meta"], openapi_name="meta_config", status_code=200)  # type: ignore[untyped-decorator]
    def _config() -> Response:
        body = MetaConfigResponse(
            api_host=settings.api_host,
            api_port=settings.api_port,
            api_workers=settings.api_workers,
            api_processes=settings.api_processes,
            api_max_body_bytes=settings.api_max_body_bytes,
            api_rate_limit_per_minute=settings.api_rate_limit_per_minute,
            cors_origins=list(settings.cors_origins),
            cors_allow_credentials=settings.cors_allow_credentials,
            log_level=settings.log_level,
            log_format=str(settings.log_format),
            data_dir=str(settings.data_dir),
            output_dir=str(settings.output_dir),
            http_user_agent=settings.http_user_agent,
            http_timeout_seconds=settings.http_timeout_seconds,
            http_concurrent_per_host=settings.http_concurrent_per_host,
            convert_backend=settings.convert_backend,
            debug=settings.debug,
            extras=_safe_extras(settings),
        )
        return _json_response(200, body.model_dump(mode="json"))

    @router.get("/routes", openapi_tags=["meta"], openapi_name="meta_routes", status_code=200)  # type: ignore[untyped-decorator]
    def _routes() -> Response:
        # Read the inventory from the *parent* app so the catalog
        # reflects every route (this SubRouter included).
        parent_app = getattr(router, "_docscraper_app_ref", None)
        inventory = introspect_routes(parent_app if parent_app is not None else app)
        entries: list[dict[str, Any]] = []
        for item in inventory:
            entries.append(
                _META_ROUTE_ADAPTER.validate_python(
                    {
                        "method": item["method"],
                        "path": item["path"],
                        "tag": item["tag"],
                        "openapi_name": item["openapi_name"],
                        "summary": item["summary"],
                        "description": item["description"],
                        "deprecated": item["deprecated"],
                        "auth_required": item["auth_required"],
                        "include_in_schema": item["include_in_schema"],
                        "response_statuses": item["response_statuses"],
                    }
                ).model_dump(mode="json")
            )
        body = MetaRoutesResponse(
            routes=[_META_ROUTE_ADAPTER.validate_python(e) for e in entries],
            total=len(entries),
        )
        return _json_response(200, body.model_dump(mode="json"))

    @router.get("/services", openapi_tags=["meta"], openapi_name="meta_services", status_code=200)  # type: ignore[untyped-decorator]
    def _services() -> Response:
        base = f"http://{settings.api_host}:{settings.api_port}"
        expected_origin = settings.cors_origins[0] if settings.cors_origins else None
        api_info = ServiceInfo(
            name="docscraper-api",
            base_url=base,
            host=settings.api_host,
            port=settings.api_port,
            docs_url=f"{base}/docs",
            openapi_url=f"{base}/openapi.json",
            cors_origins=list(settings.cors_origins),
            expected_frontend_origin=expected_origin,
            workers=settings.api_workers,
            processes=settings.api_processes,
            mode="fast" if bool(getattr(settings, "fast", False)) else "standard",
        )
        body = MetaServicesResponse(api=api_info)
        return _json_response(200, body.model_dump(mode="json"))

    include_router()


__all__ = ["install"]
