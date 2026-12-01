"""RFC 9457 problem-details envelope for the docscraper API (Phase 39).

Every error response from the API (4xx and 5xx) goes through
:func:`problem_response`, which produces a single canonical
envelope::

    {
        "type": "about:blank/<slug>",
        "title": "<human-readable summary>",
        "status": <int>,
        "detail": "<message>",
        "instance": "<request path with #<request_id>>",
        "request_id": "<hex>",
        "errors": [...]            # only for 422 from Pydantic
    }

with ``Content-Type: application/problem+json``.

The envelope is deliberately wider than RFC 9457 (the
``request_id`` field is an extension). It's the field operators
rely on to grep server logs and correlate with the client; the
shape was chosen in :mod:`docscraper.api.middleware` (Fase 20)
and kept stable here.

Design choices that matter:

* ``debug=False`` (the default) never includes a stack trace in
  the body — stack traces leak file paths and confuse users.
  Operators get the full trace in the log line emitted by the
  middleware.
* ``debug=True`` adds a ``debug: true`` flag to the body so a
  curl-based test can see that the debug path was hit, but the
  body still doesn't contain the trace. The trade-off: the only
  way to see traces in dev is the log; clients that need the
  trace should add a ``X-Force-Trace: 1`` header (not yet
  implemented; reserved for Fase 44 if the frontend needs it).
* Pydantic's ``ValidationError`` is translated to the same
  envelope via :func:`validation_problem_response` so clients
  only need to handle one error shape.
"""

from __future__ import annotations

import json
import logging
from typing import Any

from pydantic import ValidationError
from robyn import Response

from docscraper.core.config import Settings
from docscraper.core.errors import ConfigError, DocscraperError

logger = logging.getLogger("docscraper.api.errors")

PROBLEM_CONTENT_TYPE = "application/problem+json"


def _request_path_from_instance(instance: str | None) -> str:
    """Return ``instance`` unchanged (or empty) for inclusion in the body."""
    if not instance:
        return ""
    return str(instance)


def problem_response(
    status: int,
    title: str,
    detail: str = "",
    *,
    request_id: str | None = None,
    instance: str | None = None,
    errors: list[dict[str, Any]] | None = None,
    settings: Settings | None = None,
) -> Response:
    """Build a :class:`Response` with the canonical problem-details body.

    Parameters
    ----------
    status:
        HTTP status code (e.g. ``404``, ``500``).
    title:
        Short human-readable summary. Becomes the ``title`` field
        in the body and the ``code`` part of ``type``
        (``about:blank/<title>``).
    detail:
        Longer, more specific message. Defaults to ``""`` when
        there's nothing useful to say.
    request_id:
        Stable id for the request (echoed in ``X-Request-ID``).
        Included in the body so the client doesn't need to
        cross-reference headers.
    instance:
        Path of the failing request. Combined with ``request_id``
        to produce the RFC 9457 ``instance`` value
        (``<path>#<request_id>``).
    errors:
        Optional ``errors[]`` array (used by Pydantic validation
        results). When non-empty, the body adds it as a top-level
        field.
    settings:
        Used to read ``debug``. Defaults are safe (``debug=False``).
    """
    body: dict[str, Any] = {
        "type": f"about:blank/{title}",
        "title": title,
        "status": int(status),
        "detail": detail or "",
        "instance": "",
        "request_id": request_id or "",
    }
    if instance:
        body["instance"] = f"{instance}#{request_id}" if request_id else instance
    if errors:
        body["errors"] = list(errors)
    if settings is not None and getattr(settings, "debug", False):
        body["debug"] = True
    return Response(
        status_code=int(status),
        body=json.dumps(body).encode("utf-8"),
        headers={"content-type": PROBLEM_CONTENT_TYPE},
    )


def exc_to_problem(
    exception: BaseException,
    *,
    settings: Settings | None = None,
    request_id: str | None = None,
    instance: str | None = None,
) -> Response:
    """Map an arbitrary exception to the canonical problem response.

    Mapping rules:

    * :class:`ConfigError` → 422 (kept for backward compat with
      Fase 20 — the API surfaces misconfiguration as a
      request-level error, not a 5xx).
    * :class:`DocscraperError` → its class ``status`` attribute
      (e.g. ``NotFoundError.status == 404``,
      ``NetworkError.status == 502``).
    * :class:`ValidationError` (Pydantic) → 422 with the
      structured ``errors[]`` array.
    * Everything else → 500 with a generic message.
    """
    if isinstance(exception, ConfigError):
        return problem_response(
            status=422,
            title="config_error",
            detail=str(exception),
            request_id=request_id,
            instance=instance,
            settings=settings,
        )
    if isinstance(exception, ValidationError):
        return validation_problem_response(
            exception,
            request_id=request_id,
            instance=instance,
            settings=settings,
        )
    if isinstance(exception, DocscraperError):
        status_code = int(exception.status)
        title = type(exception).__name__.lower()
        return problem_response(
            status=status_code,
            title=title,
            detail=exception.message or title,
            request_id=request_id,
            instance=instance,
            settings=settings,
        )
    # Catch-all: 500.
    logger.warning(
        "api 5xx: %r (type=%s)",
        exception,
        type(exception).__name__,
        exc_info=settings is not None and getattr(settings, "debug", False),
    )
    return problem_response(
        status=500,
        title="internal_error",
        detail="an unexpected error occurred",
        request_id=request_id,
        instance=instance,
        settings=settings,
    )


def validation_problem_response(
    exc: ValidationError,
    *,
    request_id: str | None = None,
    instance: str | None = None,
    settings: Settings | None = None,
) -> Response:
    """Build a 422 problem response from a Pydantic ``ValidationError``."""
    errors: list[dict[str, Any]] = []
    for err in exc.errors():
        # Pydantic 2 ``errors()`` returns dicts with at least
        # ``type``, ``loc``, ``msg``, ``input`` and sometimes
        # ``ctx``. We surface everything but the raw input (which
        # may include secrets the user sent back).
        loc = list(err.get("loc", ()) or ())
        errors.append(
            {
                "type": err.get("type", "validation_error"),
                "loc": [str(p) for p in loc],
                "msg": err.get("msg", ""),
            }
        )
    return problem_response(
        status=422,
        title="validation_error",
        detail=f"request validation failed ({len(errors)} error(s))",
        errors=errors,
        request_id=request_id,
        instance=instance,
        settings=settings,
    )


__all__ = [
    "PROBLEM_CONTENT_TYPE",
    "problem_response",
    "exc_to_problem",
    "validation_problem_response",
]


_ = _request_path_from_instance  # reserved for a future helper
