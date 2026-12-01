"""Tests for the ``/v1/meta/*`` endpoints (Fase 44)."""

from __future__ import annotations

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app


@pytest.fixture
def client(api_settings):
    app = create_app(api_settings)
    return TestClient(app)


# Tests skip auth by hitting public routes; the meta routes are auth-
# protected, so we use the helper that signs a bearer token.
AUTH = {"Authorization": "Bearer test-secret"}


def test_meta_version(client) -> None:
    r = client.get("/v1/meta/version", headers=AUTH)
    assert r.status_code == 200
    body = r.json()
    assert body["name"] == "docscraper"
    assert body["version"]  # non-empty
    assert body["python_version"]  # non-empty
    assert body["robyn_version"]  # non-empty


def test_meta_version_requires_auth(client) -> None:
    r = client.get("/v1/meta/version")
    assert r.status_code == 401


def test_meta_config_redacts_secrets(api_settings) -> None:
    api_settings.api_token = "super-secret-token"
    api_settings.stream_token_secret = "another-secret"
    api_settings.notion_token = "secret-notion"
    app = create_app(api_settings)
    client = TestClient(app)
    r = client.get("/v1/meta/config", headers={"Authorization": "Bearer super-secret-token"})
    assert r.status_code == 200
    body = r.json()
    # The top-level keys are present and safe.
    assert body["api_host"]
    assert body["api_port"] == api_settings.api_port
    assert body["cors_origins"]
    # Secrets must not leak anywhere in the body.
    raw = r.text
    for secret in (
        "super-secret-token",
        "another-secret",
        "secret-notion",
    ):
        assert secret not in raw, f"secret leaked: {secret!r}"
    # ``extras`` may contain a key called ``api_token`` if the
    # caller inspects the dict; the value must be the redaction
    # sentinel.
    if "api_token" in body.get("extras", {}):
        assert body["extras"]["api_token"] == "***"


def test_meta_routes_returns_inventory(client) -> None:
    r = client.get("/v1/meta/routes", headers=AUTH)
    assert r.status_code == 200
    body = r.json()
    assert body["total"] == len(body["routes"])
    paths = {entry["path"] for entry in body["routes"]}
    # Spot-check a few well-known endpoints.
    for expected in ("/health", "/ready", "/v1/runs", "/v1/meta/version", "/v1/errors"):
        assert expected in paths, f"missing {expected} in route catalog"


def test_meta_routes_entries_have_required_fields(client) -> None:
    r = client.get("/v1/meta/routes", headers=AUTH)
    body = r.json()
    sample = body["routes"][0]
    for key in (
        "method",
        "path",
        "tag",
        "openapi_name",
        "summary",
        "deprecated",
        "auth_required",
        "include_in_schema",
        "response_statuses",
    ):
        assert key in sample, f"route entry missing {key!r}"


def test_meta_services_returns_topology(api_settings) -> None:
    app = create_app(api_settings)
    client = TestClient(app)
    r = client.get("/v1/meta/services", headers=AUTH)
    assert r.status_code == 200
    body = r.json()
    api_info = body["api"]
    assert api_info["name"] == "docscraper-api"
    assert api_info["port"] == api_settings.api_port
    assert api_info["docs_url"].endswith("/docs")
    assert api_info["openapi_url"].endswith("/openapi.json")
    assert api_info["cors_origins"]
    assert api_info["expected_frontend_origin"] in api_info["cors_origins"]


def test_meta_introspect_includes_meta_routes(api_settings) -> None:
    """The introspector should also pick up the /v1/meta/* routes."""
    from docscraper.api.introspect import introspect_routes

    app = create_app(api_settings)
    inventory = introspect_routes(app)
    meta_paths = {entry["path"] for entry in inventory if entry["tag"] == "meta"}
    assert meta_paths == {
        "/v1/meta/version",
        "/v1/meta/config",
        "/v1/meta/routes",
        "/v1/meta/services",
    }
