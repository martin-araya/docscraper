"""Contract test for the OpenAPI spec (Fase 26).

The snapshot in ``tests/snapshots/openapi.json`` is the documented
surface of the API. This test verifies the spec served at runtime
matches the snapshot (modulo normalised fields like ``info.version``).

The snapshot is the source of truth for what handlers exist; the
app at runtime must serve the same set of routes.

To regenerate the snapshot after adding/removing a route::

    python tests/scripts/generate_openapi_snapshot.py > tests/snapshots/openapi.json

Or set ``DOCSCRAPER_UPDATE_OPENAPI_SNAPSHOT=1`` to auto-update.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app

SNAPSHOT_PATH = Path(__file__).resolve().parents[2] / "snapshots" / "openapi.json"


def _strip_volatile(spec: dict) -> dict:
    """Normalise fields that change every test run (timestamps, ids)."""
    spec = json.loads(json.dumps(spec))  # deep copy via JSON
    spec.pop("info", None)  # version, title, description may evolve
    spec.pop("servers", None)
    return spec


def test_openapi_matches_snapshot(api_settings) -> None:
    app = create_app(api_settings)
    client = TestClient(app)
    r = client.get("/openapi.json")
    assert r.status_code == 200
    runtime = _strip_volatile(r.json())

    snapshot = json.loads(SNAPSHOT_PATH.read_text())
    snapshot = _strip_volatile(snapshot)

    if os.environ.get("DOCSCRAPER_UPDATE_OPENAPI_SNAPSHOT") == "1":
        # Re-emit the full spec (with info/servers) into the snapshot.
        full = r.json()
        SNAPSHOT_PATH.write_text(json.dumps(full, indent=2) + "\n")
        pytest.skip("snapshot updated")

    if runtime != snapshot:
        # Print a diff to make the failure actionable.
        from pprint import pformat

        raise AssertionError(
            "/openapi.json does not match the snapshot. To "
            "regenerate:\n"
            "    DOCSCRAPER_UPDATE_OPENAPI_SNAPSHOT=1 uv run "
            "pytest tests/unit/api/test_openapi_snapshot.py\n"
            f"runtime = {pformat(runtime)[:1500]}\n"
            f"snapshot = {pformat(snapshot)[:1500]}\n"
        )


def test_snapshot_lists_every_non_infra_route() -> None:
    """The snapshot must include a ``paths`` entry for every
    docscraper route — health, ready, /v1/* — and the ``info``
    block must reference the project name.
    """
    snapshot = json.loads(SNAPSHOT_PATH.read_text())
    paths = snapshot.get("paths", {})
    # The minimum surface the snapshot must capture.
    expected = {
        "/health",
        "/ready",
        "/v1/runs",
        "/v1/runs/{run_id}",
        "/v1/runs/{run_id}/cancel",
        "/v1/runs/{run_id}/events",
        "/v1/sites",
        "/v1/sites/{tech}",
        "/v1/pages",
        "/v1/pages/{page_id}",
        "/v1/corpus/{tech}/{version}",
        "/v1/diff",
        "/v1/quality/{run_id}",
    }
    missing = expected - set(paths.keys())
    assert not missing, f"snapshot is missing paths: {sorted(missing)}"
    assert "docscraper" in snapshot["info"]["title"].lower()
