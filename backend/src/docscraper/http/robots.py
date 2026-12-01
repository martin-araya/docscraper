"""Cached robots.txt fetcher with TTL.

Backed by :mod:`urllib.robotparser` (stdlib, no extra dep). The cache
is keyed by ``host`` and expires after ``ttl_seconds``. Hosts in
:class:`~docscraper.http.config.HttpConfig.bypass_robots_hosts` skip the
network call and report ``allowed=True``.
"""

from __future__ import annotations

import time
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser

import httpx

from docscraper.http.retry import RetryPolicy, retry_after_seconds


class RobotsCache:
    """In-memory TTL cache for ``robots.txt`` lookups."""

    def __init__(
        self,
        client_factory: type[httpx.Client] | None = None,
        *,
        ttl_seconds: int = 3600,
        user_agent: str = "docscraper",
        bypass_hosts: tuple[str, ...] = (),
    ) -> None:
        self._client_factory = client_factory or httpx.Client
        self._ttl = ttl_seconds
        self._user_agent = user_agent
        self._bypass = {h.lower() for h in bypass_hosts}
        self._cache: dict[str, tuple[float, RobotFileParser | None]] = {}

    def invalidate(self, host: str | None = None) -> None:
        """Drop cached entries (``host=None`` clears the whole cache)."""
        if host is None:
            self._cache.clear()
            return
        self._cache.pop(host.lower(), None)

    def _parse_host(self, url: str) -> str:
        netloc = urlsplit(url).netloc.split("@")[-1]
        host = netloc.split(":")[0].lower()
        return host

    def _is_bypassed(self, host: str) -> bool:
        return host.lower() in self._bypass

    def _build_parser(self, host: str) -> RobotFileParser:
        parser = RobotFileParser()
        # Mark as fetched so can_fetch() always returns True
        parser.parse(iter([]))
        return parser

    def _fetch_robots(self, host: str) -> RobotFileParser | None:
        """Synchronously fetch and parse ``/robots.txt`` for ``host``."""
        robots_url = (
            f"https://{host}/robots.txt"
            if not host.startswith("http")
            else f"{host.rstrip('/')}/robots.txt"
        )
        if not robots_url.startswith("http"):
            robots_url = f"https://{host}/robots.txt"
        # Re-use a short-lived client with no proxy / no auth
        try:
            with self._client_factory(
                headers={"User-Agent": self._user_agent},
                follow_redirects=True,
                timeout=10.0,
            ) as client:
                response = client.get(robots_url)
        except httpx.HTTPError:
            return None
        if response.status_code >= 400:
            return None
        parser = RobotFileParser()
        parser.parse(response.text.splitlines())
        return parser

    def _get(self, host: str) -> RobotFileParser | None:
        """Return a (possibly cached) RobotFileParser for ``host``."""
        now = time.monotonic()
        entry = self._cache.get(host)
        if entry is not None:
            expires_at, parser = entry
            if expires_at > now:
                return parser
        parser = self._fetch_robots(host)
        self._cache[host] = (now + self._ttl, parser)
        return parser

    def allowed(self, url: str) -> bool:
        """Return True if ``robots.txt`` permits fetching ``url`` for our UA.

        Returns True when robots is missing, malformed, or bypassed.
        """
        host = self._parse_host(url)
        if self._is_bypassed(host):
            return True
        parser = self._get(host)
        if parser is None:
            return True
        try:
            return parser.can_fetch(self._user_agent, url)
        except Exception:
            return True

    def crawl_delay(self, url: str) -> float | None:
        """Return the ``Crawl-delay`` directive (in seconds) for the host, or None."""
        host = self._parse_host(url)
        if self._is_bypassed(host):
            return None
        parser = self._get(host)
        if parser is None:
            return None
        try:
            delay = parser.crawl_delay(self._user_agent)
        except Exception:
            return None
        return float(delay) if delay is not None else None


def robots_decision_from_response(
    response: httpx.Response, retry_policy: RetryPolicy
) -> tuple[RetryPolicy, float]:
    """Helper for tests: pull ``Retry-After`` off a 429/503 response."""
    return retry_policy, retry_after_seconds(response) or 0.0


__all__ = ["RobotsCache", "robots_decision_from_response"]
