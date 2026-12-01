"""Tests for the CORS layer (Phase 38 — Bloque K).

Two layers of tests:

* **Pure helpers** (``normalize_origin``, ``is_origin_allowed``,
  ``build_cors_headers``, ``build_preflight_response``,
  ``build_cors_response.headers``) — no Robyn, no I/O.
* **End-to-end** through Robyn's in-process ``TestClient`` to
  confirm the middleware short-circuit works for preflight and the
  response headers are added on normal requests.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.api.cors import (
    ACCESS_CONTROL_ALLOW_HEADERS,
    ACCESS_CONTROL_ALLOW_METHODS,
    ACCESS_CONTROL_ALLOW_ORIGIN,
    ACCESS_CONTROL_EXPOSE_HEADERS,
    ACCESS_CONTROL_MAX_AGE,
    VARY,
    build_cors_headers,
    build_preflight_response,
    is_origin_allowed,
    problem_response,
)
from docscraper.core.config import Settings
from docscraper.core.cors import normalize_origin
from docscraper.core.errors import ConfigError

# ---------------------------------------------------------------------------
# normalize_origin
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("http://localhost:3000", "http://localhost:3000"),
        ("http://localhost:3000/", "http://localhost:3000"),
        ("HTTP://Localhost:3000", "http://localhost:3000"),
        ("https://api.example.com", "https://api.example.com"),
        ("https://api.example.com/", "https://api.example.com"),
        ("http://localhost", "http://localhost"),
        ("https://api.example.com:443", "https://api.example.com"),
        ("http://api.example.com:80", "http://api.example.com"),
        ("https://api.example.com:8443", "https://api.example.com:8443"),
        ("http://[::1]:8080", "http://[::1]:8080"),
    ],
)
def test_normalize_origin_canonical(raw: str, expected: str) -> None:
    assert normalize_origin(raw) == expected


@pytest.mark.parametrize(
    "raw",
    [
        None,
        "",
        "   ",
        "not-a-url",
        "/relative",
        "javascript:alert(1)",
        "http://",
        "://localhost",
    ],
)
def test_normalize_origin_invalid_returns_none(raw: object) -> None:
    assert normalize_origin(raw) is None  # type: ignore[arg-type]


# ---------------------------------------------------------------------------
# is_origin_allowed
# ---------------------------------------------------------------------------


def test_is_origin_allowed_exact_match() -> None:
    assert is_origin_allowed("http://localhost:3000", ["http://localhost:3000"]) is True


def test_is_origin_allowed_trailing_slash_matches() -> None:
    # The wire form never has a trailing slash, but the config might.
    assert is_origin_allowed("http://localhost:3000", ["http://localhost:3000/"]) is True


def test_is_origin_allowed_case_insensitive() -> None:
    assert is_origin_allowed("HTTP://LOCALHOST:3000", ["http://localhost:3000"]) is True


def test_is_origin_allowed_wildcard() -> None:
    assert is_origin_allowed("http://anything.example", ["*", "http://a"]) is True


def test_is_origin_allowed_rejects_non_member() -> None:
    assert is_origin_allowed("http://evil.com", ["http://localhost:3000"]) is False


def test_is_origin_allowed_rejects_empty_or_none() -> None:
    assert is_origin_allowed(None, ["*"]) is False
    assert is_origin_allowed("", ["*"]) is False


# ---------------------------------------------------------------------------
# build_cors_headers
# ---------------------------------------------------------------------------


def _settings(origins: list[str], **overrides: object) -> Settings:
    base = dict(
        data_dir=Path("/tmp"),
        db_path=Path("/tmp/x.sqlite"),
        output_dir=Path("/tmp"),
        cors_origins=origins,
    )
    base.update(overrides)
    return Settings(**base)  # type: ignore[arg-type]


def test_build_cors_headers_allowed_origin() -> None:
    s = _settings(["http://localhost:3000"])
    headers = build_cors_headers("http://localhost:3000", s)
    assert headers[ACCESS_CONTROL_ALLOW_ORIGIN] == "http://localhost:3000"
    assert headers.get(VARY) == "Origin"
    assert headers.get(ACCESS_CONTROL_EXPOSE_HEADERS) == "X-Request-ID, Retry-After"
    # Credentials off by default
    assert "Access-Control-Allow-Credentials" not in headers


def test_build_cors_headers_credentials_on() -> None:
    s = _settings(["http://localhost:3000"], cors_allow_credentials=True)
    headers = build_cors_headers("http://localhost:3000", s)
    assert headers["Access-Control-Allow-Credentials"] == "true"


def test_build_cors_headers_unknown_origin_empty() -> None:
    s = _settings(["http://localhost:3000"])
    assert build_cors_headers("http://evil.com", s) == {}


def test_build_cors_headers_no_origin_empty() -> None:
    s = _settings(["http://localhost:3000"])
    assert build_cors_headers(None, s) == {}


# ---------------------------------------------------------------------------
# build_preflight_response
# ---------------------------------------------------------------------------


def test_build_preflight_allowed_returns_204() -> None:
    s = _settings(
        ["http://localhost:3000"],
        cors_allow_methods=["GET", "POST", "OPTIONS"],
        cors_allow_headers=["Authorization", "Content-Type"],
        cors_max_age_seconds=120,
    )
    resp = build_preflight_response("http://localhost:3000", s)
    assert resp.status_code == 204
    assert resp.headers[ACCESS_CONTROL_ALLOW_ORIGIN] == "http://localhost:3000"
    assert "GET" in resp.headers[ACCESS_CONTROL_ALLOW_METHODS]
    assert "Authorization" in resp.headers[ACCESS_CONTROL_ALLOW_HEADERS]
    assert resp.headers[ACCESS_CONTROL_MAX_AGE] == "120"
    assert "Origin" in resp.headers[VARY]


def test_build_preflight_unknown_origin_403_no_cors_headers() -> None:
    s = _settings(["http://localhost:3000"])
    resp = build_preflight_response("http://evil.com", s)
    assert resp.status_code == 403
    # No CORS headers leaked on a refused preflight.
    assert ACCESS_CONTROL_ALLOW_ORIGIN not in resp.headers
    assert ACCESS_CONTROL_ALLOW_METHODS not in resp.headers


def test_build_preflight_no_origin_403() -> None:
    s = _settings(["http://localhost:3000"])
    resp = build_preflight_response(None, s)
    assert resp.status_code == 403


# ---------------------------------------------------------------------------
# Settings validator
# ---------------------------------------------------------------------------


def test_settings_rejects_wildcard_with_credentials() -> None:
    with pytest.raises(ConfigError):
        Settings(
            data_dir=Path("/tmp"),
            db_path=Path("/tmp/x.sqlite"),
            output_dir=Path("/tmp"),
            cors_origins=["*"],
            cors_allow_credentials=True,
        )


def test_settings_rejects_invalid_origin() -> None:
    with pytest.raises(ConfigError):
        Settings(
            data_dir=Path("/tmp"),
            db_path=Path("/tmp/x.sqlite"),
            output_dir=Path("/tmp"),
            cors_origins=["not-a-url"],
        )


def test_settings_normalises_origins() -> None:
    s = Settings(
        data_dir=Path("/tmp"),
        db_path=Path("/tmp/x.sqlite"),
        output_dir=Path("/tmp"),
        cors_origins=["HTTP://Localhost:3000/", "http://127.0.0.1:3000"],
    )
    assert s.cors_origins == ["http://localhost:3000", "http://127.0.0.1:3000"]


def test_settings_dedupes_origins() -> None:
    s = Settings(
        data_dir=Path("/tmp"),
        db_path=Path("/tmp/x.sqlite"),
        output_dir=Path("/tmp"),
        cors_origins=["http://localhost:3000", "http://localhost:3000/"],
    )
    assert s.cors_origins == ["http://localhost:3000"]


# ---------------------------------------------------------------------------
# problem_response helper
# ---------------------------------------------------------------------------


def test_problem_response_shape() -> None:
    resp = problem_response(403, "forbidden", "go away")
    assert resp.status_code == 403
    assert resp.headers["content-type"] == "application/problem+json"
    import json

    body = json.loads(bytes(resp.description).decode("utf-8"))
    assert body["title"] == "forbidden"
    assert body["status"] == 403
    assert body["detail"] == "go away"


# ---------------------------------------------------------------------------
# End-to-end via TestClient
# ---------------------------------------------------------------------------


def _client_with_cors(
    tmp_path: Path,
    origins: list[str],
    *,
    api_token: str | None = "test-secret",
    **overrides: object,
) -> TestClient:
    cfg = dict(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        config_dir=tmp_path / "configs" / "sites",
        error_samples_dir=tmp_path / "errors",
        api_token=api_token,
        cors_origins=origins,
    )
    cfg.update(overrides)
    s = Settings(**cfg)  # type: ignore[arg-type]
    (s.config_dir).mkdir(parents=True, exist_ok=True)
    (s.config_dir / "actix.yaml").write_text(
        "tech: actix\nname: Actix\nbase_url: https://actix.rs/\n",
        encoding="utf-8",
    )
    return TestClient(create_app(s))


def test_preflight_allowed_origin(tmp_path: Path) -> None:
    client = _client_with_cors(tmp_path, ["http://localhost:3000"])
    resp = client.options(
        "/v1/runs",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "Authorization,Content-Type",
        },
    )
    assert resp.status_code == 204
    h = {k.lower(): v for k, v in resp.headers.items()}
    assert h["access-control-allow-origin"] == "http://localhost:3000"
    assert "POST" in h["access-control-allow-methods"]
    assert "Authorization" in h["access-control-allow-headers"]
    assert h["access-control-max-age"] == "600"
    assert "x-request-id" in h


def test_preflight_unknown_origin_403(tmp_path: Path) -> None:
    client = _client_with_cors(tmp_path, ["http://localhost:3000"])
    resp = client.options(
        "/v1/runs",
        headers={
            "Origin": "http://evil.com",
            "Access-Control-Request-Method": "POST",
        },
    )
    assert resp.status_code == 403
    h = {k.lower(): v for k, v in resp.headers.items()}
    assert "access-control-allow-origin" not in h


def test_normal_request_adds_cors_headers_for_allowed_origin(
    tmp_path: Path,
) -> None:
    client = _client_with_cors(tmp_path, ["http://localhost:3000"])
    resp = client.get(
        "/v1/runs",
        headers={"Origin": "http://localhost:3000", "Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 200
    h = {k.lower(): v for k, v in resp.headers.items()}
    assert h.get("access-control-allow-origin") == "http://localhost:3000"
    assert h.get("access-control-expose-headers") == "X-Request-ID, Retry-After"
    assert h.get("vary") == "Origin"


def test_normal_request_no_cors_headers_for_disallowed_origin(
    tmp_path: Path,
) -> None:
    client = _client_with_cors(tmp_path, ["http://localhost:3000"])
    resp = client.get(
        "/v1/runs",
        headers={"Origin": "http://evil.com", "Authorization": "Bearer test-secret"},
    )
    assert resp.status_code == 200
    h = {k.lower(): v for k, v in resp.headers.items()}
    assert "access-control-allow-origin" not in h


def test_normal_request_no_cors_headers_when_no_origin(tmp_path: Path) -> None:
    client = _client_with_cors(tmp_path, ["http://localhost:3000"])
    resp = client.get("/v1/runs", headers={"Authorization": "Bearer test-secret"})
    assert resp.status_code == 200
    h = {k.lower(): v for k, v in resp.headers.items()}
    assert "access-control-allow-origin" not in h


def test_preflight_bypasses_auth(tmp_path: Path) -> None:
    """A CORS preflight must not require the api_token (browsers
    never send ``Authorization`` on a preflight)."""
    client = _client_with_cors(tmp_path, ["http://localhost:3000"], api_token="secret")
    # No ``Authorization`` header → would normally 401. Preflight
    # short-circuits the chain, so the response is 204.
    resp = client.options(
        "/v1/runs",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "POST",
        },
    )
    assert resp.status_code == 204
    h = {k.lower(): v for k, v in resp.headers.items()}
    assert h["access-control-allow-origin"] == "http://localhost:3000"


def test_wildcard_origin_emits_wildcard_header(tmp_path: Path) -> None:
    client = _client_with_cors(tmp_path, ["*"], api_token="x")
    resp = client.get(
        "/v1/runs",
        headers={"Origin": "http://random.example", "Authorization": "Bearer x"},
    )
    h = {k.lower(): v for k, v in resp.headers.items()}
    # Wildcard is reflected as ``*`` so caches don't key on origin.
    assert h.get("access-control-allow-origin") == "*"
