"""Scope by endpoint matrix (Fase 48).

Each SSE endpoint must accept a stream token only when its scope
matches. The matrix below covers every supported scope against
every SSE endpoint that accepts a stream token, plus a couple of
negative cases (wrong scope, wrong resource id, wrong prefix,
garbage, api_token-as-query).

The :class:`robyn.testing.TestClient` does not support streaming
responses (Fase 23 caveat), so we can't drive the SSE body
end-to-end. Instead we assert the handler does not return 401
when the scope is right and does return 401 when it isn't.
"""

from __future__ import annotations

from pathlib import Path

from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.api.auth_stream import (
    STREAM_TOKEN_PREFIX,
    get_stream_signer,
    reset_stream_signer_cache,
)
from docscraper.core.config import Settings
from docscraper.core.models import Run, RunStatus, new_id, utcnow
from docscraper.store.connection import Store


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


def _make_token(scope: str, *, run_id: str | None) -> str:
    """Issue a token directly via the signer (no HTTP)."""
    from docscraper.api.auth_stream import StreamTokenSigner

    return StreamTokenSigner(b"test-secret-derived").issue_scope(
        scope if run_id is None else f"{scope}:{run_id}",
        ttl_seconds=60,
    )[0]


# ---------------------------------------------------------------------------
# /v1/runs/:run_id/events  —  scope: run:<run_id>
# ---------------------------------------------------------------------------


def test_runs_events_accepts_run_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    reset_stream_signer_cache()
    client = _client(tmp_path)
    # Use the api_token we configured (``test-secret``) as the
    # signing key (the dev fallback derives the key from
    # ``api_token``).
    s = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        api_token="test-secret",
    )
    token = get_stream_signer(s).issue_scope(f"run:{run.id}", ttl_seconds=60)[0]
    resp = client.get(
        f"/v1/runs/{run.id}/events",
        query_params={"token": token},
    )
    assert resp.status_code not in (401, 403), resp.text


def test_runs_events_rejects_export_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    token = _make_token("export", run_id=run.id)
    resp = client.get(
        f"/v1/runs/{run.id}/events",
        query_params={"token": token},
    )
    assert resp.status_code == 401


def test_runs_events_rejects_audit_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    token = _make_token("audit", run_id=run.id)
    resp = client.get(
        f"/v1/runs/{run.id}/events",
        query_params={"token": token},
    )
    assert resp.status_code == 401


def test_runs_events_rejects_errors_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    token = _make_token("errors", run_id=None)
    resp = client.get(
        f"/v1/runs/{run.id}/events",
        query_params={"token": token},
    )
    assert resp.status_code == 401


def test_runs_events_rejects_run_for_different_run(tmp_path: Path) -> None:
    run_a = _seed_run(tmp_path / "data" / "docscraper.sqlite", tech="actix")
    run_b = _seed_run(tmp_path / "data" / "docscraper.sqlite", tech="react")
    reset_stream_signer_cache()
    client = _client(tmp_path)
    s = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        api_token="test-secret",
    )
    token = get_stream_signer(s).issue_scope(f"run:{run_a.id}", ttl_seconds=60)[0]
    resp = client.get(
        f"/v1/runs/{run_b.id}/events",
        query_params={"token": token},
    )
    assert resp.status_code == 401


# ---------------------------------------------------------------------------
# /v1/errors/stream  —  scope: errors
# ---------------------------------------------------------------------------


def test_errors_stream_accepts_errors_scope(tmp_path: Path) -> None:
    client = _client(tmp_path)
    s = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        api_token="test-secret",
    )
    token = get_stream_signer(s).issue_scope("errors", ttl_seconds=60)[0]
    resp = client.get("/v1/errors/stream", query_params={"token": token})
    assert resp.status_code not in (401, 403), resp.text


def test_errors_stream_rejects_run_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    token = _make_token("run", run_id=run.id)
    resp = client.get("/v1/errors/stream", query_params={"token": token})
    assert resp.status_code == 401


def test_errors_stream_rejects_export_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    token = _make_token("export", run_id=run.id)
    resp = client.get("/v1/errors/stream", query_params={"token": token})
    assert resp.status_code == 401


def test_errors_stream_rejects_audit_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    token = _make_token("audit", run_id=run.id)
    resp = client.get("/v1/errors/stream", query_params={"token": token})
    assert resp.status_code == 401


# ---------------------------------------------------------------------------
# /v1/audit/links-external/:run_id/stream  —  scope: audit:<run_id>
# ---------------------------------------------------------------------------


def test_audit_links_external_accepts_audit_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    reset_stream_signer_cache()
    client = _client(tmp_path)
    s = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        api_token="test-secret",
    )
    token = get_stream_signer(s).issue_scope(f"audit:{run.id}", ttl_seconds=60)[0]
    resp = client.get(
        f"/v1/audit/links-external/{run.id}/stream",
        query_params={"token": token},
    )
    assert resp.status_code not in (401, 403), resp.text


def test_audit_links_external_rejects_run_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    token = _make_token("run", run_id=run.id)
    resp = client.get(
        f"/v1/audit/links-external/{run.id}/stream",
        query_params={"token": token},
    )
    assert resp.status_code == 401


def test_audit_links_external_rejects_export_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    token = _make_token("export", run_id=run.id)
    resp = client.get(
        f"/v1/audit/links-external/{run.id}/stream",
        query_params={"token": token},
    )
    assert resp.status_code == 401


def test_audit_links_external_rejects_errors_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    token = _make_token("errors", run_id=None)
    resp = client.get(
        f"/v1/audit/links-external/{run.id}/stream",
        query_params={"token": token},
    )
    assert resp.status_code == 401


# ---------------------------------------------------------------------------
# /v1/export/notion/:run_id/events  —  scope: export:<run_id>
# ---------------------------------------------------------------------------


def test_export_events_accepts_export_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    reset_stream_signer_cache()
    client = _client(tmp_path)
    s = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        api_token="test-secret",
    )
    token = get_stream_signer(s).issue_scope(f"export:{run.id}", ttl_seconds=60)[0]
    resp = client.get(
        f"/v1/export/notion/{run.id}/events",
        query_params={"token": token},
    )
    assert resp.status_code not in (401, 403), resp.text


def test_export_events_rejects_run_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    token = _make_token("run", run_id=run.id)
    resp = client.get(
        f"/v1/export/notion/{run.id}/events",
        query_params={"token": token},
    )
    assert resp.status_code == 401


def test_export_events_rejects_audit_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    token = _make_token("audit", run_id=run.id)
    resp = client.get(
        f"/v1/export/notion/{run.id}/events",
        query_params={"token": token},
    )
    assert resp.status_code == 401


def test_export_events_rejects_errors_scope(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    token = _make_token("errors", run_id=None)
    resp = client.get(
        f"/v1/export/notion/{run.id}/events",
        query_params={"token": token},
    )
    assert resp.status_code == 401


# ---------------------------------------------------------------------------
# Negative cases shared by every endpoint
# ---------------------------------------------------------------------------


def test_api_token_in_query_rejected_everywhere(tmp_path: Path) -> None:
    """The main ``api_token`` is **never** accepted via ``?token=``."""
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path, api_token="main-secret")
    for path in (
        f"/v1/runs/{run.id}/events",
        "/v1/errors/stream",
        f"/v1/audit/links-external/{run.id}/stream",
        f"/v1/export/notion/{run.id}/events",
    ):
        resp = client.get(path, query_params={"token": "main-secret"})
        assert resp.status_code == 401, (path, resp.text)


def test_garbage_token_rejected_everywhere(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    for path in (
        f"/v1/runs/{run.id}/events",
        "/v1/errors/stream",
        f"/v1/audit/links-external/{run.id}/stream",
        f"/v1/export/notion/{run.id}/events",
    ):
        resp = client.get(path, query_params={"token": "st_garbage"})
        assert resp.status_code == 401, (path, resp.text)


def test_non_st_prefix_rejected_everywhere(tmp_path: Path) -> None:
    run = _seed_run(tmp_path / "data" / "docscraper.sqlite")
    client = _client(tmp_path)
    for path in (
        f"/v1/runs/{run.id}/events",
        "/v1/errors/stream",
        f"/v1/audit/links-external/{run.id}/stream",
        f"/v1/export/notion/{run.id}/events",
    ):
        resp = client.get(path, query_params={"token": "xx_something"})
        assert resp.status_code == 401, (path, resp.text)


# Smoke: the prefix constant matches the in-use one (defends against
# future refactors that rename the prefix).
def test_st_prefix_constant() -> None:
    assert STREAM_TOKEN_PREFIX == "st_"
