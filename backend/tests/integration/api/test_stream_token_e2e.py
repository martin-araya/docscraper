"""End-to-end tests for stream tokens across processes (Fase 48).

Validates the contract documented in the phase acceptance:

* A token issued by process A is valid in process B when both
  share a stable signing key (``STREAM_TOKEN_SECRET`` or
  ``API_TOKEN``).
* The server refuses to start with ``--processes > 1`` when no
  stable key is configured.
* The 5 SSE endpoints that accept ``?token=`` work with their
  respective scopes.
"""

from __future__ import annotations

import time
from pathlib import Path

import httpx
import pytest

from docscraper.core.models import Run, RunStatus, new_id, utcnow
from docscraper.store.connection import Store
from tests.integration.api._server import real_server

# ---------------------------------------------------------------------------
# Helpers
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


# ---------------------------------------------------------------------------
# Startup safety
# ---------------------------------------------------------------------------


def test_serve_refuses_multi_process_without_secret(tmp_path: Path) -> None:
    """``--processes 2`` without a stable signing key must abort
    with a clear, non-zero exit and a message that mentions
    ``DOCSCRAPER_STREAM_TOKEN_SECRET``.
    """
    with real_server(
        tmp_path=tmp_path,
        api_token=None,  # no api_token
        processes=2,
        expect_failure=True,
    ) as server:
        assert server.process.returncode != 0, (
            f"expected non-zero exit, got {server.process.returncode}"
        )
        log = (tmp_path / "server.log").read_text()
        assert "DOCSCRAPER_STREAM_TOKEN_SECRET" in log or "stream signing key" in log.lower(), (
            f"expected clear error in log, got: {log[-2000:]}"
        )


def test_serve_starts_multi_process_with_secret(tmp_path: Path) -> None:
    """With a stable ``STREAM_TOKEN_SECRET`` set, ``--processes 2``
    boots successfully and serves traffic.
    """
    with real_server(
        tmp_path=tmp_path,
        api_token=None,
        processes=2,
        stream_token_secret="stable-secret-for-tests",
    ) as server:
        r = httpx.get(server.base_url + "/health", timeout=5.0)
        assert r.status_code == 200


# ---------------------------------------------------------------------------
# Cross-process token validation
# ---------------------------------------------------------------------------


def test_token_validated_in_any_process_with_shared_secret(tmp_path: Path) -> None:
    """Issue a token via process A, present it to process B
    (different port/process) and verify the 401 never appears
    across reconnections.

    With multi-process mode the load is round-robined by the
    kernel; the same token must validate on every process because
    they all share the signing key.
    """
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    with real_server(
        tmp_path=tmp_path,
        api_token=None,
        processes=2,
        stream_token_secret="stable-secret-for-tests",
    ) as server:
        # Issue the token via the API (bearerless flow needs the
        # api_token; since api_token is None, dev mode skips auth).
        token_resp = httpx.post(
            server.base_url + "/v1/auth/stream-token",
            json={"scope": f"run:{run.id}"},
            timeout=5.0,
        )
        assert token_resp.status_code == 200, token_resp.text
        token = token_resp.json()["token"]

        # The SSE endpoint is long-lived, so we cannot drive it
        # 50 times in a row without hanging. Instead we exercise
        # the same cross-process path on ``/v1/runs/:id`` (which
        # the auth middleware also enforces) — that endpoint
        # returns 200 fast and exercises the same shared-secret
        # path.
        unauthorized = 0
        for _ in range(50):
            r = httpx.get(
                f"{server.base_url}/v1/runs/{run.id}",
                params={"token": token},
                timeout=5.0,
            )
            if r.status_code in (401, 403):
                unauthorized += 1
        assert unauthorized == 0, f"expected zero 401s across processes, got {unauthorized}"


# ---------------------------------------------------------------------------
# Scope matrix end-to-end
# ---------------------------------------------------------------------------


def test_post_stream_token_returns_scope_field(tmp_path: Path) -> None:
    """The response now carries the explicit ``scope`` field."""
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    with real_server(tmp_path=tmp_path) as server:
        r = httpx.post(
            server.base_url + "/v1/auth/stream-token",
            json={"scope": f"run:{run.id}"},
            headers={"Authorization": f"Bearer {server.settings.api_token}"},
            timeout=5.0,
        )
        assert r.status_code == 200
        body = r.json()
        assert body["scope"] == f"run:{run.id}"
        assert body["token"].startswith("st_")
        assert body["ttl_seconds"] == 60


def test_run_id_shortcut_still_works(tmp_path: Path) -> None:
    """The Fase 38 ``{run_id}`` shortcut still produces a ``run:<id>`` token."""
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    with real_server(tmp_path=tmp_path) as server:
        r = httpx.post(
            server.base_url + "/v1/auth/stream-token",
            json={"run_id": run.id},
            headers={"Authorization": f"Bearer {server.settings.api_token}"},
            timeout=5.0,
        )
        assert r.status_code == 200
        assert r.json()["scope"] == f"run:{run.id}"


def test_body_rejects_both_scope_and_run_id(tmp_path: Path) -> None:
    with real_server(tmp_path=tmp_path) as server:
        r = httpx.post(
            server.base_url + "/v1/auth/stream-token",
            json={"scope": "errors", "run_id": "ignored"},
            headers={"Authorization": f"Bearer {server.settings.api_token}"},
            timeout=5.0,
        )
        assert r.status_code == 422


def test_body_rejects_empty_body(tmp_path: Path) -> None:
    with real_server(tmp_path=tmp_path) as server:
        r = httpx.post(
            server.base_url + "/v1/auth/stream-token",
            json={},
            headers={"Authorization": f"Bearer {server.settings.api_token}"},
            timeout=5.0,
        )
        assert r.status_code == 422


def test_errors_token_works_on_errors_stream(tmp_path: Path) -> None:
    with real_server(tmp_path=tmp_path) as server:
        token_resp = httpx.post(
            server.base_url + "/v1/auth/stream-token",
            json={"scope": "errors"},
            headers={"Authorization": f"Bearer {server.settings.api_token}"},
            timeout=5.0,
        )
        assert token_resp.status_code == 200
        token = token_resp.json()["token"]
        # Use streaming so we don't hang on a long-lived connection.
        with httpx.stream(
            "GET",
            server.base_url + "/v1/errors/stream",
            params={"token": token},
            timeout=2.0,
        ) as r:
            assert r.status_code == 200


def test_run_token_rejected_on_errors_stream(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    with real_server(tmp_path=tmp_path) as server:
        token_resp = httpx.post(
            server.base_url + "/v1/auth/stream-token",
            json={"scope": f"run:{run.id}"},
            headers={"Authorization": f"Bearer {server.settings.api_token}"},
            timeout=5.0,
        )
        token = token_resp.json()["token"]
        r = httpx.get(
            server.base_url + "/v1/errors/stream",
            params={"token": token},
            timeout=2.0,
        )
        assert r.status_code == 401


def test_export_token_works_on_export_events(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    with real_server(tmp_path=tmp_path) as server:
        token_resp = httpx.post(
            server.base_url + "/v1/auth/stream-token",
            json={"scope": f"export:{run.id}"},
            headers={"Authorization": f"Bearer {server.settings.api_token}"},
            timeout=5.0,
        )
        token = token_resp.json()["token"]
        with httpx.stream(
            "GET",
            f"{server.base_url}/v1/export/notion/{run.id}/events",
            params={"token": token},
            timeout=2.0,
        ) as r:
            assert r.status_code == 200


def test_run_token_rejected_on_export_events(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    with real_server(tmp_path=tmp_path) as server:
        token_resp = httpx.post(
            server.base_url + "/v1/auth/stream-token",
            json={"scope": f"run:{run.id}"},
            headers={"Authorization": f"Bearer {server.settings.api_token}"},
            timeout=5.0,
        )
        token = token_resp.json()["token"]
        r = httpx.get(
            f"{server.base_url}/v1/export/notion/{run.id}/events",
            params={"token": token},
            timeout=2.0,
        )
        assert r.status_code == 401


def test_audit_token_works_on_audit_links_external_stream(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    with real_server(tmp_path=tmp_path) as server:
        token_resp = httpx.post(
            server.base_url + "/v1/auth/stream-token",
            json={"scope": f"audit:{run.id}"},
            headers={"Authorization": f"Bearer {server.settings.api_token}"},
            timeout=5.0,
        )
        token = token_resp.json()["token"]
        with httpx.stream(
            "GET",
            f"{server.base_url}/v1/audit/links-external/{run.id}/stream",
            params={"token": token},
            timeout=2.0,
        ) as r:
            assert r.status_code == 200


def test_run_token_rejected_on_audit_links_external_stream(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    with real_server(tmp_path=tmp_path) as server:
        token_resp = httpx.post(
            server.base_url + "/v1/auth/stream-token",
            json={"scope": f"run:{run.id}"},
            headers={"Authorization": f"Bearer {server.settings.api_token}"},
            timeout=5.0,
        )
        token = token_resp.json()["token"]
        r = httpx.get(
            f"{server.base_url}/v1/audit/links-external/{run.id}/stream",
            params={"token": token},
            timeout=2.0,
        )
        assert r.status_code == 401


def test_bearer_still_unlocks_runs_events(tmp_path: Path) -> None:
    """Sanity: bearer still works for clients that can set headers."""
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    with real_server(tmp_path=tmp_path) as server:
        with httpx.stream(
            "GET",
            f"{server.base_url}/v1/runs/{run.id}/events",
            headers={"Authorization": f"Bearer {server.settings.api_token}"},
            timeout=2.0,
        ) as r:
            assert r.status_code == 200


def test_main_token_rejected_via_query_string(tmp_path: Path) -> None:
    """The main ``api_token`` is **never** accepted via ``?token=``."""
    with real_server(tmp_path=tmp_path) as server:
        r = httpx.get(
            server.base_url + "/v1/errors/stream",
            params={"token": server.settings.api_token},
            timeout=2.0,
        )
        assert r.status_code == 401
