"""Helpers for introspecting the docscraper Robyn app (Fase 26)."""

from __future__ import annotations

from robyn import Robyn


def list_routes(app: Robyn) -> list[tuple[str, str]]:
    """Return ``[(method, path), ...]`` for every route on ``app``.

    The method is normalised to lowercase ("get", "post"); the
    path is exactly as Robyn stores it (e.g. ``/v1/runs/:run_id``).
    """
    out: list[tuple[str, str]] = []
    for route in app.router.get_routes():
        method = str(route.route_type).removeprefix("HttpMethod.").lower()
        out.append((method, route.route))
    return sorted(set(out))


__all__ = ["list_routes"]
