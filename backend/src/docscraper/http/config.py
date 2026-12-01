"""HTTP client configuration.

A small, typed view of the relevant :class:`~docscraper.core.config.Settings`
fields. Keeps the HTTP layer free of Pydantic-settings concerns.
"""

from __future__ import annotations

from dataclasses import dataclass

from docscraper.core.config import Settings

# Hosts for which robots.txt is not consulted. The bench server runs on
# 127.0.0.1 / ::1; explicit ``bench.local`` is a courtesy.
DEFAULT_BYPASS_ROBOTS_HOSTS: tuple[str, ...] = (
    "127.0.0.1",
    "localhost",
    "::1",
    "bench.local",
)

# Default number of concurrent in-flight requests per host. The token
# bucket fills at ``1 / max(crawl_delay_s, 0)`` tokens/second and has
# capacity ``concurrent_per_host``. A crawl-delay of 0 means "as fast as
# the bucket allows" — 4 by default, which is well under what most
# CDNs tolerate. Operators can tighten with ``http_concurrent_per_host``
# in :class:`Settings`.
DEFAULT_CONCURRENT_PER_HOST: int = 4


@dataclass(frozen=True)
class HttpConfig:
    """Configuration for :class:`docscraper.http.client.HttpClient`."""

    user_agent: str
    timeout_s: float
    max_connections: int
    crawl_delay_s: float
    robots_ttl_s: int
    bypass_robots_hosts: tuple[str, ...] = DEFAULT_BYPASS_ROBOTS_HOSTS
    accept_encoding: str = "gzip, br"
    concurrent_per_host: int = DEFAULT_CONCURRENT_PER_HOST
    verify_ssl: bool = True
    ca_bundle: str | None = None

    @classmethod
    def from_settings(cls, settings: Settings) -> HttpConfig:
        return cls(
            user_agent=settings.http_user_agent,
            timeout_s=settings.http_timeout_seconds,
            max_connections=settings.http_max_connections,
            crawl_delay_s=settings.crawl_delay_default_seconds,
            robots_ttl_s=settings.robots_cache_seconds,
            concurrent_per_host=settings.http_concurrent_per_host,
            verify_ssl=settings.http_verify_ssl,
            ca_bundle=settings.http_ca_bundle,
        )

    def robots_bypassed(self, host: str) -> bool:
        """Return True if robots.txt must not be fetched for ``host``."""
        return host.lower() in self.bypass_robots_hosts


__all__ = [
    "HttpConfig",
    "DEFAULT_BYPASS_ROBOTS_HOSTS",
    "DEFAULT_CONCURRENT_PER_HOST",
]
