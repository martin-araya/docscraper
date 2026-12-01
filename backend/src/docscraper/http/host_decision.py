"""Per-host decision cache (Phase 29 B.5).

The :class:`HostDecisionCache` memoises the result of decisions that
recur for every page on the same host: whether the body looks like a
SPA shell that needs a render, the effective ``Content-Encoding``,
and similar. Without a cache, a 1 000-page crawl of ``example.com``
would call :class:`docscraper.render.detector.JsDetector.needs_render`
1 000 times even though the first 5 already established that the
host is static HTML.

The cache is:

* **Per-host** — keyed on the lowercased hostname extracted from the
  URL with :func:`urllib.parse.urlsplit`.
* **Bounded** — LRU eviction kicks in past ``max_entries`` (default
  256) so a crawler that visits many distinct hosts cannot leak
  memory.
* **TTL-bound** — entries expire after ``ttl_seconds`` (default 3 600
  seconds = 1 hour) so a long-running crawler that spans a content
  change can pick up the new behaviour. The TTL is checked lazily on
  read; the entry stays in the LRU until evicted, but a stale read
  re-runs the decision and replaces the entry.
* **Per-process** — there is no shared state between Robyn processes
  (consistent with the rest of the HTTP layer; state of business lives
  in SQLite per the AGENTS.md mandate).
"""

from __future__ import annotations

import threading
import time
from collections import OrderedDict
from collections.abc import Callable
from typing import Generic, TypeVar
from urllib.parse import urlsplit

_T = TypeVar("_T")


class HostDecisionCache(Generic[_T]):  # noqa: UP046
    """LRU + TTL cache for per-host decisions.

    Parameters
    ----------
    decision_fn:
        Callable that returns the decision for a (host, payload) pair
        on cache miss. The signature is ``(host: str, payload: bytes | str | None) -> _T``.
    max_entries:
        LRU capacity. Older entries are evicted past this size.
    ttl_seconds:
        Time-to-live for each entry, in seconds. ``0`` disables the TTL
        (entries live until evicted by LRU pressure).
    time_source:
        Callable returning the current monotonic time, in seconds. Test
        hook: tests inject a fake clock to verify expiry.
    """

    __slots__ = (
        "_decision_fn",
        "_entries",
        "_lock",
        "_max_entries",
        "_time_source",
        "_ttl_seconds",
    )

    def __init__(
        self,
        decision_fn: Callable[[str, bytes | str | None], _T],
        *,
        max_entries: int = 256,
        ttl_seconds: float = 3600.0,
        time_source: Callable[[], float] = time.monotonic,
    ) -> None:
        self._decision_fn = decision_fn
        self._max_entries = max(1, int(max_entries))
        self._ttl_seconds = max(0.0, float(ttl_seconds))
        self._time_source = time_source
        self._entries: OrderedDict[str, tuple[float, _T]] = OrderedDict()
        # The cache is consulted from both the asyncio fetch path and
        # the synchronous CLI path; a lock keeps the LRU mutation
        # consistent. Reads are O(1) and the critical section is tiny.
        self._lock = threading.Lock()

    def __len__(self) -> int:
        with self._lock:
            return len(self._entries)

    def get_or_compute(self, host: str, payload: bytes | str | None) -> _T:
        """Return the cached decision for ``host`` or compute and cache it.

        ``host`` is case-folded; the cache key is always the lowercased
        hostname so mixed-case URLs share the same entry.
        """
        key = host.lower()
        now = self._time_source()
        with self._lock:
            entry = self._entries.get(key)
            if entry is not None:
                expires_at, value = entry
                if self._ttl_seconds <= 0 or expires_at > now:
                    # LRU bump.
                    self._entries.move_to_end(key)
                    return value
                # TTL expired; drop and recompute below.
                del self._entries[key]
        value = self._decision_fn(key, payload)
        with self._lock:
            self._entries[key] = (now + self._ttl_seconds, value)
            self._entries.move_to_end(key)
            while len(self._entries) > self._max_entries:
                self._entries.popitem(last=False)
        return value

    def invalidate(self, host: str | None = None) -> None:
        """Drop one or all entries. Test helper; not used at runtime."""
        with self._lock:
            if host is None:
                self._entries.clear()
            else:
                self._entries.pop(host.lower(), None)


def host_from_url(url: str) -> str:
    """Return the lowercased hostname of ``url`` (or ``""`` if absent)."""
    return (urlsplit(url).hostname or "").lower()


__all__ = ["HostDecisionCache", "host_from_url"]
