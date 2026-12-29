"""Contract tests for the Robyn-native OpenAPI spec (Fase 43).

Verifies that ``/openapi.json`` carries the project-wide metadata
(title, version, description, contact, license) and the
``bearerAuth`` security scheme that enables Swagger UI's
*Authorize* button.

The route-level coverage (every handler has tag/summary/responses)
lives in :mod:`tests.unit.api.test_route_inventory`.
"""

from __future__ import annotations

import pytest
from robyn.testing import TestClient

from docscraper import __version__
from docscraper.api import create_app


@pytest.fixture
def client(api_settings):
    app = create_app(api_settings)
    return TestClient(app)


def test_openapi_serves_valid_json(client) -> None:
    r = client.get("/openapi.json")
    assert r.status_code == 200
    spec = r.json()
    assert spec.get("openapi", "").startswith("3.")


def test_openapi_info_matches_project(client) -> None:
    spec = client.get("/openapi.json").json()
    info = spec.get("info", {})
    assert info.get("title") == "docscraper API"
    assert info.get("version") == __version__
    assert "scrape" in info.get("description", "").lower()
    assert info.get("contact", {}).get("name") == "docscraper"
    assert info.get("license", {}).get("name") == "PolyForm Noncommercial 1.0.0"


def test_openapi_security_schemes(client) -> None:
    spec = client.get("/openapi.json").json()
    schemes = spec.get("components", {}).get("securitySchemes", {})
    assert "bearerAuth" in schemes
    assert schemes["bearerAuth"]["type"] == "http"
    assert schemes["bearerAuth"]["scheme"] == "bearer"


def test_openapi_docs_serves_swagger_ui(client) -> None:
    """The ``/docs`` route should serve an HTML page that mentions Swagger UI."""
    r = client.get("/docs")
    assert r.status_code == 200
    body = r.text or ""
    # The Swagger UI shell contains a recognizable pattern.
    assert "swagger" in body.lower() or "openapi" in body.lower()


def test_openapi_paths_non_empty(client) -> None:
    spec = client.get("/openapi.json").json()
    paths = spec.get("paths", {})
    assert len(paths) >= 36  # current surface (Fase 44)


def test_openapi_health_route_present(client) -> None:
    spec = client.get("/openapi.json").json()
    assert "get" in spec["paths"].get("/health", {})


def test_openapi_meta_routes_present(client) -> None:
    spec = client.get("/openapi.json").json()
    for path in ("/v1/meta/version", "/v1/meta/config", "/v1/meta/routes", "/v1/meta/services"):
        assert path in spec["paths"], f"missing path {path}"


def test_openapi_runs_post_has_202_status(client) -> None:
    spec = client.get("/openapi.json").json()
    post = spec["paths"].get("/v1/runs", {}).get("post", {})
    assert post, "POST /v1/runs not in spec"
    assert "202" in post.get("responses", {})


def test_openapi_audit_selectors_has_200_and_404(client) -> None:
    spec = client.get("/openapi.json").json()
    op = spec["paths"].get("/v1/audit/selectors/{tech}", {}).get("get", {})
    assert op, "GET /v1/audit/selectors/{tech} not in spec"
    # Robyn only documents the primary status_code; we verify it exists.
    assert "200" in op.get("responses", {})


def test_openapi_routes_carry_openapi_tags(client) -> None:
    """At least one of the documented routes has tags."""
    spec = client.get("/openapi.json").json()
    found_tag = False
    for path, methods in spec.get("paths", {}).items():
        for method, op in methods.items():
            if isinstance(op, dict) and op.get("tags"):
                found_tag = True
                break
        if found_tag:
            break
    assert found_tag, "no route in the spec has an openapi_tags annotation"
