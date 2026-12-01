"""HTTP client for docscraper.

Wraps :mod:`httpx` with:

* HTTP/2 with connection pooling
* gzip + brotli response decoding (transparent — :mod:`httpx` does it
  when the ``brotli`` package is installed)
* Per-host rate limiting (serialised with a wall-clock gap)
* robots.txt cache with TTL and per-host bypass list
* Exponential backoff with jitter on 408/425/429/5xx; honours
  ``Retry-After``
* Conditional GET headers (``If-None-Match`` / ``If-Modified-Since``)
  are passed through unchanged — the caller builds them from the store
* :class:`FetchResult` is the immutable return value
"""

from __future__ import annotations

import asyncio
import gzip
import hashlib
import ssl
import time
from dataclasses import dataclass, field
from typing import Any
from urllib.parse import urlsplit

import httpx

try:
    import truststore

    _TRUSTSTORE_AVAILABLE = True
except ImportError:  # pragma: no cover
    _TRUSTSTORE_AVAILABLE = False

from docscraper.core.config import Settings
from docscraper.core.dates import parse_http_date
from docscraper.core.errors import NetworkError, RobotsBlocked, UpstreamError
from docscraper.http.config import HttpConfig
from docscraper.http.host_decision import HostDecisionCache, host_from_url
from docscraper.http.rate_limit import RateLimiter, TokenBucketRateLimiter
from docscraper.http.retry import (
    RetryDecision,
    RetryPolicy,
    retry_after_seconds,
)
from docscraper.http.robots import RobotsCache


@dataclass(frozen=True)
class FetchResult:
    """Immutable result of a single :meth:`HttpClient.fetch` call."""

    status: int
    url: str
    final_url: str
    body: bytes | None
    etag: str | None
    last_modified: str | None
    content_type: str | None
    content_encoding: str | None
    duration_ms: float
    from_cache: bool
    attempts: int
    bytes_downloaded: int
    headers: dict[str, str] = field(default_factory=dict)

    @property
    def ok(self) -> bool:
        return self.status < 400

    @property
    def not_modified(self) -> bool:
        return self.status == 304


class HttpClient:
    """Async HTTP client built on :mod:`httpx.AsyncClient`."""

    def __init__(
        self,
        config: HttpConfig,
        *,
        retry_policy: RetryPolicy | None = None,
        rate_limiter: RateLimiter | None = None,
        token_bucket: TokenBucketRateLimiter | None = None,
        robots: RobotsCache | None = None,
        client: httpx.AsyncClient | None = None,
        needs_js_cache: HostDecisionCache[bool] | None = None,
    ) -> None:
        self._config = config
        self._retry = retry_policy or RetryPolicy()
        # Phase 29 B.4: the default rate limiter is now the
        # token-bucket; the old gap-and-lock is kept as a fallback
        # when callers pass an explicit ``rate_limiter=`` for
        # backwards compatibility.
        if token_bucket is not None:
            self._rate_limiter: RateLimiter | TokenBucketRateLimiter = token_bucket
        elif rate_limiter is not None:
            self._rate_limiter = rate_limiter
        else:
            self._rate_limiter = TokenBucketRateLimiter(
                config.crawl_delay_s,
                concurrent_per_host=config.concurrent_per_host,
            )
        self._robots = robots or RobotsCache(
            ttl_seconds=config.robots_ttl_s,
            user_agent=config.user_agent,
            bypass_hosts=config.bypass_robots_hosts,
        )
        self._owns_client = client is None
        self._client = client
        self._client_lock = asyncio.Lock()
        # Phase 29 B.5: per-host LRU+TTL cache for "does this host
        # need JS rendering?". The decision is stable per-host in
        # practice (a site is either a SPA shell or it isn't), so a
        # 1 000-page crawl benefits from a single detection per host
        # instead of 1 000.
        from docscraper.render.detector import JsDetector

        self._needs_js_cache: HostDecisionCache[bool] = needs_js_cache or HostDecisionCache(
            lambda _host, body: JsDetector.needs_render(body),
            max_entries=256,
            ttl_seconds=3600.0,
        )

    @classmethod
    def from_settings(
        cls, settings: Settings, *, client: httpx.AsyncClient | None = None
    ) -> HttpClient:
        return cls(HttpConfig.from_settings(settings), client=client)

    async def __aenter__(self) -> HttpClient:
        await self._ensure_client()
        return self

    async def __aexit__(self, *exc: Any) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        if self._owns_client and self._client is not None:
            await self._client.aclose()
            self._client = None

    async def _ensure_client(self) -> httpx.AsyncClient:
        if self._client is not None:
            return self._client
        async with self._client_lock:
            if self._client is None:
                ssl_context: Any = True
                if not self._config.verify_ssl:
                    ssl_context = False
                elif self._config.ca_bundle:
                    try:
                        ssl_context = ssl.create_default_context(cafile=self._config.ca_bundle)
                    except Exception:
                        ssl_context = self._config.ca_bundle
                elif _TRUSTSTORE_AVAILABLE:
                    try:
                        ssl_context = truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
                    except Exception:  # pragma: no cover
                        ssl_context = True

                self._client = httpx.AsyncClient(
                    http2=True,
                    verify=ssl_context,
                    headers={
                        "User-Agent": self._config.user_agent,
                        "Accept-Encoding": self._config.accept_encoding,
                    },
                    limits=httpx.Limits(
                        max_connections=self._config.max_connections,
                        max_keepalive_connections=self._config.max_connections,
                    ),
                    follow_redirects=True,
                    timeout=httpx.Timeout(self._config.timeout_s),
                )
            return self._client

    def allowed_by_robots(self, url: str) -> bool:
        return self._robots.allowed(url)

    def crawl_delay_for(self, url: str) -> float | None:
        return self._robots.crawl_delay(url)

    def rate_limiter(self) -> RateLimiter | TokenBucketRateLimiter:
        return self._rate_limiter

    def needs_js(self, url: str, body: bytes | str | None) -> bool:
        """Return True if the host behind ``url`` needs JS rendering.

        The decision is memoised per-host (LRU + 1 h TTL) so a
        crawler that hits the same domain many times reuses the first
        detection result.
        """
        host = host_from_url(url)
        if not host:
            # No host (file://, relative URL, …); fall back to the
            # raw detector so callers still get a sensible answer.
            from docscraper.render.detector import JsDetector

            return JsDetector.needs_render(body)
        return self._needs_js_cache.get_or_compute(host, body)

    def invalidate_host_decision(self, host: str | None = None) -> None:
        """Drop cached per-host decisions. Test helper."""
        self._needs_js_cache.invalidate(host)

    async def fetch(
        self,
        url: str,
        *,
        headers: dict[str, str] | None = None,
        timeout_s: float | None = None,
    ) -> FetchResult:
        """Fetch ``url`` once with all policies applied.

        ``headers`` may contain ``If-None-Match`` / ``If-Modified-Since``
        for conditional GETs; the client does not interpret them.
        """
        return await self._request(
            "GET",
            url,
            headers=headers,
            timeout_s=timeout_s,
            raise_on_status=True,
            body_none=False,
        )

    async def head(
        self,
        url: str,
        *,
        headers: dict[str, str] | None = None,
        timeout_s: float | None = None,
    ) -> FetchResult:
        """Check ``url`` with HEAD without downloading the body.

        Unlike :meth:`fetch`, a 4xx/5xx response is returned as a
        :class:`FetchResult` instead of raising, so callers can report
        the status (``parse-links --validate``). Some servers reject
        HEAD with 405/501; in that case one GET is made as a fallback
        and its body is discarded.
        """
        result = await self._request(
            "HEAD",
            url,
            headers=headers,
            timeout_s=timeout_s,
            raise_on_status=False,
            body_none=True,
        )
        if result.status in (405, 501):
            return await self._request(
                "GET",
                url,
                headers=headers,
                timeout_s=timeout_s,
                raise_on_status=False,
                body_none=True,
            )
        return result

    async def _request(
        self,
        method: str,
        url: str,
        *,
        headers: dict[str, str] | None,
        timeout_s: float | None,
        raise_on_status: bool,
        body_none: bool,
    ) -> FetchResult:
        if not self._robots.allowed(url):
            raise RobotsBlocked(
                f"robots.txt disallows fetching {url}",
                context={"url": url, "user_agent": self._config.user_agent},
            )

        request_headers = dict(headers or {})
        host = urlsplit(url).hostname or ""
        client = await self._ensure_client()
        start = time.perf_counter()
        attempt = 0
        while True:
            attempt += 1
            async with self._rate_limiter.for_host(host):
                try:
                    response = await client.request(
                        method,
                        url,
                        headers=request_headers,
                        timeout=timeout_s or self._config.timeout_s,
                    )
                except httpx.HTTPError as exc:
                    decision = self._retry.decide(attempt, None, exc)
                    if decision is RetryDecision.GIVE_UP:
                        raise NetworkError(
                            f"network error after {attempt} attempt(s): {exc}",
                            context={"url": url, "attempts": attempt},
                        ) from exc
                    await asyncio.sleep(self._retry.delay_for(attempt, retry_after_seconds(None)))
                    continue
                if response.status_code == 304:
                    # Conditional hit — body not re-downloaded.
                    return self._make_result(
                        url,
                        response,
                        start=start,
                        attempts=attempt,
                        from_cache=True,
                        body_none=body_none,
                    )
                decision = self._retry.decide(attempt, response, None)
                if decision is RetryDecision.SUCCESS:
                    return self._make_result(
                        url,
                        response,
                        start=start,
                        attempts=attempt,
                        from_cache=False,
                        body_none=body_none,
                    )
                if decision is RetryDecision.GIVE_UP:
                    if not raise_on_status:
                        return self._make_result(
                            url,
                            response,
                            start=start,
                            attempts=attempt,
                            from_cache=False,
                            body_none=body_none,
                        )
                    raise UpstreamError(
                        f"upstream {response.status_code} for {url}",
                        context={
                            "url": url,
                            "status": response.status_code,
                            "attempts": attempt,
                        },
                    )
                # RETRY
                self._rate_limiter.set_delay(
                    host, self._retry.delay_for(attempt, retry_after_seconds(response))
                )
                await asyncio.sleep(self._retry.delay_for(attempt, retry_after_seconds(response)))

    def _make_result(
        self,
        url: str,
        response: httpx.Response,
        *,
        start: float,
        attempts: int,
        from_cache: bool,
        body_none: bool = False,
    ) -> FetchResult:
        # httpx's `Response.content` is already decompressed when the
        # client sent `Accept-Encoding`. We only re-decode if the body
        # *still* looks compressed (fallback for transports that do not
        # auto-decode, e.g. respx returning a pre-encoded body).
        raw = response.content
        body: bytes | None = None if body_none else raw
        if not from_cache and body is not None:
            encoding = response.headers.get("content-encoding")
            if encoding and _looks_compressed(body):
                body = _decode_body(body, encoding)
        # Phase 29 B.2: only copy the headers the rest of the system
        # actually reads (``etag``, ``last-modified``, ``content-type``,
        # ``content-encoding``, ``retry-after``). A full copy used to
        # allocate a 30-40-entry dict per response even though only
        # the 4-5 above are ever consumed downstream. Callers that
        # need the full set can opt in via ``copy_full_headers=True``.
        return FetchResult(
            status=response.status_code,
            url=url,
            final_url=str(response.url),
            body=body,
            etag=response.headers.get("etag"),
            last_modified=response.headers.get("last-modified"),
            content_type=response.headers.get("content-type"),
            content_encoding=response.headers.get("content-encoding"),
            duration_ms=(time.perf_counter() - start) * 1000,
            from_cache=from_cache,
            attempts=attempts,
            bytes_downloaded=0 if body_none else len(raw),
            headers=_selective_headers(response),
        )

    def fetch_sync(self, url: str, *, headers: dict[str, str] | None = None) -> FetchResult:
        """Synchronous wrapper for callers that can't await (CLI)."""
        return asyncio.run(self.fetch(url, headers=headers))


def _looks_compressed(body: bytes) -> bool:
    """Heuristic: return True if ``body`` looks like it's still encoded.

    Used to decide whether to call :func:`_decode_body` on a body that
    the transport may or may not have already decoded. The two supported
    encodings are gzip (0x1f 0x8b) and brotli (no standard magic number,
    so we check that the bytes do not look like text/HTML).
    """
    if not body:
        return False
    if body[:2] == b"\x1f\x8b":
        return True
    # Brotli: heuristic — pure-text bodies start with ASCII printable
    # bytes. Anything with a NUL in the first 256 bytes is very unlikely
    # to be decoded text.
    return b"\x00" in body[:256] and not body[:1].isalpha()


def _decode_body(body: bytes, encoding: str | None) -> bytes:
    """Idempotently decompress ``body`` based on ``Content-Encoding``.

    httpx already decodes the body when ``Accept-Encoding`` is honoured,
    so the typical case is a no-op. This helper exists for synthetic
    tests (e.g. respx returning already-encoded payloads) and for
    users that wire their own transport.
    """
    if not encoding:
        return body
    enc = encoding.strip().lower()
    if enc == "gzip":
        return gzip.decompress(body)
    if enc in ("br", "brotli"):
        import brotli  # type: ignore[import-untyped]

        return brotli.decompress(body)  # type: ignore[no-any-return]
    if enc == "identity":
        return body
    return body


# Headers the rest of docscraper actually reads off ``FetchResult.headers``.
# We only copy these (Phase 29 B.2); the full dict is wasted memory in the
# common case (httpx responses carry 30+ headers).
_KNOWN_HEADERS: tuple[str, ...] = (
    "etag",
    "last-modified",
    "content-type",
    "content-encoding",
    "content-length",
    "retry-after",
    "cache-control",
    "date",
)


def _selective_headers(response: httpx.Response) -> dict[str, str]:
    """Return a small dict of headers that the rest of the system reads.

    ``httpx.Response.headers`` exposes the full set, but most callers
    only need a handful of canonical headers. Building a fresh dict of
    ~5 entries is much cheaper than copying the full ~30-entry header
    set on every fetch.
    """
    out: dict[str, str] = {}
    for name in _KNOWN_HEADERS:
        value = response.headers.get(name)
        if value is not None:
            out[name] = value
    return out


def content_hash(body: bytes | None) -> str | None:
    """Return the SHA-256 hex digest of ``body`` (or None if no body)."""
    if body is None:
        return None
    return hashlib.sha256(body).hexdigest()


def conditional_headers_for_page(page: Any) -> dict[str, str] | None:
    """Build conditional GET headers from a previously stored :class:`Page`.

    Returns ``None`` when no conditional headers can be constructed.
    """
    if page is None:
        return None
    headers: dict[str, str] = {}
    if getattr(page, "etag", None):
        headers["If-None-Match"] = page.etag
    last_modified = getattr(page, "last_modified", None)
    if last_modified is not None:
        # ``Page.last_modified`` is a datetime, but the fetch handler's
        # "previous row" shim passes the raw DB string (ISO-8601) and
        # legacy rows may hold the RFC 1123 header verbatim. Normalize
        # both to the HTTP-date form the header requires.
        parsed = parse_http_date(last_modified)
        if parsed is not None:
            headers["If-Modified-Since"] = parsed.strftime("%a, %d %b %Y %H:%M:%S GMT")
        else:
            headers["If-Modified-Since"] = str(last_modified)
    return headers or None


__all__ = [
    "FetchResult",
    "HttpClient",
    "content_hash",
    "conditional_headers_for_page",
]
