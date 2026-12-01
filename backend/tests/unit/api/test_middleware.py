"""Tests for the API middleware (Phase 20-22).

Robyn 0.88's ``TestClient`` skips ``after_request`` middleware for
handlers that return ``dict`` (the dict-to-``Response`` conversion
short-circuits the middleware pipeline). The middleware is still
installed and runs in production; these unit tests focus on the
helper functions and the parts that the TestClient does exercise.
"""

from __future__ import annotations

import pytest
from robyn import Robyn
from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.api.middleware import (
    PUBLIC_PATHS,
    _render_exception,
)
from docscraper.core.config import Settings
from docscraper.core.errors import ConfigError, DocscraperError

# ---------------------------------------------------------------------------
# request-id helper
# ---------------------------------------------------------------------------


def test_public_paths_constant_includes_health_and_ready() -> None:
    assert "/health" in PUBLIC_PATHS
    assert "/ready" in PUBLIC_PATHS
    assert "/docs" in PUBLIC_PATHS
    assert "/openapi.json" in PUBLIC_PATHS


# ---------------------------------------------------------------------------
# auth (the TestClient DOES run before_request middleware)
# ---------------------------------------------------------------------------


def test_no_token_means_no_auth_required(client: TestClient) -> None:
    # The shared ``client`` fixture sets ``api_token="test-secret"``;
    # unauthenticated requests to /v1/runs should 401.
    resp = client.get("/v1/runs")
    assert resp.status_code == 401
    assert "unauthorized" in resp.json()["type"]


def test_wrong_token_is_401(client: TestClient) -> None:
    resp = client.get("/v1/runs", headers={"Authorization": "Bearer wrong"})
    assert resp.status_code == 401


def test_correct_token_is_accepted(client: TestClient) -> None:
    resp = client.get("/v1/runs", headers={"Authorization": "Bearer test-secret"})
    assert resp.status_code == 200


def test_health_and_ready_are_public(client: TestClient) -> None:
    # The shared fixture sets api_token. /health and /ready must
    # still respond 200 (or 503 if the DB is missing — never 401).
    for path in ("/health", "/ready"):
        resp = client.get(path)
        assert resp.status_code != 401, f"{path} should be public"


def test_no_api_token_disables_auth(tmp_path) -> None:
    from docscraper.core.config import Settings

    cfg = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        api_token=None,
    )
    app = create_app(cfg)
    client = TestClient(app)
    # Without a token configured, any request reaches the handler
    # (the public exemption still works).
    resp = client.get("/v1/runs")
    assert resp.status_code != 401


# ---------------------------------------------------------------------------
# exception handler (unit tests of the helper)
# ---------------------------------------------------------------------------


def _debug_settings(debug: bool = False) -> Settings:
    from pathlib import Path

    from docscraper.core.config import Settings

    return Settings(
        data_dir=Path("/tmp"),
        db_path=Path("/tmp/x.sqlite"),
        output_dir=Path("/tmp"),
        debug=debug,
    )


def test_render_exception_config_error_maps_to_422() -> None:
    status, body = _render_exception(ConfigError("bad config"), _debug_settings())
    assert status == 422
    assert body["title"] == "config_error"
    assert body["detail"] == "bad config"


def test_render_exception_domain_error_maps_to_422_by_default() -> None:
    status, _ = _render_exception(DocscraperError("oops"), _debug_settings())
    assert status == 422


def test_render_exception_generic_maps_to_500() -> None:
    status, body = _render_exception(ValueError("oops"), _debug_settings())
    assert status == 500
    assert body["title"] == "internal_error"


def test_render_exception_does_not_leak_stacktrace() -> None:
    _status, body = _render_exception(RuntimeError("boom"), _debug_settings(debug=False))
    body_text = str(body)
    assert "Traceback" not in body_text
    assert ".py" not in body_text


def test_debug_mode_does_not_expose_traceback_in_body_either() -> None:
    _status, body = _render_exception(RuntimeError("boom"), _debug_settings(debug=True))
    body_text = str(body)
    assert "Traceback" not in body_text


# ---------------------------------------------------------------------------
# body size limit (Phase 25)
# ---------------------------------------------------------------------------


def test_body_limit_returns_413_when_content_length_exceeds(tmp_path) -> None:
    from docscraper.core.config import Settings

    cfg = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        api_token="x",
        api_max_body_bytes=10,
    )
    app = create_app(cfg)
    client = TestClient(app)
    big = b"x" * 100
    resp = client.post(
        "/v1/runs",
        body=big,
        headers={
            "Authorization": "Bearer x",
            "Content-Type": "application/json",
        },
    )
    assert resp.status_code == 413
    assert "payload_too_large" in resp.json()["type"]


def test_body_limit_allows_within_limit(client: TestClient) -> None:
    """Small body passes the size check (reaches Pydantic which may
    still 422, but never 413)."""
    small = b'{"tech": "actix", "version": "1.0"}'
    resp = client.post(
        "/v1/runs",
        body=small,
        headers={
            "Authorization": "Bearer test-secret",
            "Content-Type": "application/json",
        },
    )
    # 202 = success; anything other than 413 is fine here.
    assert resp.status_code != 413


# ---------------------------------------------------------------------------
# rate limit (Phase 25)
# ---------------------------------------------------------------------------


def _client_with_rate_limit(tmp_path, per_minute: int) -> TestClient:
    from docscraper.api.middleware import reset_rate_limiters
    from docscraper.core.config import Settings

    reset_rate_limiters()
    cfg = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        config_dir=tmp_path / "configs" / "sites",
        error_samples_dir=tmp_path / "errors",
        api_token="x",
        api_rate_limit_per_minute=per_minute,
    )
    (cfg.config_dir).mkdir(parents=True, exist_ok=True)
    (cfg.config_dir / "actix.yaml").write_text(
        "tech: actix\nname: Actix\nbase_url: https://actix.rs/\n",
        encoding="utf-8",
    )
    return TestClient(create_app(cfg))


def test_rate_limit_returns_429_after_threshold(tmp_path) -> None:
    client = _client_with_rate_limit(tmp_path, per_minute=3)
    # 3 requests allowed; 4th is 429.
    for _ in range(3):
        resp = client.get("/v1/sites", headers={"Authorization": "Bearer x"})
        assert resp.status_code != 429
    resp = client.get("/v1/sites", headers={"Authorization": "Bearer x"})
    assert resp.status_code == 429
    assert "rate_limited" in resp.json()["type"]
    # Retry-After is present in headers.
    assert "retry-after" in {k.lower() for k in resp.headers.keys()}


def test_rate_limit_exempts_public_paths(tmp_path) -> None:
    client = _client_with_rate_limit(tmp_path, per_minute=1)
    # 10 calls to /health — none should be rate limited.
    for _ in range(10):
        resp = client.get("/health")
        assert resp.status_code != 429


def test_rate_limit_zero_disables(tmp_path) -> None:
    client = _client_with_rate_limit(tmp_path, per_minute=0)
    # 10 calls to a protected path — none should be 429.
    for _ in range(10):
        resp = client.get("/v1/sites", headers={"Authorization": "Bearer x"})
        assert resp.status_code != 429


def test_rate_limit_key_separates_by_token(tmp_path) -> None:
    """Two different tokens have independent buckets.

    The shared api_token is ``x`` (the only valid one). The rate
    limiter keys on the *presented* token, not the configured one —
    so two calls with ``Bearer x`` and ``Bearer y`` (the second is
    rejected by auth, but that's fine: the rate limit check runs
    *after* auth, so it never increments the bucket for ``y``). To
    exercise the key separation, we directly call the rate
    limiter's ``check`` method.
    """
    from docscraper.api.middleware import RateLimiter, reset_rate_limiters

    reset_rate_limiters()
    limiter = RateLimiter(per_minute=1)
    assert limiter.check("t:token-a")[0] is True
    assert limiter.check("t:token-a")[0] is False
    # A different token still has its own bucket.
    assert limiter.check("t:token-b")[0] is True


# ---------------------------------------------------------------------------
# RateLimiter unit tests (Phase 25)
# ---------------------------------------------------------------------------


def test_rate_limiter_allows_up_to_limit() -> None:
    from docscraper.api.middleware import RateLimiter

    limiter = RateLimiter(per_minute=3)
    for _ in range(3):
        allowed, _ = limiter.check("k")
        assert allowed is True
    allowed, retry = limiter.check("k")
    assert allowed is False
    assert retry >= 1


def test_rate_limiter_zero_means_disabled() -> None:
    from docscraper.api.middleware import RateLimiter

    limiter = RateLimiter(per_minute=0)
    for _ in range(50):
        allowed, _ = limiter.check("k")
        assert allowed is True


def test_rate_limiter_separate_keys() -> None:
    from docscraper.api.middleware import RateLimiter

    limiter = RateLimiter(per_minute=1)
    assert limiter.check("a")[0] is True
    assert limiter.check("a")[0] is False
    assert limiter.check("b")[0] is True
