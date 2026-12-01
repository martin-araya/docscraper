"""API surface coverage test (Fase 26).

Every non-internal route registered on the Robyn app must appear
in the OpenAPI snapshot. Internal routes (the introspector's own
``/openapi.json`` and infrastructure like ``/favicon.ico``) are
exempt.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app
from tests.api import list_routes

SNAPSHOT_PATH = Path(__file__).resolve().parents[2] / "snapshots" / "openapi.json"


# Routes that are infrastructure (added by Robyn itself, not by our
# app code) and are NOT part of the public docscraper API surface.
INFRA_PREFIXES = ("/favicon",)
INFRA_EXACT = ("/openapi.json", "/docs")


def _is_infra(method: str, path: str) -> bool:
    if path.startswith(INFRA_PREFIXES):
        return True
    # The OpenAPI introspector + Swagger UI are themselves —
    # we don't list them as "discovered" routes for the surface
    # test. Robyn auto-registers them both when
    # ``_add_openapi_routes`` is called (Fase 43).
    if path in INFRA_EXACT:
        return True
    return False


def test_runtime_routes_match_snapshot(api_settings) -> None:
    app = create_app(api_settings)
    runtime = list_routes(app)
    snapshot = json.loads(SNAPSHOT_PATH.read_text())
    snapshot_paths = set(snapshot.get("paths", {}).keys())

    # Convert Robyn paths (``/v1/runs/:run_id``) to OpenAPI style
    # (``/v1/runs/{run_id}``) so we can compare directly.
    runtime_paths = {re.sub(r":([\w_]+)", r"{\1}", p) for m, p in runtime if not _is_infra(m, p)}

    # The snapshot's ``/openapi.json`` is the introspector itself.
    # It is part of the spec but excluded from "app surface"
    # coverage — it's the meta-route that lists the rest.
    snapshot_paths_for_compare = {p for p in snapshot_paths if p != "/openapi.json"}

    missing = runtime_paths - snapshot_paths_for_compare
    extra = snapshot_paths_for_compare - runtime_paths
    assert not missing, f"runtime routes not in snapshot: {sorted(missing)}"
    assert not extra, f"snapshot has routes the app does not register: {sorted(extra)}"


def test_runtime_route_count(api_settings) -> None:
    app = create_app(api_settings)
    runtime = [(m, p) for m, p in list_routes(app) if not _is_infra(m, p)]
    # We have 13 application routes (health, ready, /v1/runs x4,
    # /v1/sites x2, /v1/pages x2, /v1/corpus, /v1/diff, /v1/quality).
    assert len(runtime) >= 13, f"only {len(runtime)} runtime routes found"


import re  # noqa: E402  (placed after the test for readability)
