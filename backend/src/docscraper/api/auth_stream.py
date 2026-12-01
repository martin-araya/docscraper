"""Ephemeral stream tokens for SSE (Phase 38, generalised in Fase 48).

The browser's ``EventSource`` constructor cannot send custom
headers, so a frontend that uses the standard SSE API cannot
authenticate with ``Authorization: Bearer <api_token>``. Two
workarounds coexist:

1. Use ``fetch`` with ``ReadableStream`` instead of ``EventSource``
   and pass the token as a header (the modern path, used by the
   docscraper frontend in Fase 45+).
2. Mint a short-lived **stream token** that the frontend can pass
   via the ``?token=`` query parameter to the SSE endpoint.

This module implements the signer for path 2. The token format is::

    st_<payload>.<signature>

where ``payload = base64url(scope || "." || exp)`` and the
signature is ``HMAC-SHA256(secret, payload)`` truncated to 16 bytes
and base64url-encoded. The ``st_`` prefix lets the events handler
distinguish a stream token from the main API token (and reject
attempts to pass the main API token via the query string).

Fase 48 — scope-based tokens
----------------------------
The signed payload now carries a **scope** (``run:<id>``,
``export:<id>``, ``audit:<id>``, or ``errors``) instead of a bare
``run_id``. Each SSE endpoint accepts only the scope it is bound
to; a token issued for ``run:abc`` is rejected by
``/v1/errors/stream`` and vice-versa. The list of valid scopes is
exposed as :data:`STREAM_SCOPES`; the format of each scope is
validated by :func:`parse_scope`.

A scope whose kind references a run (``run``, ``export``, ``audit``)
must also include a non-empty ``resource_id``. The kind ``errors``
has no resource.

Shared-nothing caveat
---------------------
When ``Settings.stream_token_secret`` and ``Settings.api_token`` are
both unset, the signer falls back to a per-process random 32-byte
secret. Tokens issued in process A are therefore **not** valid in
process B. In a multi-process deployment this manifests as
intermittent 401s on SSE reconnections across processes. The CLI
refuses to start in that configuration (see
:mod:`docscraper.api.security`); the per-process random mode is
only allowed when ``api_processes == 1`` and emits a WARNING at
startup.
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import secrets
import time
from dataclasses import dataclass
from functools import lru_cache
from typing import Final

from docscraper.core.config import Settings

STREAM_TOKEN_PREFIX: Final[str] = "st_"
# HMAC tag size — 16 bytes is plenty for a 60-second-TTL token and
# keeps the URL short enough to live in a query string.
_TAG_BYTES: Final[int] = 16

#: Scope kinds that reference a run; the resource part is the run id.
_RUN_BOUND_SCOPES: Final[frozenset[str]] = frozenset({"run", "export", "audit"})
#: Scope kinds that do not reference a resource.
_RESOURCE_FREE_SCOPES: Final[frozenset[str]] = frozenset({"errors"})
#: All recognised scope kinds.
STREAM_SCOPES: Final[frozenset[str]] = _RUN_BOUND_SCOPES | _RESOURCE_FREE_SCOPES


@dataclass(frozen=True)
class StreamTokenClaims:
    """The decoded payload of a verified stream token (Fase 48).

    Attributes
    ----------
    scope:
        The full scope string (``"run:abc"``, ``"errors"``, ...). The
        kind is the part before the colon (or the whole string for
        resource-free scopes).
    resource_id:
        The part after the colon for run-bound scopes; ``None`` for
        resource-free scopes.
    expires_at:
        Epoch seconds (UTC) at which the token becomes invalid.
    """

    scope: str
    resource_id: str | None
    expires_at: int

    @property
    def run_id(self) -> str | None:
        """Return ``resource_id`` for ``run:<id>`` scopes; ``None`` otherwise.

        Kept as a backwards-compatible property so the runs events
        handler can read ``claims.run_id`` without parsing the scope
        itself.
        """
        if self.scope.startswith("run:"):
            return self.resource_id
        return None


def _b64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64url_decode(data: str) -> bytes:
    padding = "=" * (-len(data) % 4)
    return base64.urlsafe_b64decode(data + padding)


def _b64url_decode_str(data: str) -> str:
    return _b64url_decode(data).decode("utf-8")


def parse_scope(scope: str) -> tuple[str, str | None]:
    """Split ``scope`` into ``(kind, resource_id)``.

    Raises ``ValueError`` when the scope is malformed. The format
    is::

        <kind>:<resource_id>

    for run-bound scopes (where ``kind`` ∈ ``{run, export, audit}``)
    or just ``<kind>`` (where ``kind`` ∈ ``{errors}``).
    """
    if not scope:
        raise ValueError("scope must be a non-empty string")
    if ":" in scope:
        kind, resource = scope.split(":", 1)
        if kind not in _RUN_BOUND_SCOPES:
            raise ValueError(
                f"unknown run-bound scope kind {kind!r}; expected one of {sorted(_RUN_BOUND_SCOPES)}"
            )
        if not resource:
            raise ValueError(f"scope {scope!r} has an empty resource id")
        return kind, resource
    if scope not in _RESOURCE_FREE_SCOPES:
        raise ValueError(f"unknown scope {scope!r}; expected one of {sorted(STREAM_SCOPES)}")
    return scope, None


class StreamTokenSigner:
    """Issue and verify short-lived stream tokens.

    The signer is process-local: each Robyn process holds its own
    secret (either derived from ``Settings.api_token`` /
    ``Settings.stream_token_secret`` or generated lazily). The
    module docstring explains the per-process fallback (dev mode
    only); :mod:`docscraper.api.security` enforces that a stable
    key is configured in multi-process deployments.
    """

    def __init__(self, secret: bytes) -> None:
        if not secret:
            raise ValueError("StreamTokenSigner requires a non-empty secret")
        self._secret = secret

    @property
    def secret(self) -> bytes:
        return self._secret

    def issue_scope(self, scope: str, *, ttl_seconds: int) -> tuple[str, int]:
        """Return ``(token, expires_at)`` for ``scope`` valid for ``ttl_seconds``.

        ``scope`` must be a valid scope string (see :func:`parse_scope`).
        ``ttl_seconds`` must be a positive integer.
        """
        if ttl_seconds <= 0:
            raise ValueError("ttl_seconds must be positive")
        # ``parse_scope`` validates the format; we only need the
        # round-trip result for that check.
        parse_scope(scope)
        expires_at = int(time.time()) + int(ttl_seconds)
        payload = f"{scope}.{expires_at}".encode()
        payload_b64 = _b64url_encode(payload)
        sig = hmac.new(self._secret, payload_b64.encode("ascii"), hashlib.sha256).digest()
        token = f"{STREAM_TOKEN_PREFIX}{payload_b64}.{_b64url_encode(sig[:_TAG_BYTES])}"
        return token, expires_at

    def issue(self, run_id: str, ttl_seconds: int) -> tuple[str, int]:
        """Backward-compatible shortcut for ``issue_scope("run:<id>", ...)``.

        Kept to avoid breaking clients that minted ``run:<id>`` tokens
        via the old API. New code should call :meth:`issue_scope`
        directly so the scope is explicit.
        """
        return self.issue_scope(f"run:{run_id}", ttl_seconds=ttl_seconds)

    def verify(self, token: str) -> StreamTokenClaims | None:
        """Return the claims for ``token`` or ``None`` if invalid / expired."""
        if not isinstance(token, str):
            return None
        if not token.startswith(STREAM_TOKEN_PREFIX):
            return None
        body = token[len(STREAM_TOKEN_PREFIX) :]
        if "." not in body:
            return None
        payload_b64, sig_b64 = body.rsplit(".", 1)
        try:
            expected_sig = hmac.new(
                self._secret, payload_b64.encode("ascii"), hashlib.sha256
            ).digest()[:_TAG_BYTES]
            actual_sig = _b64url_decode(sig_b64)
        except (ValueError, TypeError):
            return None
        if not hmac.compare_digest(expected_sig, actual_sig):
            return None
        try:
            payload = _b64url_decode_str(payload_b64)
        except (ValueError, UnicodeDecodeError):
            return None
        if "." not in payload:
            return None
        scope, exp_str = payload.rsplit(".", 1)
        try:
            expires_at = int(exp_str)
        except ValueError:
            return None
        if expires_at <= int(time.time()):
            return None
        try:
            _, resource_id = parse_scope(scope)
        except ValueError:
            return None
        return StreamTokenClaims(scope=scope, resource_id=resource_id, expires_at=expires_at)


@lru_cache(maxsize=8)
def _get_stream_signer(secret: bytes) -> StreamTokenSigner:
    return StreamTokenSigner(secret)


def reset_stream_signer_cache() -> None:
    """Clear the cached signer instances (test helper)."""
    _get_stream_signer.cache_clear()


def get_stream_signer(settings: Settings) -> StreamTokenSigner:
    """Return the process-local :class:`StreamTokenSigner` for ``settings``.

    Resolution order:

    1. ``settings.stream_token_secret`` if set (explicit, shared
       across processes).
    2. ``settings.api_token`` if set (also shared across processes
       when the deployment is consistent).
    3. A per-process random 32-byte secret (development only; tokens
       won't survive a restart and won't validate in sibling
       processes). The CLI aborts the boot when
       ``api_processes > 1`` in this mode — see
       :mod:`docscraper.api.security`.
    """
    if settings.stream_token_secret:
        secret = settings.stream_token_secret.encode("utf-8")
    elif settings.api_token:
        # Derive a stable key from the api_token so the same input
        # always produces the same key. SHA-256 is fine here — this
        # is not a KDF, the input is already high-entropy.
        secret = hashlib.sha256(settings.api_token.encode("utf-8")).digest()
    else:
        secret = secrets.token_bytes(32)
    return _get_stream_signer(secret)


__all__ = [
    "STREAM_TOKEN_PREFIX",
    "STREAM_SCOPES",
    "StreamTokenClaims",
    "StreamTokenSigner",
    "get_stream_signer",
    "parse_scope",
    "reset_stream_signer_cache",
]
