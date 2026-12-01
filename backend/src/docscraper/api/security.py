"""Startup safety checks for the Robyn API (Fase 48).

The stream-token signer (see :mod:`docscraper.api.auth_stream`) falls
back to a per-process random secret when neither
``Settings.stream_token_secret`` nor ``Settings.api_token`` is set.
That fallback is fine for a single-process dev server, but with
``api_processes > 1`` each process would mint its own secret and
tokens issued by process A would be rejected by process B. The
shared-nothing model therefore requires a **stable** signing key
across all processes.

This module centralises the check so both ``cli.serve`` (which
must abort before ``app.start()``) and the ``create_app`` startup
handler (which only logs) can call the same helper.
"""

from __future__ import annotations

import logging

from docscraper.core.config import Settings

logger = logging.getLogger("docscraper.api.security")


def _has_stable_signing_key(settings: Settings) -> bool:
    """Return ``True`` when a stable signing key is configured."""
    return bool(settings.stream_token_secret) or bool(settings.api_token)


class StreamSigningKeyError(RuntimeError):
    """Raised when the server is about to start without a stable signing key."""


def check_stream_signing_key(settings: Settings) -> None:
    """Validate that the server can issue and verify stream tokens consistently.

    * With a stable key (``stream_token_secret`` or ``api_token`` set):
      return silently.
    * Without a stable key and ``api_processes == 1``: emit a WARNING
      and return. The server boots; tokens are per-process.
    * Without a stable key and ``api_processes > 1``: raise
      :class:`StreamSigningKeyError`. The CLI turns this into exit
      code 1; tests can also catch it.
    """
    if _has_stable_signing_key(settings):
        return
    if settings.api_processes > 1:
        raise StreamSigningKeyError(
            "refusing to start: api_processes>1 requires a stable stream signing key. "
            "Set DOCSCRAPER_STREAM_TOKEN_SECRET (or DOCSCRAPER_API_TOKEN) so all processes "
            "can validate the same tokens."
        )
    logger.warning(
        "using a per-process random stream-token secret. Tokens will not survive a "
        "restart and will not validate across processes. Set DOCSCRAPER_STREAM_TOKEN_SECRET "
        "(or DOCSCRAPER_API_TOKEN) for stable issuance in production."
    )


def require_stream_token_in_multi_process(settings: Settings) -> None:
    """Convenience wrapper used by ``cli.serve`` to fail fast.

    Identical to :func:`check_stream_signing_key` but documented as a
    precondition for boot so static analysers and the CLI can use the
    same entry point.
    """
    check_stream_signing_key(settings)


__all__ = [
    "StreamSigningKeyError",
    "check_stream_signing_key",
    "require_stream_token_in_multi_process",
]
