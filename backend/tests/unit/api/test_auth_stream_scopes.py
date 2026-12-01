"""Unit tests for scope-based stream tokens (Fase 48).

Builds on :mod:`tests.unit.api.test_auth_stream` (Fase 38) which
covers the roundtrip, prefix, expiry, secret rotation, malformed
payloads and the legacy ``run_id`` shortcut. This file focuses
on the new ``scope`` field: every supported scope, parse error
cases, and the ``claims.run_id`` backwards-compat property.
"""

from __future__ import annotations

import time

import pytest

from docscraper.api.auth_stream import (
    STREAM_SCOPES,
    STREAM_TOKEN_PREFIX,
    StreamTokenClaims,
    StreamTokenSigner,
    parse_scope,
)


def test_parse_scope_run_bound() -> None:
    assert parse_scope("run:abc") == ("run", "abc")
    assert parse_scope("export:xyz") == ("export", "xyz")
    assert parse_scope("audit:q-1") == ("audit", "q-1")


def test_parse_scope_resource_free() -> None:
    assert parse_scope("errors") == ("errors", None)


def test_parse_scope_rejects_empty() -> None:
    with pytest.raises(ValueError):
        parse_scope("")


def test_parse_scope_rejects_empty_resource() -> None:
    with pytest.raises(ValueError):
        parse_scope("run:")


def test_parse_scope_rejects_unknown_kind() -> None:
    with pytest.raises(ValueError):
        parse_scope("nope:abc")
    with pytest.raises(ValueError):
        parse_scope("nope")


def test_parse_scope_rejects_run_bound_without_colon() -> None:
    """A bare ``run`` is not a valid scope — only ``errors`` may omit the id."""
    with pytest.raises(ValueError):
        parse_scope("run")


def test_stream_scopes_constant() -> None:
    assert STREAM_SCOPES == frozenset({"run", "export", "audit", "errors"})


# ---------------------------------------------------------------------------
# issue_scope / verify roundtrip
# ---------------------------------------------------------------------------


def test_issue_scope_run_roundtrip() -> None:
    signer = StreamTokenSigner(b"unit-test-secret")
    token, exp = signer.issue_scope("run:abc", ttl_seconds=60)
    assert token.startswith(STREAM_TOKEN_PREFIX)
    assert exp > int(time.time())
    claims = signer.verify(token)
    assert claims is not None
    assert claims.scope == "run:abc"
    assert claims.resource_id == "abc"
    assert claims.expires_at == exp


def test_issue_scope_export_roundtrip() -> None:
    signer = StreamTokenSigner(b"unit-test-secret")
    token, _ = signer.issue_scope("export:xyz", ttl_seconds=60)
    claims = signer.verify(token)
    assert claims is not None
    assert claims.scope == "export:xyz"
    assert claims.resource_id == "xyz"


def test_issue_scope_audit_roundtrip() -> None:
    signer = StreamTokenSigner(b"unit-test-secret")
    token, _ = signer.issue_scope("audit:q-1", ttl_seconds=60)
    claims = signer.verify(token)
    assert claims is not None
    assert claims.scope == "audit:q-1"
    assert claims.resource_id == "q-1"


def test_issue_scope_errors_roundtrip() -> None:
    signer = StreamTokenSigner(b"unit-test-secret")
    token, _ = signer.issue_scope("errors", ttl_seconds=60)
    claims = signer.verify(token)
    assert claims is not None
    assert claims.scope == "errors"
    assert claims.resource_id is None


def test_issue_scope_rejects_bad_format() -> None:
    signer = StreamTokenSigner(b"x")
    for bad in ("", "garbage", "run", "run:", "nope:abc", ":abc"):
        with pytest.raises(ValueError):
            signer.issue_scope(bad, ttl_seconds=60)


def test_issue_scope_rejects_zero_ttl() -> None:
    signer = StreamTokenSigner(b"x")
    with pytest.raises(ValueError):
        signer.issue_scope("run:r", ttl_seconds=0)
    with pytest.raises(ValueError):
        signer.issue_scope("run:r", ttl_seconds=-5)


# ---------------------------------------------------------------------------
# Backwards-compat: legacy issue(run_id, ttl) still works
# ---------------------------------------------------------------------------


def test_legacy_issue_delegates_to_scope() -> None:
    """The old ``signer.issue("r1", 60)`` shortcut now produces a
    ``run:r1`` scope. Existing callers keep working without any
    code change; the new behaviour is just that the payload
    carries the scope explicitly.
    """
    signer = StreamTokenSigner(b"unit-test-secret")
    token, _ = signer.issue("r1", 60)
    claims = signer.verify(token)
    assert claims is not None
    assert claims.scope == "run:r1"
    assert claims.resource_id == "r1"
    assert claims.run_id == "r1"  # legacy property


# ---------------------------------------------------------------------------
# claims.run_id property
# ---------------------------------------------------------------------------


def test_claims_run_id_only_for_run_scope() -> None:
    c = StreamTokenClaims(scope="run:abc", resource_id="abc", expires_at=1)
    assert c.run_id == "abc"
    c = StreamTokenClaims(scope="export:abc", resource_id="abc", expires_at=1)
    assert c.run_id is None
    c = StreamTokenClaims(scope="audit:abc", resource_id="abc", expires_at=1)
    assert c.run_id is None
    c = StreamTokenClaims(scope="errors", resource_id=None, expires_at=1)
    assert c.run_id is None


# ---------------------------------------------------------------------------
# Cross-scope rejection (the matrix tested in detail at the route
# level, but we pin the signer guarantee here too).
# ---------------------------------------------------------------------------


def test_tokens_are_scope_bound_in_payload() -> None:
    """The same secret + the same resource id under a different
    scope kind produce different tokens; the verifier correctly
    reports the original scope.
    """
    signer = StreamTokenSigner(b"unit-test-secret")
    t_run, _ = signer.issue_scope("run:abc", ttl_seconds=60)
    t_export, _ = signer.issue_scope("export:abc", ttl_seconds=60)
    t_audit, _ = signer.issue_scope("audit:abc", ttl_seconds=60)
    assert t_run != t_export
    assert t_run != t_audit
    assert t_export != t_audit
    c_run = signer.verify(t_run)
    c_export = signer.verify(t_export)
    c_audit = signer.verify(t_audit)
    assert c_run is not None and c_run.scope == "run:abc"
    assert c_export is not None and c_export.scope == "export:abc"
    assert c_audit is not None and c_audit.scope == "audit:abc"
