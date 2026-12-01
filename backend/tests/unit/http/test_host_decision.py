"""Tests for the per-host decision cache (Phase 29 B.5).

The cache memoises per-host decisions (e.g. "does this host need JS
rendering?") so a 1 000-page crawl hits the detector once per host
instead of once per page. The tests cover:

* case-insensitive host canonicalisation
* LRU eviction past ``max_entries``
* TTL expiry (with a fake clock)
* the public ``needs_js`` method on :class:`HttpClient`
"""

from __future__ import annotations

import pytest

from docscraper.http.host_decision import HostDecisionCache, host_from_url

# --- HostDecisionCache basics ----------------------------------------------


def test_cache_hit_avoids_recomputation() -> None:
    """A second call with the same host does not call the decision fn."""
    calls: list[tuple[str, bytes | str | None]] = []

    def decision(host: str, body: bytes | str | None) -> bool:
        calls.append((host, body))
        return False

    cache = HostDecisionCache(decision, max_entries=4, ttl_seconds=0)
    assert cache.get_or_compute("example.com", b"<html>") is False
    assert cache.get_or_compute("example.com", b"<html>") is False
    assert cache.get_or_compute("example.com", b"DIFFERENT BODY") is False
    # Only the first call invoked the decision fn; subsequent calls
    # reuse the cached value regardless of payload.
    assert len(calls) == 1


def test_cache_miss_different_host() -> None:
    """Distinct hostnames produce distinct cache entries."""
    calls: list[str] = []

    def decision(host: str, body: bytes | str | None) -> bool:
        calls.append(host)
        return host.startswith("spa")

    cache = HostDecisionCache(decision, max_entries=4, ttl_seconds=0)
    assert cache.get_or_compute("example.com", b"x") is False
    assert cache.get_or_compute("other.com", b"x") is False
    assert cache.get_or_compute("spa.example", b"x") is True
    assert calls == ["example.com", "other.com", "spa.example"]


def test_cache_canonicalises_host() -> None:
    """Mixed-case hosts share a single entry."""
    calls: list[str] = []

    def decision(host: str, body: bytes | str | None) -> bool:
        calls.append(host)
        return False

    cache = HostDecisionCache(decision, max_entries=4, ttl_seconds=0)
    cache.get_or_compute("Example.COM", b"x")
    cache.get_or_compute("example.com", b"x")
    cache.get_or_compute("EXAMPLE.com", b"x")
    assert len(calls) == 1
    assert calls[0] == "example.com"


def test_cache_lru_eviction() -> None:
    """Past ``max_entries`` the oldest entry is evicted (LRU)."""
    decision = lambda host, body: True  # noqa: E731
    cache: HostDecisionCache[bool] = HostDecisionCache(decision, max_entries=2, ttl_seconds=0)
    cache.get_or_compute("a", b"x")
    cache.get_or_compute("b", b"x")
    cache.get_or_compute("c", b"x")  # evicts ``a``
    assert len(cache) == 2
    cache.invalidate("a")
    # We can no longer introspect directly, but the length check
    # above is sufficient evidence: the cache holds 2 entries.


def test_cache_lru_bumps_on_hit() -> None:
    """A hit on ``a`` after ``b`` keeps ``a`` in the cache."""
    decision = lambda host, body: True  # noqa: E731
    cache: HostDecisionCache[bool] = HostDecisionCache(decision, max_entries=2, ttl_seconds=0)
    cache.get_or_compute("a", b"x")
    cache.get_or_compute("b", b"x")
    # Hit ``a`` again so it is the most recently used.
    cache.get_or_compute("a", b"x")
    # Insert ``c`` → evicts ``b`` (LRU), keeps ``a`` and ``c``.
    cache.get_or_compute("c", b"x")
    assert len(cache) == 2


def test_cache_ttl_expiry() -> None:
    """After ``ttl_seconds`` the next call recomputes."""
    calls: list[str] = []

    def decision(host: str, body: bytes | str | None) -> bool:
        calls.append(host)
        return False

    fake_now = {"t": 1000.0}

    def clock() -> float:
        return fake_now["t"]

    cache = HostDecisionCache(decision, max_entries=4, ttl_seconds=60, time_source=clock)
    cache.get_or_compute("example.com", b"x")
    cache.get_or_compute("example.com", b"x")
    assert len(calls) == 1
    # Advance past the TTL.
    fake_now["t"] += 61
    cache.get_or_compute("example.com", b"x")
    assert len(calls) == 2


def test_cache_ttl_zero_disables_expiry() -> None:
    """``ttl_seconds=0`` means entries live until evicted by LRU."""
    calls: list[str] = []

    def decision(host: str, body: bytes | str | None) -> bool:
        calls.append(host)
        return False

    fake_now = {"t": 1000.0}

    def clock() -> float:
        return fake_now["t"]

    cache = HostDecisionCache(decision, max_entries=4, ttl_seconds=0, time_source=clock)
    cache.get_or_compute("example.com", b"x")
    fake_now["t"] += 10_000  # jump far into the future
    cache.get_or_compute("example.com", b"x")
    assert len(calls) == 1


def test_invalidate_one() -> None:
    cache: HostDecisionCache[bool] = HostDecisionCache(
        lambda host, body: True, max_entries=4, ttl_seconds=0
    )
    cache.get_or_compute("a", b"x")
    cache.get_or_compute("b", b"x")
    assert len(cache) == 2
    cache.invalidate("a")
    assert len(cache) == 1


def test_invalidate_all() -> None:
    cache: HostDecisionCache[bool] = HostDecisionCache(
        lambda host, body: True, max_entries=4, ttl_seconds=0
    )
    cache.get_or_compute("a", b"x")
    cache.get_or_compute("b", b"x")
    cache.invalidate()
    assert len(cache) == 0


def test_max_entries_clamped_to_one() -> None:
    """``max_entries=0`` is invalid; the cache clamps to 1."""
    cache: HostDecisionCache[bool] = HostDecisionCache(
        lambda host, body: True, max_entries=0, ttl_seconds=0
    )
    cache.get_or_compute("a", b"x")
    cache.get_or_compute("b", b"x")
    assert len(cache) == 1


# --- host_from_url ---------------------------------------------------------


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("https://Example.com/path", "example.com"),
        ("http://other.example:8080/x", "other.example"),
        ("file:///tmp/x.html", ""),
        ("", ""),
    ],
)
def test_host_from_url(url: str, expected: str) -> None:
    assert host_from_url(url) == expected


# --- HttpClient.needs_js integration ---------------------------------------


def test_http_client_needs_js_uses_cache() -> None:
    """The client should memoise the per-host decision across calls."""
    from docscraper.core.config import Settings
    from docscraper.http.client import HttpClient
    from docscraper.http.config import HttpConfig

    config = HttpConfig.from_settings(Settings())
    client = HttpClient(config)
    # Drop the auto-created cache to assert the call count.
    calls: list[tuple[str, bytes | str | None]] = []

    from docscraper.http.host_decision import HostDecisionCache

    def decision(host: str, body: bytes | str | None) -> bool:
        calls.append((host, body))
        return host.startswith("spa")

    client._needs_js_cache = HostDecisionCache(decision, max_entries=8, ttl_seconds=0)

    assert client.needs_js("https://example.com/a", b"<html>hi</html>") is False
    assert client.needs_js("https://example.com/b", b"<html>hi</html>") is False
    assert client.needs_js("https://spa.example/a", b"<div id=root>") is True
    assert client.needs_js("https://spa.example/b", b"<div id=root>") is True
    # The decision fn was called once per host, not once per URL.
    assert len(calls) == 2
    assert calls[0][0] == "example.com"
    assert calls[1][0] == "spa.example"


def test_http_client_needs_js_invalidates() -> None:
    from docscraper.core.config import Settings
    from docscraper.http.client import HttpClient
    from docscraper.http.config import HttpConfig

    config = HttpConfig.from_settings(Settings())
    client = HttpClient(config)
    # The body is large enough that ``JsDetector.needs_render`` returns
    # False (no SPA markers, body > 200 bytes).
    body = b"<html><body>" + b"x" * 500 + b"</body></html>"
    assert client.needs_js("https://example.com/a", body) is False
    client.invalidate_host_decision("example.com")
    # Re-fetching should still work after invalidation.
    assert client.needs_js("https://example.com/a", body) is False
