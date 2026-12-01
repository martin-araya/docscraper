"""Route inventory helpers (Fase 44).

These helpers are the canonical source of truth for "what routes
are registered on the app". They are used by:

* ``GET /v1/meta/routes`` (live introspection for the audit API).
* ``tests/scripts/render_api_surface.py`` (regenerate
  ``docs/api-surface.md``).
* ``tests/unit/api/test_route_inventory.py`` (verify every
  non-internal route is documented and has the required metadata).

The :func:`introspect_routes` function walks ``app.router.get_routes()``
and reads the OpenAPI metadata stored on each :class:`robyn.router.Route`
by the ``@app.get(..., openapi_tags=..., openapi_name=...)`` decorators.
"""

from __future__ import annotations

from typing import Any

from robyn import Robyn

# Routes that are infrastructure (added by Robyn itself, not by our
# app code) and are not part of the public docscraper API surface.
INFRA_PREFIXES: tuple[str, ...] = ("/favicon",)
INFRA_EXACT: frozenset[str] = frozenset({"/openapi.json", "/docs"})


def _is_infra(path: str) -> bool:
    if path in INFRA_EXACT:
        return True
    return any(path.startswith(prefix) for prefix in INFRA_PREFIXES)


def _tag_for(path: str, tags: list[str] | None) -> str:
    """Return the first OpenAPI tag for a route, falling back to a
    derived label from the first URL segment.
    """
    if tags:
        return tags[0]
    cleaned = path.lstrip("/")
    if not cleaned:
        return "root"
    return cleaned.split("/", 1)[0]


def _summary_for(route: Any, route_name: str, doc: str | None) -> str:
    """Pick a summary from the OpenAPI metadata, the route name, or
    the docstring's first line.
    """
    meta_summary = getattr(getattr(route, "openapi_metadata", None), "summary", None)
    if meta_summary:
        return str(meta_summary)
    if route_name:
        return route_name
    if doc:
        return doc.strip().splitlines()[0].strip()
    return f"{route_name or route.route}"


def _description_for(doc: str | None) -> str:
    if not doc:
        return ""
    return doc.strip()


def _response_statuses(route: Any, default: int) -> list[int]:
    """Return the success + documented secondary statuses for a route."""
    meta = getattr(route, "openapi_metadata", None)
    statuses: set[int] = set()
    if meta is not None and meta.status_code is not None:
        statuses.add(int(meta.status_code))
    if meta is not None and meta.responses:
        for code in meta.responses:
            try:
                statuses.add(int(code))
            except (TypeError, ValueError):
                continue
    if not statuses:
        statuses.add(default)
    return sorted(statuses)


def _method_of(route: Any) -> str:
    rt: Any = route.route_type
    method: str = str(rt).removeprefix("HttpMethod.")
    return method


def _doc_of(route: Any) -> str | None:
    handler = getattr(route.function, "handler", None)
    if handler is None:
        return None
    return (handler.__doc__ or "").strip() or None


def _name_of(route: Any) -> str:
    return getattr(route, "openapi_name", "") or ""


def introspect_routes(app: Robyn) -> list[dict[str, Any]]:
    """Return the route inventory of ``app`` as a list of dicts.

    Each entry contains ``method``, ``path``, ``tag``, ``openapi_name``,
    ``summary``, ``description``, ``deprecated``, ``auth_required``,
    ``include_in_schema`` and ``response_statuses``. Infra routes
    (``/openapi.json``, ``/docs``, ``/favicon.*``) are included so the
    catalog reflects reality; consumers that want only the public API
    surface can filter by ``tag != "infra"`` or by path.
    """
    out: list[dict[str, Any]] = []
    for route in app.router.get_routes():
        method = _method_of(route)
        path = route.route
        tags = getattr(route, "openapi_tags", None) or []
        meta = getattr(route, "openapi_metadata", None)
        deprecated = bool(getattr(meta, "deprecated", False))
        include = bool(getattr(meta, "include_in_schema", True))
        auth_required = bool(getattr(route, "auth_required", False))
        out.append(
            {
                "method": method,
                "path": path,
                "tag": _tag_for(path, list(tags)),
                "openapi_name": _name_of(route),
                "summary": _summary_for(route, _name_of(route), _doc_of(route)),
                "description": _description_for(_doc_of(route)),
                "deprecated": deprecated,
                "auth_required": auth_required,
                "include_in_schema": include,
                "response_statuses": _response_statuses(route, default=200),
                "is_infra": _is_infra(path),
            }
        )
    out.sort(key=lambda r: (r["path"], r["method"]))
    return out


__all__ = [
    "INFRA_EXACT",
    "INFRA_PREFIXES",
    "introspect_routes",
]
