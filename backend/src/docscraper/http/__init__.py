"""HTTP layer for docscraper.

Implements the polite, fast HTTP client used by the worker and the
``docscraper fetch`` CLI: HTTP/2, connection pooling, gzip + brotli
response decoding, per-host rate limiting, robots.txt with TTL,
exponential backoff with jitter, and conditional GET support.
"""

from docscraper.http.client import (
    FetchResult,
    HttpClient,
    conditional_headers_for_page,
    content_hash,
)
from docscraper.http.config import DEFAULT_BYPASS_ROBOTS_HOSTS, HttpConfig
from docscraper.http.rate_limit import RateLimiter
from docscraper.http.retry import (
    RetryDecision,
    RetryPolicy,
    classify_response,
    retry_after_seconds,
)
from docscraper.http.robots import RobotsCache

__all__ = [
    "FetchResult",
    "HttpClient",
    "HttpConfig",
    "DEFAULT_BYPASS_ROBOTS_HOSTS",
    "RateLimiter",
    "RetryDecision",
    "RetryPolicy",
    "RobotsCache",
    "classify_response",
    "conditional_headers_for_page",
    "content_hash",
    "retry_after_seconds",
]
