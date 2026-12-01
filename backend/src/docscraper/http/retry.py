"""Retry policy for the HTTP client.

Defines :class:`RetryPolicy` and the :func:`classify_response` helper
that turns a response (or transport exception) into a
:class:`RetryDecision`.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from random import Random
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import httpx


import socket

# Status codes that justify a retry.
_RETRY_STATUSES: frozenset[int] = frozenset({408, 425, 429, 500, 502, 503, 504})


class RetryDecision(Enum):
    """Outcome of a single fetch attempt."""

    SUCCESS = "success"
    RETRY = "retry"
    GIVE_UP = "give_up"


def is_dns_error(exc: BaseException | None) -> bool:
    """Return True if ``exc`` was caused by DNS resolution failure."""
    if exc is None:
        return False
    curr: BaseException | None = exc
    while curr is not None:
        if isinstance(curr, socket.gaierror):
            return True
        msg = str(curr).lower()
        if (
            "nodename nor servname provided" in msg
            or "name or service not known" in msg
            or "temporary failure in name resolution" in msg
            or "failed to resolve" in msg
            or "nxdomain" in msg
            or "getaddrinfo failed" in msg
        ):
            return True
        curr = curr.__cause__ or curr.__context__
    return False


def classify_response(
    response: httpx.Response | None,
    exc: BaseException | None,
    *,
    user_agent: str | None = None,
) -> RetryDecision:
    """Return the next action given a response and/or transport exception.

    The :class:`RetryPolicy` calls this for every attempt.
    """
    if exc is not None:
        if is_dns_error(exc):
            return RetryDecision.GIVE_UP
        # Network / connect / read / timeout / etc. → always retryable
        # (the policy caps the total number of attempts).
        return RetryDecision.RETRY
    if response is None:
        return RetryDecision.GIVE_UP
    if response.status_code < 400:
        # 2xx, 3xx (including 304) are terminal for our purposes
        return RetryDecision.SUCCESS
    if response.status_code in _RETRY_STATUSES:
        return RetryDecision.RETRY
    return RetryDecision.GIVE_UP


def retry_after_seconds(response: httpx.Response | None) -> float | None:
    """Return the ``Retry-After`` delay in seconds, or ``None`` if absent.

    Supports both the delta-seconds and HTTP-date forms. Malformed values
    are ignored (return ``None``) so the caller can fall back to the
    backoff schedule.
    """
    if response is None:
        return None
    raw = response.headers.get("retry-after")
    if raw is None or not raw.strip():
        return None
    raw = raw.strip()
    # Delta-seconds form
    if raw.isdigit():
        return float(raw)
    # HTTP-date form
    from datetime import UTC, datetime
    from email.utils import parsedate_to_datetime

    try:
        dt = parsedate_to_datetime(raw)
    except (TypeError, ValueError):
        return None
    if dt is None:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    delta = (dt - datetime.now(UTC)).total_seconds()
    return max(0.0, delta)


@dataclass(frozen=True)
class RetryPolicy:
    """Exponential backoff with jitter for the HTTP client."""

    max_attempts: int = 6
    base_delay_s: float = 0.5
    max_delay_s: float = 30.0
    jitter_pct: float = 0.2

    def decide(
        self,
        attempt: int,
        response: httpx.Response | None,
        exc: BaseException | None,
    ) -> RetryDecision:
        """Classify a response, honouring ``max_attempts``.

        ``attempt`` is 1-indexed. ``max_attempts=3`` means: first try +
        up to 2 retries (3 attempts total). When ``attempt`` reaches
        ``max_attempts`` and the response is still retryable, give up.
        """
        decision = classify_response(response, exc)
        if decision is not RetryDecision.RETRY:
            return decision
        # Only retry if we have attempts left.
        if attempt >= self.max_attempts:
            return RetryDecision.GIVE_UP
        return RetryDecision.RETRY

    def delay_for(
        self,
        attempt: int,
        retry_after: float | None = None,
        *,
        rng: Random | None = None,
    ) -> float:
        """Return the delay (seconds) to sleep before the next attempt.

        ``attempt`` is 1-indexed: the first retry uses ``base_delay_s``;
        the second ``base_delay_s * 2``; etc. Jitter is applied as
        ``±jitter_pct`` of the computed value. ``retry_after`` (from the
        server's ``Retry-After`` header) is used as a floor.
        """
        if attempt < 1:
            return 0.0
        raw = min(self.base_delay_s * (2 ** (attempt - 1)), self.max_delay_s)
        rng_obj: Random = rng if rng is not None else Random()
        if self.jitter_pct > 0:
            spread = raw * self.jitter_pct
            raw = raw + rng_obj.uniform(-spread, spread)
        raw = max(0.0, raw)
        if retry_after is not None:
            raw = max(raw, retry_after)
        return float(raw)


__all__ = [
    "RetryDecision",
    "RetryPolicy",
    "classify_response",
    "is_dns_error",
    "retry_after_seconds",
]
