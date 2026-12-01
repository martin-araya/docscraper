"""CORS verification for the Bloque K suite (Fase 46).

Exercises the actual CORS implementation against a real Robyn
server with a mix of allowed and disallowed origins, preflight
(``OPTIONS``) and actual (``GET``) requests.

Findings
--------
* **critical**: a disallowed origin gets ``Access-Control-Allow-Origin``
  echoed back, **or** credentials are exposed for ``*``.
* **critical**: a preflight from a disallowed origin returns 200.
* **major**: an allowed origin's preflight is missing a required
  header (``Allow-Methods``, ``Allow-Headers``, ``Max-Age``).
"""

from __future__ import annotations

import pytest

ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]
DISALLOWED_ORIGINS = [
    "http://evil.example",
    "http://attacker.com",
    "null",
]


@pytest.mark.block_k_critical
@pytest.mark.parametrize("origin", ALLOWED_ORIGINS)
def test_preflight_allowed_origin_returns_204(real, origin: str) -> None:
    import httpx

    r = httpx.options(
        f"{real.base_url}/v1/runs",
        headers={
            "Origin": origin,
            "Access-Control-Request-Method": "GET",
            "Access-Control-Request-Headers": "authorization,content-type",
        },
    )
    assert r.status_code in (200, 204), f"got {r.status_code} for origin {origin}"
    # Echo back the origin (not ``*``) so credentials can be safe.
    assert r.headers.get("access-control-allow-origin") == origin
    # Methods / headers / max-age must be present.
    assert r.headers.get("access-control-allow-methods"), "Allow-Methods missing"
    assert r.headers.get("access-control-allow-headers"), "Allow-Headers missing"
    assert r.headers.get("access-control-max-age"), "Max-Age missing"
    assert r.headers.get("vary") and "Origin" in r.headers["vary"]


@pytest.mark.block_k_critical
@pytest.mark.parametrize("origin", DISALLOWED_ORIGINS)
def test_preflight_disallowed_origin_returns_403_without_cors_headers(real, origin: str) -> None:
    import httpx

    r = httpx.options(
        f"{real.base_url}/v1/runs",
        headers={
            "Origin": origin,
            "Access-Control-Request-Method": "GET",
            "Access-Control-Request-Headers": "authorization",
        },
    )
    assert r.status_code == 403, f"got {r.status_code} for origin {origin!r}"
    # Critical: no CORS headers leaked to a disallowed origin.
    assert "access-control-allow-origin" not in {k.lower() for k in r.headers}, (
        f"CORS Allow-Origin leaked for disallowed origin {origin!r}: {dict(r.headers)!r}"
    )


@pytest.mark.block_k_critical
@pytest.mark.parametrize("origin", DISALLOWED_ORIGINS)
def test_actual_request_disallowed_origin_has_no_cors_headers(real, origin: str) -> None:
    """A non-preflight request from a disallowed origin must not echo CORS."""
    import httpx

    r = httpx.get(
        f"{real.base_url}/v1/runs",
        headers={"Origin": origin, "Authorization": "Bearer integration-secret"},
    )
    assert r.status_code == 200  # the API itself returns 200 for allowed token
    assert "access-control-allow-origin" not in {k.lower() for k in r.headers}, (
        f"disallowed origin {origin!r} got CORS Allow-Origin"
    )


@pytest.mark.block_k_critical
@pytest.mark.parametrize("origin", ALLOWED_ORIGINS)
def test_actual_request_allowed_origin_exposes_acao(real, origin: str) -> None:
    import httpx

    r = httpx.get(
        f"{real.base_url}/v1/runs",
        headers={"Origin": origin, "Authorization": "Bearer integration-secret"},
    )
    assert r.status_code == 200
    assert r.headers.get("access-control-allow-origin") == origin


@pytest.mark.block_k_critical
def test_health_endpoint_has_no_cors_restrictions(real) -> None:
    """The /health endpoint is public and must be reachable from any origin.

    The CORS layer should not 403 a GET to /health just because the
    Origin header is set to something exotic.
    """
    import httpx

    r = httpx.get(f"{real.base_url}/health", headers={"Origin": "http://anywhere.example"})
    assert r.status_code == 200
    # The body should look like a health response, not a CORS error.
    body = r.json()
    assert body.get("ok") is True or body.get("status") in {"ok", "ready"}
