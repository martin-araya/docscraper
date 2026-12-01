"""CORS helpers for the docscraper API (Phase 38 — Bloque K).

The Robyn 0.88 ``ALLOW_CORS`` helper only configures the
``Access-Control-Allow-Origin`` header from a list of allowed
origins. Phase 38 needs more: preflight (``OPTIONS``), allowed
methods, allowed headers, exposed headers (``X-Request-ID``,
``Retry-After``), credentials, and ``Max-Age``. We therefore handle
CORS in our own middleware and ship a small pure-Python helper
module so the rules can be unit-tested without Robyn.

Conventions:

* ``cors_origins`` is stored **without** a trailing slash and with a
  lowercased scheme + host. The header sent by browsers does not
  contain a trailing slash, so normalising on ingress avoids subtle
  configuration mismatches (the Robyn docs show origins with a
  trailing slash).
* ``*`` is a valid wildcard only when credentials are **off**. The
  combination is rejected by the ``Settings`` validator so a
  deployment cannot accidentally land in an unsafe state.
"""

from __future__ import annotations

import json
from typing import Any

from robyn import Response

from docscraper.core.config import Settings
from docscraper.core.cors import normalize_origin

# Header names — defined once so tests and middleware agree.
ACCESS_CONTROL_ALLOW_ORIGIN = "Access-Control-Allow-Origin"
ACCESS_CONTROL_ALLOW_METHODS = "Access-Control-Allow-Methods"
ACCESS_CONTROL_ALLOW_HEADERS = "Access-Control-Allow-Headers"
ACCESS_CONTROL_EXPOSE_HEADERS = "Access-Control-Expose-Headers"
ACCESS_CONTROL_ALLOW_CREDENTIALS = "Access-Control-Allow-Credentials"
ACCESS_CONTROL_MAX_AGE = "Access-Control-Max-Age"
VARY = "Vary"


def is_origin_allowed(origin: str | None, allowed: list[str]) -> bool:
    """Return ``True`` if ``origin`` is in ``allowed`` (after normalization).

    ``"*"`` in ``allowed`` matches any non-empty origin (when
    credentials are off — the ``Settings`` validator enforces the
    combination). ``None`` or empty origins never match.
    """
    if not origin:
        return False
    norm = normalize_origin(origin)
    if norm is None:
        return False
    if "*" in allowed:
        return True
    return any(normalize_origin(candidate) == norm for candidate in allowed)


def _joined(values: list[str]) -> str:
    return ", ".join(values)


def build_cors_headers(origin: str | None, settings: Settings) -> dict[str, str]:
    """Return the CORS headers to add to a normal response.

    Returns an empty dict when ``origin`` is missing or not allowed
    (so the caller can no-op). The returned dict always uses the
    canonical header names (mixed case as the spec recommends).

    When ``"*"`` is in ``settings.cors_origins`` (and credentials
    are off — enforced by the ``Settings`` validator), the
    ``Access-Control-Allow-Origin`` value is ``"*"`` rather than
    the request's origin, so caches don't key per-origin.
    """
    headers: dict[str, str] = {}
    if not origin:
        return headers
    if not is_origin_allowed(origin, settings.cors_origins):
        return headers
    if "*" in settings.cors_origins:
        headers[ACCESS_CONTROL_ALLOW_ORIGIN] = "*"
    else:
        headers[ACCESS_CONTROL_ALLOW_ORIGIN] = normalize_origin(origin) or origin
    # ``Vary: Origin`` is required by the spec whenever the response
    # depends on the Origin header (i.e. always for dynamic CORS).
    headers[VARY] = "Origin"
    if settings.cors_allow_credentials:
        headers[ACCESS_CONTROL_ALLOW_CREDENTIALS] = "true"
    if settings.cors_expose_headers:
        headers[ACCESS_CONTROL_EXPOSE_HEADERS] = _joined(settings.cors_expose_headers)
    return headers


def build_preflight_response(origin: str | None, settings: Settings) -> Response:
    """Build a response to a CORS preflight (``OPTIONS``) request.

    * 204 with all the negotiated CORS headers if the origin is
      allowed.
    * 403 (with no CORS headers) otherwise — the spec says the
      server "should" respond, and rejecting preflight is the only
      way to make the browser drop the actual request.
    """
    if not origin or not is_origin_allowed(origin, settings.cors_origins):
        return Response(
            status_code=403,
            body=b"",
            headers={"content-length": "0"},
        )
    headers = build_cors_headers(origin, settings)
    headers[ACCESS_CONTROL_ALLOW_METHODS] = _joined(settings.cors_allow_methods)
    headers[ACCESS_CONTROL_ALLOW_HEADERS] = _joined(settings.cors_allow_headers)
    headers[ACCESS_CONTROL_MAX_AGE] = str(int(settings.cors_max_age_seconds))
    # Preflight responses must be cacheable; ``Vary`` must include
    # the request headers that influenced the response so caches
    # don't serve the wrong one.
    vary = headers.get(VARY, "Origin")
    headers[VARY] = f"{vary}, Access-Control-Request-Method, Access-Control-Request-Headers"
    return Response(
        status_code=204,
        body=b"",
        headers=headers,
    )


def problem_response(status: int, title: str, detail: str) -> Response:
    """Build a small ``application/problem+json`` error response.

    Kept here so the CORS preflight 403 path uses the same envelope
    shape as the rest of the API (Fase 39 will centralise this).
    """
    body: dict[str, Any] = {
        "type": f"about:blank/{title}",
        "title": title,
        "status": status,
        "detail": detail,
    }
    return Response(
        status_code=status,
        body=json.dumps(body).encode("utf-8"),
        headers={"content-type": "application/problem+json"},
    )


__all__ = [
    "ACCESS_CONTROL_ALLOW_ORIGIN",
    "ACCESS_CONTROL_ALLOW_METHODS",
    "ACCESS_CONTROL_ALLOW_HEADERS",
    "ACCESS_CONTROL_EXPOSE_HEADERS",
    "ACCESS_CONTROL_ALLOW_CREDENTIALS",
    "ACCESS_CONTROL_MAX_AGE",
    "VARY",
    "is_origin_allowed",
    "build_cors_headers",
    "build_preflight_response",
    "problem_response",
]
