"""Route inventory contract test (Fase 43).

Iterates every route on the live app and verifies that each
non-infrastructure route is properly annotated for the OpenAPI
spec: a non-empty tag, a summary, and at least one documented
response status. The test fails with an actionable message
identifying the offending route so a developer can fix it.
"""

from __future__ import annotations

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.api.introspect import INFRA_EXACT, INFRA_PREFIXES, introspect_routes


def _is_internal(path: str) -> bool:
    if path in INFRA_EXACT:
        return True
    return any(path.startswith(prefix) for prefix in INFRA_PREFIXES)


@pytest.fixture
def client(api_settings):
    app = create_app(api_settings)
    return TestClient(app)


def test_introspect_finds_expected_number_of_routes(api_settings) -> None:
    """Sanity check: the catalog has at least the routes the rest
    of the test suite assumes (Fase 22-44).
    """
    app = create_app(api_settings)
    inventory = introspect_routes(app)
    # 36 routes (Fase 42) + 4 meta routes (Fase 44) = 40
    assert len(inventory) >= 40, f"only {len(inventory)} routes found"


def test_every_non_infra_route_has_tag_summary_status(api_settings) -> None:
    app = create_app(api_settings)
    inventory = introspect_routes(app)
    failures: list[str] = []
    for entry in inventory:
        path = entry["path"]
        if _is_internal(path):
            continue
        if not entry["tag"]:
            failures.append(f"{entry['method']} {path}: missing tag")
        if not entry["summary"]:
            failures.append(f"{entry['method']} {path}: missing summary")
        if not entry["response_statuses"]:
            failures.append(f"{entry['method']} {path}: missing response_statuses")
    assert not failures, "route inventory gaps:\n  " + "\n  ".join(failures)


def test_no_duplicate_paths_in_inventory(api_settings) -> None:
    app = create_app(api_settings)
    inventory = introspect_routes(app)
    seen: set[tuple[str, str]] = set()
    duplicates: list[str] = []
    for entry in inventory:
        key = (entry["method"], entry["path"])
        if key in seen:
            duplicates.append(f"{entry['method']} {entry['path']}")
        seen.add(key)
    assert not duplicates, f"duplicate routes: {duplicates}"


def test_infra_routes_are_marked_such(api_settings) -> None:
    """The introspector must flag ``/openapi.json``, ``/docs`` and
    ``/favicon.*`` so consumers can filter them out.
    """
    app = create_app(api_settings)
    inventory = introspect_routes(app)
    infra_paths = {entry["path"] for entry in inventory if entry["is_infra"]}
    assert "/openapi.json" in infra_paths
    assert "/docs" in infra_paths
