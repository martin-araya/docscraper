"""Documentation completeness for the Bloque K suite (Fase 46).

Verifies the chain ``live app → introspect_routes → openapi.json
snapshot → SCREENS catalog`` is internally consistent:

* every non-infra route in the inventory appears in ``SCREENS``;
* every non-infra route appears in the OpenAPI snapshot;
* every ``SCREENS`` entry has a matching route in the inventory
  **and** in the OpenAPI snapshot;
* no orphan route in OpenAPI that doesn't exist in the app.

Findings
--------
* **major**: a route exists in the app but is missing from
  ``SCREENS`` or from ``openapi.json``;
* **major**: a ``SCREENS`` entry references a route that no
  longer exists.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from docscraper.api import create_app
from docscraper.api.introspect import introspect_routes
from docscraper.core.config import load_settings
from tests.scripts.render_frontend_contract import SCREENS, Screen

REPO = Path(__file__).resolve().parent.parent.parent.parent
SNAPSHOT = REPO / "tests" / "snapshots" / "openapi.json"

# Paths that are infrastructure and need not appear in SCREENS.
INFRA_PATHS: frozenset[str] = frozenset(
    {"/health", "/ready", "/docs", "/openapi.json", "/favicon.ico"}
)


def _normalize(path: str) -> str:
    import re

    return re.sub(r":([a-zA-Z_][a-zA-Z0-9_]*)", r"{\1}", path)


def _inventory() -> list[dict]:
    settings = load_settings()
    app = create_app(settings)
    return introspect_routes(app)


def _openapi_paths() -> set[str]:
    if not SNAPSHOT.exists():
        pytest.skip(f"openapi snapshot missing at {SNAPSHOT}")
    spec = json.loads(SNAPSHOT.read_text())
    return set(spec.get("paths", {}).keys())


@pytest.mark.block_k_major
def test_every_inventory_route_is_in_screens() -> None:
    inv = _inventory()
    screens_paths = {_normalize(s.path) for s in SCREENS}
    missing: list[tuple[str, str]] = []
    for entry in inv:
        if entry["path"] in INFRA_PATHS or entry["is_infra"]:
            continue
        if _normalize(entry["path"]) not in screens_paths:
            missing.append((entry["method"], entry["path"]))
    assert not missing, (
        f"inventory has routes missing from SCREENS catalog: {missing!r}. "
        "Add them to tests/scripts/render_frontend_contract.py:SCREENS."
    )


@pytest.mark.block_k_major
def test_every_inventory_route_is_in_openapi() -> None:
    inv = _inventory()
    openapi = _openapi_paths()
    missing: list[tuple[str, str]] = []
    for entry in inv:
        if entry["path"] in INFRA_PATHS or entry["is_infra"]:
            continue
        # Robyn's OpenAPI registry may register the path with
        # ``:id`` style params; normalize both sides.
        if entry["path"] not in openapi and _normalize(entry["path"]) not in openapi:
            missing.append((entry["method"], entry["path"]))
    assert not missing, f"inventory routes missing from openapi.json: {missing!r}"


@pytest.mark.block_k_major
def test_every_screen_entry_exists_in_inventory_and_openapi() -> None:
    inv = _inventory()
    inv_paths = _path_set(inv)
    openapi = _path_set_openapi(_openapi_paths())
    # SCREENS entries whose path is infrastructure (e.g. ``/openapi.json``
    # and ``/docs`` are registered at app.start() time and never
    # appear in the in-process inventory or the spec). We skip them
    # here — they are exercised by the contract tests instead.
    skip = {"/openapi.json", "/docs"}
    problems: list[str] = []
    for s in SCREENS:
        if s.path in skip:
            continue
        if s.path not in inv_paths:
            problems.append(f"SCREENS entry {s.method} {s.path!r} not in inventory")
        if s.path not in openapi:
            problems.append(f"SCREENS entry {s.method} {s.path!r} not in openapi.json")
    assert not problems, "\n".join(problems)


@pytest.mark.block_k_major
def test_no_orphan_routes_in_openapi() -> None:
    """Every OpenAPI path must exist in the inventory."""
    inv = _inventory()
    inv_paths = _path_set(inv)
    openapi = _path_set_openapi(_openapi_paths())
    orphans = sorted(p for p in openapi if p not in inv_paths)
    assert not orphans, f"openapi.json has paths not in inventory: {orphans!r}"


def _path_set(inv: list[dict]) -> set[str]:
    """Build a path set that matches both ``:id`` and ``{id}`` styles."""
    out: set[str] = set()
    for entry in inv:
        out.add(entry["path"])
        out.add(_normalize(entry["path"]))
    return out


def _path_set_openapi(paths: set[str]) -> set[str]:
    """Same as :func:`_path_set` for a raw set of OpenAPI paths."""
    out: set[str] = set()
    for p in paths:
        out.add(p)
        out.add(_normalize(p))
    return out
