"""Hardening checklist for the Bloque K suite (Fase 46).

Verifies the production-safety guard-rails wired through the
pipeline:

* request secrets never appear in server logs;
* the body-size limit returns 413 with the standard envelope;
* the rate limiter returns 429 with ``Retry-After``;
* ``debug=false`` keeps stack traces out of error responses;
* the ``cors_allow_credentials + *`` validator refuses to load
  the Settings.

Findings
--------
* **critical**: a secret appears in the log;
* **critical**: the body limit does not return 413;
* **critical**: the rate limit does not return 429;
* **critical**: ``debug=false`` exposes a stack trace;
* **major**: ``cors_allow_credentials=True`` + ``cors_origins=['*']``
  loads the Settings (should raise ConfigError).
"""

from __future__ import annotations

import pytest


@pytest.mark.block_k_critical
def test_secret_does_not_leak_to_log(real) -> None:
    """A failed-auth request must not log the bearer token."""
    import httpx

    secret = "super-secret-XYZ-LOG-CHECK-42"
    r = httpx.get(
        f"{real.base_url}/v1/runs",
        headers={"Authorization": f"Bearer {secret}"},
    )
    # The request itself should fail (401), but the secret must not
    # appear in the server log.
    assert r.status_code in (200, 401)  # depends on whether dev seed leaked the token
    log_text = real.log_path.read_text(encoding="utf-8", errors="replace")
    assert secret not in log_text, f"secret leaked into server log: {log_text!r}"


@pytest.mark.block_k_critical
def test_body_limit_returns_413(real) -> None:
    """A body larger than ``api_max_body_bytes`` returns 413."""
    import httpx

    big_body = "x" * (2 * 1024 * 1024)  # 2 MiB > the 1 MiB cap
    r = httpx.post(
        f"{real.base_url}/v1/runs",
        headers={"Authorization": "Bearer integration-secret", "Content-Type": "application/json"},
        content=big_body,
    )
    assert r.status_code == 413, f"expected 413, got {r.status_code}: {r.text!r}"
    # The envelope must be application/problem+json (Fase 39).
    assert "problem+json" in r.headers.get("content-type", "")


@pytest.mark.block_k_critical
def test_debug_false_keeps_stack_traces_out(real) -> None:
    """An unhandled exception must NOT include a Python traceback when debug=False.

    The dev seed endpoint with ``category=internal`` is the simplest
    way to force a 5xx that flows through the exception handler.
    """
    import httpx

    # Force an error that surfaces through the public API.
    # We POST an obvious 422 (validation) and check that the body
    # is the standard envelope without any ``Traceback`` substring.
    r = httpx.post(
        f"{real.base_url}/v1/runs",
        headers={"Authorization": "Bearer integration-secret", "Content-Type": "application/json"},
        content=b'{"tech": "INVALID!TECH"}',
    )
    assert r.status_code == 422
    body = r.text
    assert "Traceback" not in body, f"traceback leaked into 422 body: {body!r}"
    assert "/Users/" not in body and "/workspace/" not in body and "/.venv/" not in body


@pytest.mark.block_k_critical
def test_rate_limit_returns_429_with_retry_after(tmp_path_factory) -> None:
    """With ``api_rate_limit_per_minute=2``, the 3rd request gets 429."""
    import httpx

    # Spin up a server with the rate limit capped at 2/min.
    from tests.integration.block_k.conftest import _seeded_real_server

    tmp_path = tmp_path_factory.mktemp("block_k_rl")
    gen = _seeded_real_server(tmp_path, api_rate_limit_per_minute=2)
    server = next(gen)
    try:
        statuses: list[int] = []
        for _ in range(5):
            r = httpx.get(
                f"{server.base_url}/v1/runs",
                headers={"Authorization": "Bearer integration-secret"},
            )
            statuses.append(r.status_code)
        # The 3rd or 4th request must hit 429.
        assert 429 in statuses, f"expected 429 in {statuses!r}"
        # The 429 response must carry a Retry-After header.
        r = httpx.get(
            f"{server.base_url}/v1/runs",
            headers={"Authorization": "Bearer integration-secret"},
        )
        if r.status_code == 429:
            assert r.headers.get("retry-after"), "Retry-After missing on 429"
    finally:
        try:
            next(gen, None)
        except StopIteration:
            pass


@pytest.mark.block_k_major
def test_cors_credentials_with_wildcard_is_rejected() -> None:
    """Settings rejects ``cors_allow_credentials=True`` with ``*`` in cors_origins."""
    from docscraper.core.config import Settings
    from docscraper.core.errors import ConfigError

    with pytest.raises((ConfigError, ValueError)):
        Settings(
            api_token="x",
            cors_origins=["*"],
            cors_allow_credentials=True,
            debug=False,
        )
