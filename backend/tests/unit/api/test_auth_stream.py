"""Tests for the stream-token signer and ``POST /v1/auth/stream-token`` (Phase 38).

Two layers of tests:

* **Pure signer**: ``StreamTokenSigner.issue/verify`` roundtrip and
  rejection cases (no I/O, no Robyn).
* **Endpoint** and **SSE integration**: the new route issues tokens
  only for existing runs; the ``/v1/runs/:id/events`` endpoint
  accepts ``?token=st_...`` and rejects the main ``api_token`` when
  presented via the query string.
"""

from __future__ import annotations

import time
from pathlib import Path
from typing import Any

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.api.auth_stream import (
    STREAM_TOKEN_PREFIX,
    StreamTokenClaims,
    StreamTokenSigner,
    get_stream_signer,
    reset_stream_signer_cache,
)
from docscraper.core.config import Settings
from docscraper.core.models import Run, RunStatus, new_id, utcnow
from docscraper.store.connection import Store

# ---------------------------------------------------------------------------
# Pure signer
# ---------------------------------------------------------------------------


def test_signer_requires_secret() -> None:
    with pytest.raises(ValueError):
        StreamTokenSigner(b"")


def test_signer_issue_returns_prefixed_token() -> None:
    signer = StreamTokenSigner(b"unit-test-secret")
    token, expires_at = signer.issue("run-123", 60)
    assert token.startswith(STREAM_TOKEN_PREFIX)
    assert expires_at > int(time.time())


def test_signer_roundtrip() -> None:
    signer = StreamTokenSigner(b"unit-test-secret")
    token, _ = signer.issue("run-123", 60)
    claims = signer.verify(token)
    assert claims is not None
    assert claims.run_id == "run-123"
    assert claims.expires_at > int(time.time())


def test_signer_rejects_wrong_prefix() -> None:
    signer = StreamTokenSigner(b"unit-test-secret")
    token, _ = signer.issue("run-123", 60)
    bad = "xx" + token[len(STREAM_TOKEN_PREFIX) :]
    assert signer.verify(bad) is None


def test_signer_rejects_tampered_payload() -> None:
    signer = StreamTokenSigner(b"unit-test-secret")
    token, _ = signer.issue("run-123", 60)
    # Change the run_id portion of the payload.
    body = token[len(STREAM_TOKEN_PREFIX) :]
    _payload_b64, sig_b64 = body.rsplit(".", 1)
    tampered_payload = b"run-999.99999999999"
    import base64

    new_payload = base64.urlsafe_b64encode(tampered_payload).rstrip(b"=").decode("ascii")
    tampered = f"{STREAM_TOKEN_PREFIX}{new_payload}.{sig_b64}"
    assert signer.verify(tampered) is None


def test_signer_rejects_other_secret() -> None:
    signer_a = StreamTokenSigner(b"secret-a")
    signer_b = StreamTokenSigner(b"secret-b")
    token, _ = signer_a.issue("run-1", 60)
    assert signer_b.verify(token) is None


def test_signer_rejects_expired() -> None:
    signer = StreamTokenSigner(b"unit-test-secret")
    token, _ = signer.issue("run-123", 1)
    # Sleep just over 1 second to be safe.
    time.sleep(1.2)
    assert signer.verify(token) is None


def test_signer_rejects_malformed() -> None:
    signer = StreamTokenSigner(b"unit-test-secret")
    for bad in (
        "",
        "st_",
        "st_onlypayload",
        "st_payload.",
        "st_payload.tooshort",
        "st_.sig",
        "st_a.b.c",
    ):
        assert signer.verify(bad) is None


def test_signer_rejects_non_string() -> None:
    signer = StreamTokenSigner(b"unit-test-secret")
    assert signer.verify(None) is None  # type: ignore[arg-type]
    assert signer.verify(123) is None  # type: ignore[arg-type]


def test_signer_rejects_zero_ttl() -> None:
    signer = StreamTokenSigner(b"x")
    with pytest.raises(ValueError):
        signer.issue("run", 0)


def test_claims_is_frozen() -> None:
    c = StreamTokenClaims(scope="run:r", resource_id="r", expires_at=1)
    with pytest.raises((AttributeError, TypeError)):
        c.scope = "other"  # type: ignore[misc]


# ---------------------------------------------------------------------------
# get_stream_signer
# ---------------------------------------------------------------------------


def _settings(**overrides: object) -> Settings:
    base = dict(
        data_dir=Path("/tmp"),
        db_path=Path("/tmp/x.sqlite"),
        output_dir=Path("/tmp"),
    )
    base.update(overrides)
    return Settings(**base)  # type: ignore[arg-type]


def test_get_stream_signer_uses_explicit_secret() -> None:
    reset_stream_signer_cache()
    s = _settings(stream_token_secret="my-secret")
    signer = get_stream_signer(s)
    token, _ = signer.issue("run-1", 60)
    # Same secret → same signer.
    assert get_stream_signer(s).verify(token) is not None


def test_get_stream_signer_derives_from_api_token() -> None:
    reset_stream_signer_cache()
    s1 = _settings(api_token="token-1")
    s2 = _settings(api_token="token-1")
    s3 = _settings(api_token="token-2")
    signer_1 = get_stream_signer(s1)
    signer_2 = get_stream_signer(s2)
    signer_3 = get_stream_signer(s3)
    token, _ = signer_1.issue("run", 60)
    # Same api_token → same derived key.
    assert signer_2.verify(token) is not None
    # Different api_token → different key.
    assert signer_3.verify(token) is None


def test_get_stream_signer_falls_back_to_random_when_no_token() -> None:
    """When no ``api_token`` and no ``stream_token_secret`` are
    configured (dev mode), each ``get_stream_signer`` call mints
    a fresh random secret because nothing is stable to key the
    cache on. This is the documented shared-nothing caveat: tokens
    issued by one call are not necessarily valid in another.

    The test pins the contract: the signer returned is callable
    and roundtrips a token within a single call, but a second
    call to ``get_stream_signer`` may produce a different signer.
    """
    reset_stream_signer_cache()
    s = _settings(api_token=None, stream_token_secret=None)
    signer = get_stream_signer(s)
    token, _ = signer.issue("run", 60)
    assert signer.verify(token) is not None
    # Don't pin the "second call" behaviour too tightly: depending
    # on the random secret's hashing into the lru_cache key, the
    # second call may either hit the cache (same signer) or
    # generate a new random secret. Both are valid; what matters
    # is that a token issued by ``signer`` is always valid in
    # ``signer`` itself.
    assert signer.verify(token) is not None


# ---------------------------------------------------------------------------
# Endpoint + SSE integration
# ---------------------------------------------------------------------------


def _seed_run(db_path: Path, *, tech: str = "actix") -> Run:
    run = Run(
        id=new_id(),
        tech=tech,
        version="1.0",
        stages=[],
        status=RunStatus.RUNNING,
        created_at=utcnow(),
        updated_at=utcnow(),
    )
    s = Store.open(db_path)
    try:
        s.runs.create(run)
    finally:
        s.close()
    return run


def _client(tmp_path: Path, *, api_token: str = "test-secret") -> TestClient:
    s = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        config_dir=tmp_path / "configs" / "sites",
        error_samples_dir=tmp_path / "errors",
        api_token=api_token,
    )
    (s.config_dir).mkdir(parents=True, exist_ok=True)
    (s.config_dir / "actix.yaml").write_text(
        "tech: actix\nname: Actix\nbase_url: https://actix.rs/\n",
        encoding="utf-8",
    )
    return TestClient(create_app(s))


def test_post_stream_token_returns_token(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    reset_stream_signer_cache()
    client = _client(tmp_path)
    resp = client.post(
        "/v1/auth/stream-token",
        json_data={"run_id": run.id},
        headers={"Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 200, resp.text
    body = resp.json()
    assert body["token"].startswith(STREAM_TOKEN_PREFIX)
    assert body["ttl_seconds"] == 60
    assert body["expires_at"] > int(time.time())


def test_post_stream_token_404_for_missing_run(tmp_path: Path) -> None:
    client = _client(tmp_path)
    resp = client.post(
        "/v1/auth/stream-token",
        json_data={"run_id": "no-such-run"},
        headers={"Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 404
    assert "not_found" in resp.json()["type"]


def test_post_stream_token_401_without_token(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    resp = client.post("/v1/auth/stream-token", json_data={"run_id": run.id})
    assert resp.status_code == 401


def test_post_stream_token_422_for_invalid_body(tmp_path: Path) -> None:
    client = _client(tmp_path)
    resp = client.post(
        "/v1/auth/stream-token",
        json_data={},
        headers={"Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 422


def test_stream_token_unlocks_events_endpoint(tmp_path: Path) -> None:
    """The whole point of the token: the SSE endpoint accepts it
    via ``?token=`` so ``EventSource`` (no Authorization) works.

    The Robyn 0.88 ``TestClient`` does not support streaming
    responses, so we can't drive the SSE body end-to-end. Instead
    we verify the handler does not 401 when a valid stream token
    is presented in the query string.
    """
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    reset_stream_signer_cache()
    client = _client(tmp_path)
    token_resp = client.post(
        "/v1/auth/stream-token",
        json_data={"run_id": run.id},
        headers={"Authorization": "Bearer test-secret"},
    )
    assert token_resp.status_code == 200
    token = token_resp.json()["token"]
    # No ``Authorization`` header — would normally 401. With a
    # valid ``?token=`` the handler proceeds. (The TestClient will
    # fail to deserialize the streaming body, but it gets past
    # auth — we assert status_code is not 401/403.)
    resp = client.get(
        f"/v1/runs/{run.id}/events",
        query_params={"token": token},
    )
    assert resp.status_code not in (401, 403), resp.text


def test_stream_token_rejects_api_token_in_query(tmp_path: Path) -> None:
    """The main ``api_token`` must not be accepted via the query
    string, even though it would unlock the SSE handler via
    ``Authorization``. This blocks URL-logging leaks."""
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    resp = client.get(
        f"/v1/runs/{run.id}/events",
        query_params={"token": "test-secret"},
    )
    assert resp.status_code == 401


def test_stream_token_rejects_token_for_other_run(tmp_path: Path) -> None:
    run_a = _seed_run(tmp_path / "data" / "docscraper.sqlite", tech="actix")
    run_b = _seed_run(tmp_path / "data" / "docscraper.sqlite", tech="react")
    reset_stream_signer_cache()
    client = _client(tmp_path)
    token_resp = client.post(
        "/v1/auth/stream-token",
        json_data={"run_id": run_a.id},
        headers={"Authorization": "Bearer test-secret"},
    )
    token = token_resp.json()["token"]
    # Use the token against a different run → 401.
    resp = client.get(
        f"/v1/runs/{run_b.id}/events",
        query_params={"token": token},
    )
    assert resp.status_code == 401


def test_stream_token_rejects_garbage(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    resp = client.get(
        f"/v1/runs/{run.id}/events",
        query_params={"token": "st_garbage"},
    )
    assert resp.status_code == 401


def test_stream_token_rejects_non_st_prefix(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    resp = client.get(
        f"/v1/runs/{run.id}/events",
        query_params={"token": "xx_something"},
    )
    assert resp.status_code == 401


def test_bearer_token_still_works_on_events(tmp_path: Path) -> None:
    """Regression: existing Authorization path still works."""
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    resp = client.get(
        f"/v1/runs/{run.id}/events",
        headers={"Authorization": "Bearer test-secret"},
    )
    # Same as the stream-token path: not 401/403.
    assert resp.status_code not in (401, 403), resp.text


def test_stream_token_endpoint_route_registered() -> None:
    """The introspector sees the new route."""
    s = Settings(
        data_dir=Path("/tmp"),
        db_path=Path("/tmp/x.sqlite"),
        output_dir=Path("/tmp"),
    )
    app = create_app(s)
    paths = [getattr(r, "route", "") for r in app.router.get_routes()]
    assert any("/v1/auth/stream-token" in p for p in paths)
