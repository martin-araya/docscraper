"""End-to-end CORS + stream-token tests against a real Robyn server (Phase 38).

The TestClient-based unit tests cover the in-process pipeline, but
the middleware's preflight short-circuit, the CORS headers added
by ``after_request``, and the ``?token=st_`` SSE path all need a
real socket. These tests use the same ``real_server`` harness as
the Fase 26 E2E tests.
"""

from __future__ import annotations

from collections.abc import Iterator

import httpx
import pytest

from tests.integration.api._server import real_server


@pytest.fixture
def server(tmp_path) -> Iterator:
    with real_server(tmp_path=tmp_path) as srv:
        yield srv


# ---------------------------------------------------------------------------
# CORS preflight
# ---------------------------------------------------------------------------


def test_preflight_allowed_origin_returns_204(server) -> None:
    resp = httpx.options(
        server.base_url + "/v1/runs",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "Authorization,Content-Type",
        },
    )
    assert resp.status_code == 204
    assert resp.headers.get("access-control-allow-origin") == "http://localhost:3000"
    assert "POST" in resp.headers.get("access-control-allow-methods", "")
    assert "Authorization" in resp.headers.get("access-control-allow-headers", "")
    assert resp.headers.get("access-control-max-age") == "600"
    assert "Origin" in resp.headers.get("vary", "")


def test_preflight_disallowed_origin_returns_403(server) -> None:
    resp = httpx.options(
        server.base_url + "/v1/runs",
        headers={
            "Origin": "http://evil.example",
            "Access-Control-Request-Method": "POST",
        },
    )
    assert resp.status_code == 403
    assert "access-control-allow-origin" not in resp.headers


def test_normal_request_echoes_allowed_origin(server) -> None:
    resp = httpx.get(
        server.base_url + "/v1/runs",
        headers={
            "Origin": "http://localhost:3000",
            "Authorization": "Bearer integration-secret",
        },
    )
    assert resp.status_code == 200
    assert resp.headers.get("access-control-allow-origin") == "http://localhost:3000"
    assert "X-Request-ID" in resp.headers.get("access-control-expose-headers", "")
    assert resp.headers.get("vary") == "Origin"


def test_normal_request_no_cors_headers_for_unknown_origin(server) -> None:
    resp = httpx.get(
        server.base_url + "/v1/runs",
        headers={
            "Origin": "http://evil.example",
            "Authorization": "Bearer integration-secret",
        },
    )
    assert resp.status_code == 200
    assert "access-control-allow-origin" not in resp.headers


# ---------------------------------------------------------------------------
# Stream tokens
# ---------------------------------------------------------------------------


def _seed_run(base_url: str) -> str:
    """Create a run via ``POST /v1/runs`` and return its id."""
    resp = httpx.post(
        base_url + "/v1/runs",
        json={"tech": "actix", "version": "1.0"},
        headers={"Authorization": "Bearer integration-secret"},
    )
    assert resp.status_code == 202, resp.text
    return resp.json()["run"]["id"]


def test_post_stream_token_issues_token_for_known_run(server) -> None:
    run_id = _seed_run(server.base_url)
    resp = httpx.post(
        server.base_url + "/v1/auth/stream-token",
        json={"run_id": run_id},
        headers={"Authorization": "Bearer integration-secret"},
    )
    assert resp.status_code == 200, resp.text
    body = resp.json()
    assert body["token"].startswith("st_")
    assert body["ttl_seconds"] == 60
    assert body["expires_at"] > 0


def test_post_stream_token_404_for_missing_run(server) -> None:
    resp = httpx.post(
        server.base_url + "/v1/auth/stream-token",
        json={"run_id": "no-such-run"},
        headers={"Authorization": "Bearer integration-secret"},
    )
    assert resp.status_code == 404
    assert "not_found" in resp.json()["type"]


def test_post_stream_token_401_without_auth(server) -> None:
    resp = httpx.post(
        server.base_url + "/v1/auth/stream-token",
        json={"run_id": "anything"},
    )
    assert resp.status_code == 401


def test_stream_token_authenticates_sse(server) -> None:
    """The token issued by ``POST /v1/auth/stream-token`` unlocks
    ``GET /v1/runs/:id/events`` without the bearer header.

    Robyn's Rust layer keeps the SSE stream open until the run
    reaches a terminal state, so we cancel the connection after a
    short timeout and assert the server emitted at least one byte
    (i.e. didn't 401)."""
    run_id = _seed_run(server.base_url)
    token_resp = httpx.post(
        server.base_url + "/v1/auth/stream-token",
        json={"run_id": run_id},
        headers={"Authorization": "Bearer integration-secret"},
    )
    assert token_resp.status_code == 200
    token = token_resp.json()["token"]

    chunks: list[bytes] = []
    with httpx.stream(
        "GET",
        server.base_url + f"/v1/runs/{run_id}/events",
        params={"token": token},
        timeout=2.0,
    ) as resp:
        # If the server 401'd, the response would already be
        # closed with a small JSON body; if it accepted the token,
        # the stream stays open and we read at least the headers
        # (which contain 200).
        assert resp.status_code == 200, resp.read()
        for chunk in resp.iter_bytes():
            chunks.append(chunk)
            if b"event:" in chunk or b"data:" in chunk:
                break
    # We don't insist on a full event (the run may not produce one
    # in the time window), but the server must have responded
    # successfully and not 401/403.
    assert chunks, "no bytes received from SSE stream"


def test_stream_token_rejects_api_token_in_query(server) -> None:
    run_id = _seed_run(server.base_url)
    resp = httpx.get(
        server.base_url + f"/v1/runs/{run_id}/events",
        params={"token": "integration-secret"},
        timeout=2.0,
    )
    assert resp.status_code == 401


def test_stream_token_rejects_token_for_different_run(server) -> None:
    run_a = _seed_run(server.base_url)
    run_b = _seed_run(server.base_url)
    token = httpx.post(
        server.base_url + "/v1/auth/stream-token",
        json={"run_id": run_a},
        headers={"Authorization": "Bearer integration-secret"},
    ).json()["token"]
    resp = httpx.get(
        server.base_url + f"/v1/runs/{run_b}/events",
        params={"token": token},
        timeout=2.0,
    )
    assert resp.status_code == 401
