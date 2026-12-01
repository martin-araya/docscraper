"""HTTP middleware for the docscraper API (Phases 20-25, 38, 39-40).

Seven concerns live here:

1. **Request-id**: tag every request with a stable id (echoed in the
   ``X-Request-ID`` response header and exposed to handlers via
   ``request.state.request_id``) so logs, events, and error responses
   can be correlated.
2. **Auth**: optional Bearer token enforced in ``before_request``.
   Public paths (``/health``, ``/ready``, ``/docs``, ``/openapi.json``)
   are exempt. When ``Settings.api_token`` is unset, the middleware is
   a no-op (development mode).
3. **CORS** (Phase 38): full preflight (``OPTIONS``) handling, allowed
   methods/headers, exposed headers (``X-Request-ID``, ``Retry-After``),
   optional credentials, and a 1-hour ``Max-Age``. Preflight requests
   short-circuit the chain in ``before_request`` so they never reach
   auth/rate-limit (browsers do not send the Authorization header on
   preflight by spec). Normal responses get the CORS headers from
   ``after_request`` so per-origin echoes work even when the
   underlying handler returns a dict.
4. **Body size limit** (Phase 25): reject requests larger than
   ``Settings.api_max_body_bytes`` with 413. Enforced in
   ``before_request`` so the body is never read by the handler.
5. **Rate limit** (Phase 25): simple per-key (token / IP) token
   bucket enforced in ``before_request`` for non-public paths.
   Exposed as :class:`RateLimiter` so tests can drive it directly.
6. **Exception handler** (Phase 39): global catch-all that maps
   domain exceptions to the right HTTP status and returns the
   standard ``application/problem+json`` envelope. Pydantic
   ``ValidationError`` is normalised to the same shape via
   :func:`docscraper.api.errors.validation_problem_response`.
   Stack traces are never returned when ``Settings.debug`` is
   ``False``.
7. **Error capture** (Phase 40): every 5xx response is also
   persisted to the ``errors`` table via
   :func:`docscraper.core.capture.capture_exception` so the
   audit dashboard can find them.

The middleware is intentionally sync — Robyn's ``before_request``,
``after_request`` and ``exception`` handlers accept both sync and
async functions; the sync form keeps the request flow linear and
makes tests deterministic.
"""

from __future__ import annotations

import contextlib
import contextvars
import json
import logging
import threading
import time
import uuid
from collections import deque
from typing import Any

from pydantic import ValidationError
from robyn import Response, Robyn

from docscraper.api.cors import (
    build_cors_headers,
    build_preflight_response,
    is_origin_allowed,
)
from docscraper.api.errors import (
    exc_to_problem,
    problem_response,
    validation_problem_response,
)
from docscraper.core.config import Settings
from docscraper.core.errors import ConfigError, DocscraperError

logger = logging.getLogger("docscraper.api")


# Phase 39: context var that the before_request middleware sets
# and the exception handler reads to attach the current
# request_id / path to the problem response. Robyn's exception
# handler is invoked with only the exception (not the request),
# so we have to ferry the context out-of-band.
_CURRENT_REQUEST_ID: contextvars.ContextVar[str | None] = contextvars.ContextVar(
    "docscraper_current_request_id", default=None
)
_CURRENT_REQUEST_PATH: contextvars.ContextVar[str | None] = contextvars.ContextVar(
    "docscraper_current_request_path", default=None
)


# Paths that are reachable without an ``api_token``.
PUBLIC_PATHS: frozenset[str] = frozenset(
    {
        "/health",
        "/ready",
        "/v1/service/load",
        "/docs",
        "/openapi.json",
        "/favicon.ico",
    }
)


# --- Request-id -----------------------------------------------------------


def _request_id_from_request(request: Any) -> str:
    """Return a stable request id, generating one if absent.

    The id is stored on ``request.state`` (so handlers can read
    it) and on the ``_CURRENT_REQUEST_ID`` contextvar (so the
    exception handler, which doesn't get the request, can read
    it). The first call wins — subsequent calls return the same
    id even if the caller passed a different one.
    """
    # Honor a previously-stored id first; this is what makes
    # multiple middleware calls within one request agree.
    existing_ctx = _CURRENT_REQUEST_ID.get()
    if existing_ctx:
        return existing_ctx
    headers = getattr(request, "headers", None) or {}
    rid = None
    if hasattr(headers, "get"):
        try:
            rid = headers.get("x-request-id")
        except TypeError:
            rid = None
    chosen = rid or uuid.uuid4().hex
    # Mirror to request.state (best-effort; not all Robyn
    # versions preserve it across middleware calls).
    state = getattr(request, "state", None)
    if state is not None:
        with contextlib.suppress(Exception):
            state.request_id = chosen
    else:
        with contextlib.suppress(Exception):
            request.state = type("state", (), {"request_id": chosen})()
    _CURRENT_REQUEST_ID.set(chosen)
    return chosen


def _request_path(request: Any) -> str:
    """Return the request path (e.g. ``/v1/runs/:run_id``) as a string.

    Robyn 0.88 exposes the URL as a ``Url`` object with a ``path``
    attribute rather than a top-level ``request.path`` field.
    """
    url = getattr(request, "url", None)
    if url is None:
        return ""
    if hasattr(url, "path"):
        return str(url.path)
    return str(url)


def _request_method(request: Any) -> str:
    """Return the HTTP method of ``request`` (uppercased, best-effort)."""
    method = getattr(request, "method", None)
    if method is None:
        return ""
    return str(method).upper()


def _request_origin(request: Any) -> str | None:
    headers = getattr(request, "headers", None)
    if headers is None or not hasattr(headers, "get"):
        return None
    try:
        origin = headers.get("origin")
    except TypeError:
        try:
            origin = headers.get("origin", None)
        except Exception:
            return None
    except Exception:
        return None
    if origin is None:
        return None
    return str(origin)


def _header_value(request: Any, name: str) -> str:
    headers = getattr(request, "headers", None) or {}
    if not hasattr(headers, "get"):
        return ""
    try:
        value = headers.get(name)
    except TypeError:
        try:
            value = headers.get(name, "")
        except Exception:
            return ""
    except Exception:
        return ""
    if value is None:
        return ""
    return str(value)


def _request_body_bytes(request: Any) -> bytes:
    body = getattr(request, "body", None)
    if body is None:
        return b""
    if isinstance(body, bytes):
        return body
    if isinstance(body, str):
        return body.encode("utf-8", errors="replace")
    return b""


# --- Rate limit (Phase 25) -----------------------------------------------


class RateLimiter:
    """In-memory token bucket for API requests (Phase 25).

    A single ``RateLimiter`` instance lives on the Robyn app and
    is shared across requests **within one process**. Because Robyn
    is shared-nothing across processes (Fase 27), a multi-process
    deployment effectively gets ``per_minute * num_processes``
    req/min per key. The real defense-in-depth lives in the
    reverse proxy (Fase 36).
    """

    def __init__(self, per_minute: int) -> None:
        self._per_minute = max(0, int(per_minute))
        self._lock = threading.Lock()
        # ``dict[key, deque[float]]`` of monotonic timestamps.
        self._buckets: dict[str, deque[float]] = {}

    @property
    def per_minute(self) -> int:
        return self._per_minute

    def check(self, key: str) -> tuple[bool, int]:
        """Return ``(allowed, retry_after_seconds)`` for ``key``."""
        if self._per_minute <= 0:
            return True, 0
        now = time.monotonic()
        with self._lock:
            bucket = self._buckets.setdefault(key, deque())
            cutoff = now - 60.0
            while bucket and bucket[0] < cutoff:
                bucket.popleft()
            if len(bucket) >= self._per_minute:
                retry = max(1, int(60.0 - (now - bucket[0])) + 1)
                return False, retry
            bucket.append(now)
            return True, 0

    def reset(self) -> None:
        """Drop all stored buckets (used by tests)."""
        with self._lock:
            self._buckets.clear()


# Module-level rate limiters keyed by ``Settings.api_rate_limit_per_minute``.
# Each app (one per process) gets its own limiter so tests don't
# share state across processes. ``_get_rate_limiter`` returns a
# thread-safe singleton for the current ``Settings``.
_LIMITERS: dict[int, RateLimiter] = {}
_LIMITERS_LOCK = threading.Lock()


def get_rate_limiter(per_minute: int) -> RateLimiter:
    with _LIMITERS_LOCK:
        limiter = _LIMITERS.get(per_minute)
        if limiter is None:
            limiter = RateLimiter(per_minute)
            _LIMITERS[per_minute] = limiter
        return limiter


def reset_rate_limiters() -> None:
    with _LIMITERS_LOCK:
        _LIMITERS.clear()


# --- Middleware installation ---------------------------------------------


def _too_large(settings: Settings, *, request_id: str | None = None) -> Response:
    resp = problem_response(
        status=413,
        title="payload_too_large",
        detail=f"request body exceeds {settings.api_max_body_bytes} bytes",
        request_id=request_id,
        settings=settings,
    )
    return resp


def _too_many_requests(
    retry_after: int,
    *,
    settings: Settings,
    request_id: str | None = None,
) -> Response:
    # ``Retry-After`` is the only header we add on top of the
    # envelope; problem_response returns its own headers dict so
    # we need to set Retry-After by hand.
    resp = problem_response(
        status=429,
        title="rate_limited",
        detail="rate limit exceeded",
        request_id=request_id,
        settings=settings,
    )
    _set_header(resp, "retry-after", str(retry_after))
    return resp


def _unauthorized(
    *,
    settings: Settings | None = None,
    request_id: str | None = None,
) -> Response:
    resp = problem_response(
        status=401,
        title="unauthorized",
        detail="missing or invalid bearer token",
        request_id=request_id,
        settings=settings,
    )
    _set_header(resp, "www-authenticate", "Bearer")
    return resp


def _bearer_token(request: Any) -> str | None:
    """Extract the ``Bearer`` token from the request (or ``None``)."""
    auth = _header_value(request, "authorization")
    if not auth:
        return None
    if not auth.lower().startswith("bearer "):
        return None
    token = auth[7:].strip()
    return token or None


def _rate_limit_key(request: Any) -> str:
    token = _bearer_token(request)
    if token:
        return f"t:{token}"
    ip = _header_value(request, "x-forwarded-for") or _header_value(request, "x-real-ip")
    if ip:
        # Take the first hop only.
        return f"i:{ip.split(',')[0].strip()}"
    # Fall back to the request's ip_addr attribute.
    return f"i:{getattr(request, 'ip_addr', '') or 'unknown'}"


def install_middleware(app: Robyn, settings: Settings) -> None:
    """Install request-id, body limit, auth, rate-limit, and CORS on ``app``."""

    @app.before_request()
    def _cors_preflight(request: Any) -> Any:
        """Short-circuit CORS preflight (``OPTIONS``) requests (Phase 38).

        Preflight requests never carry an ``Authorization`` header
        (the spec forbids it), so they bypass the auth and rate
        limit checks. We attach a request-id first so the log
        line is correlatable, then return the preflight response
        which terminates the chain. The response also carries the
        request-id so cross-origin tooling can correlate logs.
        """
        if _request_method(request) != "OPTIONS":
            return request
        # Public paths don't need CORS preflight, but we still
        # answer it so cross-origin monitoring tools don't break.
        origin = _request_origin(request)
        if origin is None:
            # No Origin → not a CORS preflight, let the chain
            # continue (the route may be a real OPTIONS handler).
            return request
        rid: str | None = None
        with contextlib.suppress(Exception):
            rid = _request_id_from_request(request)
        resp = build_preflight_response(origin, settings)
        if rid:
            _set_header(resp, "X-Request-ID", rid)
        return resp

    @app.before_request()
    def _attach_request_id(request: Any) -> Any:
        with contextlib.suppress(Exception):
            rid = _request_id_from_request(request)
            _CURRENT_REQUEST_ID.set(rid)
        with contextlib.suppress(Exception):
            _CURRENT_REQUEST_PATH.set(_request_path(request))
        return request

    @app.before_request()
    def _check_body_size(request: Any) -> Any:
        # Cheap check: if Content-Length is present, trust it and 413
        # early. If the header is missing or lies, the handler / Pydantic
        # will catch the actual body length when it tries to parse it.
        cl = _header_value(request, "content-length")
        if cl:
            try:
                if int(cl) > settings.api_max_body_bytes:
                    return _too_large(settings, request_id=_safe_request_id(request))
            except ValueError:
                return _too_large(settings, request_id=_safe_request_id(request))
        # Fallback: read the body (if any) and compare.
        body = _request_body_bytes(request)
        if len(body) > settings.api_max_body_bytes:
            return _too_large(settings, request_id=_safe_request_id(request))
        return request

    @app.before_request()
    def _auth(request: Any) -> Any:
        path = _request_path(request)
        rid = _safe_request_id(request)
        if path in PUBLIC_PATHS:
            return request
        if not settings.api_token:
            return request
        # Phase 38: a stream token (``?token=st_...``) is an
        # alternative credential for the SSE endpoint. The events
        # handler validates the token (signature + ``run_id`` bind
        # + expiry); here we only need to skip the bearer check so
        # the request reaches the handler at all.
        try:
            qp = request.query_params
        except Exception:
            qp = None
        if qp is not None:
            stream_token = qp.get("token", None)
            if stream_token and stream_token.startswith("st_"):
                return request
        auth = _header_value(request, "authorization")
        if not auth.startswith("Bearer "):
            return _unauthorized(settings=settings, request_id=rid)
        presented = auth.removeprefix("Bearer ").strip()
        if presented != settings.api_token:
            return _unauthorized(settings=settings, request_id=rid)
        return request

    @app.before_request()
    def _rate_limit(request: Any) -> Any:
        path = _request_path(request)
        if path in PUBLIC_PATHS:
            return request
        if settings.api_rate_limit_per_minute <= 0:
            return request
        key = _rate_limit_key(request)
        limiter = get_rate_limiter(settings.api_rate_limit_per_minute)
        allowed, retry = limiter.check(key)
        if not allowed:
            return _too_many_requests(
                retry,
                settings=settings,
                request_id=_safe_request_id(request),
            )
        return request

    @app.after_request()
    def _emit_response_headers(request: Any, response: Any) -> Any:
        """Emit the request-id and CORS headers on the outgoing response.

        Robyn 0.88 documents the after_request signature as
        ``(request, response)`` — see the project's middleware
        examples and verified by the Fase 26 E2E tests against a
        real Robyn server. The previous comment in this module
        had the order reversed; that worked with the in-process
        ``TestClient`` because the TestClient dispatches
        differently, but a real subprocess server returns 500 with
        ``"After middleware returned a request"``.

        Phase 38: also writes the full CORS header set (origin
        echo, ``Vary: Origin``, optional credentials, exposed
        headers) on every non-preflight response that carries an
        ``Origin`` header from an allowed origin.
        """
        try:
            rid = _request_id_from_request(request)
        except Exception:
            rid = None
        if rid:
            _set_header(response, "X-Request-ID", rid)
        try:
            origin = _request_origin(request)
        except Exception:
            origin = None
        if origin and is_origin_allowed(origin, settings.cors_origins):
            for header_name, header_value in build_cors_headers(origin, settings).items():
                _set_header(response, header_name, header_value)
        return response


# --- Exception handler ----------------------------------------------------


def install_exception_handler(app: Robyn, settings: Settings) -> None:
    """Install a global exception handler on ``app``.

    Phase 39: every 5xx is also persisted to the ``errors`` table
    via :func:`docscraper.core.capture.capture_exception` (4xx are
    not — those are user mistakes, not bugs).
    """

    @app.exception
    def _on_exception(exception: BaseException) -> Any:
        rid = _CURRENT_REQUEST_ID.get()
        path = _CURRENT_REQUEST_PATH.get()
        # Pydantic's ``ValidationError`` is a subclass of
        # ``ValueError`` but not a ``DocscraperError``; translate
        # it first so the body's ``errors[]`` array is populated.
        if isinstance(exception, ValidationError):
            return validation_problem_response(
                exception,
                settings=settings,
                request_id=rid,
                instance=path,
            )
        resp = exc_to_problem(
            exception,
            settings=settings,
            request_id=rid,
            instance=path,
        )
        # Capture 5xx only — 4xx are not bugs.
        try:
            status_code = int(getattr(resp, "status_code", 0))
        except (TypeError, ValueError):
            status_code = 0
        if status_code >= 500:
            _record_api_5xx(exception, settings, rid=rid, path=path)
        return resp


def _record_api_5xx(
    exception: BaseException,
    settings: Settings,
    *,
    rid: str | None = None,
    path: str | None = None,
) -> None:
    """Persist an API-level 5xx to the ``errors`` table.

    Failures of the persistence itself are logged and swallowed —
    a write glitch in the audit log must never cause a second
    exception to bubble up from the exception handler.
    """
    try:
        # Build the context dict that capture_exception merges in.
        # The decorator's *kwargs* mechanism can't pass our locals,
        # so we use the programmatic API directly.
        from datetime import UTC, datetime

        from docscraper.core.fingerprint import fingerprint, normalize_url
        from docscraper.core.models import new_id
        from docscraper.store.connection import Store

        cat = "api"
        sev = "error"
        message = str(exception) or type(exception).__name__
        stack = "".join(
            __import__("traceback").format_exception(
                type(exception), exception, exception.__traceback__
            )
        )
        fp = fingerprint(
            category=cat,
            stage="handler",
            exception_type=type(exception).__name__,
            message=message,
            url_pattern=path or "",
        )
        url_pattern = normalize_url(path) if path else None
        try:
            store = Store.open(settings.db_path)
        except Exception as store_exc:
            logger.warning("api handler: cannot open store (%s)", store_exc)
            return
        try:
            record, _ = store.errors.upsert_by_fingerprint(
                fingerprint=fp,
                category=cat,
                stage="handler",
                severity=sev,
                exception_type=type(exception).__name__,
                message=message,
                stack=stack,
                context={
                    "stage": "handler",
                    "category": cat,
                    "request_id": rid,
                    "url": path,
                },
                ts=datetime.now(UTC),
                url=path,
                url_pattern=url_pattern,
                new_id=new_id(),
            )
            store.errors.record_occurrence(
                error_id=record.id,
                ts=datetime.now(UTC),
            )
        except Exception as store_exc:  # pragma: no cover - defensive
            logger.warning("api handler: failed to persist 5xx: %s", store_exc)
        finally:
            with contextlib.suppress(Exception):
                store.close()
    except Exception as outer_exc:  # pragma: no cover - defensive
        logger.warning("api handler: capture crashed: %s", outer_exc)


def _render_exception(exception: BaseException, settings: Settings) -> tuple[int, dict[str, Any]]:
    """Map ``exception`` to ``(status, body)`` (legacy, used by tests).

    Phase 39 keeps this helper around because the unit tests of
    Fase 20/22 still call it directly. The production path goes
    through :func:`api.errors.exc_to_problem` which honours the
    ``status`` class attribute on :class:`DocscraperError`
    subclasses.

    The legacy behaviour: domain errors default to 422 unless
    ``context['status']`` is set. This matches the Fase 20 contract.
    """
    if isinstance(exception, ConfigError):
        return 422, _error_body("config_error", str(exception), settings)
    if isinstance(exception, DocscraperError):
        status = int(exception.context.get("status", 422)) if exception.context else 422
        return status, _error_body(type(exception).__name__.lower(), str(exception), settings)
    # Catch-all: 500.
    return 500, _error_body("internal_error", "an unexpected error occurred", settings)


def _error_body(code: str, message: str, settings: Settings) -> dict[str, Any]:
    body: dict[str, Any] = {
        "type": f"about:blank/{code}",
        "title": code,
        "status": 0,  # filled in by caller
        "detail": message,
        "instance": "",
        "request_id": "",
    }
    if settings.debug:
        body["debug"] = True
    return body


# --- Helpers --------------------------------------------------------------


def _set_header(response: Any, key: str, value: str) -> None:
    headers = getattr(response, "headers", None)
    if headers is None:
        return
    try:
        if hasattr(headers, "__setitem__"):
            headers[key] = value
        elif hasattr(headers, "add"):
            headers.add(key, value)
    except Exception:
        pass


def _safe_request_id(request: Any) -> str | None:
    """Return ``request.state.request_id`` (or generate one) without raising."""
    try:
        return _request_id_from_request(request)
    except Exception:
        return None


def _encode_body(body: dict[str, Any]) -> str:
    return json.dumps(body)


__all__ = [
    "PUBLIC_PATHS",
    "RateLimiter",
    "get_rate_limiter",
    "reset_rate_limiters",
    "install_middleware",
    "install_exception_handler",
    "_render_exception",  # exported for tests
    "_too_large",
    "_too_many_requests",
]
