"""Thin wrapper over :mod:`notion_client` (Fase 33).

Responsibilities:

1. **Auth & headers.** Build a single :class:`notion_client.Client` per
   process with the configured token, API version, and retry options.
2. **Concurrency cap.** A per-process
   :class:`RateLimitedSemaphore` of size ``notion_concurrent_requests``
   keeps the in-flight request count within Notion's documented
   ~3 req/s rate limit. Workers call :meth:`acquire`/``release`` via a
   context manager.
3. **Error mapping.** Translate :class:`notion_client.APIResponseError`
   into :class:`NotionAPIError` with a stable ``code`` (one of the
   values in :class:`docscraper.core.errors.NotionError.code`).
4. **Async support.** :class:`NotionClientWrapper` is sync; an
   ``AsyncNotionClientWrapper`` (TODO Fase 35) would do the same with
   :class:`notion_client.AsyncClient`. The Fase 33 worker uses the
   sync version (the worker process already owns the event loop only
   for network I/O; the export itself is one process, one client).

Notion-client 3.x exposes a single ``Client.request()`` method;
we wrap that to give the rest of the package a typed surface.
"""

from __future__ import annotations

import contextlib
import threading
import time
from collections.abc import Iterator
from contextlib import contextmanager
from typing import Any

from notion_client import APIResponseError, Client, RetryOptions

from docscraper.core.config import Settings


class NotionAPIError(Exception):
    """A normalised Notion API error."""

    def __init__(
        self,
        message: str,
        *,
        status: int = 502,
        code: str = "notion",
        retryable: bool = False,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status = status
        self.code = code
        self.retryable = retryable

    def __repr__(self) -> str:  # pragma: no cover - debug helper
        return f"NotionAPIError(code={self.code!r}, status={self.status}, message={self.message!r})"


class RateLimitedSemaphore:
    """A counting semaphore that honours an optional inter-acquire gap.

    Notion's documented limit is ~3 req/s. We expose a simple counter
    (``_slots``) that the caller decrements before a request and
    increments after; when the counter is exhausted the caller blocks
    until a slot frees. Optional ``min_interval_s`` enforces a minimum
    gap between the last release and the next acquire, smoothing
    bursts.

    The semaphore is **per-process**: a multi-process deployment
    effectively multiplies the cap by the process count. The real
    defense-in-depth lives in the reverse proxy (Fase 36).
    """

    def __init__(self, slots: int, *, min_interval_s: float = 0.0) -> None:
        self._slots = max(1, int(slots))
        self._cond = threading.Condition()
        self._available = self._slots
        self._min_interval = max(0.0, float(min_interval_s))
        self._last_release = 0.0

    @property
    def capacity(self) -> int:
        return self._slots

    def acquire(self, timeout: float | None = None) -> bool:
        with self._cond:
            if self._min_interval > 0 and self._last_release > 0:
                deadline = self._last_release + self._min_interval
                while self._available < self._slots and time.monotonic() < deadline:
                    remaining = deadline - time.monotonic()
                    self._cond.wait(timeout=max(0.0, remaining))
                if self._available < self._slots and time.monotonic() < deadline:
                    # Wait for the next release.
                    self._cond.wait(timeout=deadline - time.monotonic())
            while self._available <= 0:
                if timeout is None:
                    self._cond.wait()
                else:
                    self._cond.wait(timeout=timeout)
                    if self._available <= 0:
                        return False
            self._available -= 1
            return True

    def release(self) -> None:
        with self._cond:
            self._available += 1
            self._last_release = time.monotonic()
            self._cond.notify_all()


class NotionClientWrapper:
    """A thin, typed wrapper around :class:`notion_client.Client`."""

    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        retry = RetryOptions(
            max_retries=settings.notion_retry_max,
            initial_retry_delay_ms=settings.notion_retry_initial_delay_ms,
            max_retry_delay_ms=settings.notion_retry_max_delay_ms,
        )
        # notion-client 3.x accepts ``options`` (a dict-like) for
        # ``auth``, ``notion_version``, ``retry``, etc.
        self._client = Client(
            options={
                "auth": settings.notion_token,
                "notion_version": settings.notion_api_version,
                "retry": retry,
                "timeout_ms": 60_000,
            }
        )
        # 3 req/s → at least 1/3 s gap; default 3 slots and 0.0s gap
        # (notion-client already throttles retries).
        self._semaphore = RateLimitedSemaphore(
            max(1, settings.notion_concurrent_requests),
        )

    @property
    def settings(self) -> Settings:
        return self._settings

    @property
    def semaphore(self) -> RateLimitedSemaphore:
        return self._semaphore

    def close(self) -> None:
        """Close the underlying SDK client (best-effort)."""
        with contextlib.suppress(Exception):  # pragma: no cover - defensive
            self._client.close()

    @contextmanager
    def _throttle(self) -> Iterator[None]:
        self._semaphore.acquire()
        try:
            yield
        finally:
            self._semaphore.release()

    def request(
        self,
        path: str,
        *,
        method: str = "GET",
        body: dict[str, Any] | None = None,
        query: dict[str, Any] | None = None,
    ) -> Any:
        """Send a request to the Notion API and return the parsed body.

        Translates :class:`notion_client.APIResponseError` into
        :class:`NotionAPIError` with a stable ``code`` so the rest of
        the package does not depend on the SDK's exception class.
        """
        if not self._settings.notion_token:
            raise NotionAPIError(
                "DOCSCRAPER_NOTION_TOKEN is not set",
                status=500,
                code="config",
                retryable=False,
            )
        with self._throttle():
            try:
                response = self._client.request(
                    path=path,
                    method=method,
                    body=body,
                    query=query,
                )
            except APIResponseError as exc:
                raise _translate_error(exc) from exc
            except Exception as exc:  # pragma: no cover - network layer
                raise NotionAPIError(
                    f"notion request failed: {exc}",
                    status=502,
                    code="network",
                    retryable=True,
                ) from exc
        return response

    # ---- Typed helpers -------------------------------------------------

    def create_page(
        self,
        *,
        parent_id: str,
        title: str,
        markdown: str,
        properties: dict[str, Any] | None = None,
        icon: dict[str, Any] | None = None,
    ) -> str:
        """Create a Notion page under ``parent_id`` from a Markdown body.

        Returns the new page's Notion id. Uses the ``markdown`` body
        parameter with ``markdown_version: "v2"`` (Notion-flavored
        Markdown).
        """
        body: dict[str, Any] = {
            "parent": {"type": "page_id", "page_id": parent_id},
            "properties": {
                "title": [{"type": "text", "text": {"content": title}}],
            },
            "markdown": markdown,
            "markdown_version": "v2",
        }
        if properties:
            body["properties"].update(properties)
        if icon is not None:
            body["icon"] = icon
        response = self.request("pages", method="POST", body=body)
        return str(response["id"])

    def archive_page(self, page_id: str) -> None:
        """Archive (i.e. trash) a Notion page."""
        self.request(f"pages/{page_id}", method="PATCH", body={"archived": True})

    def get_page(self, page_id: str) -> dict[str, Any]:
        """Fetch a Notion page by id (raises :class:`NotionAPIError`)."""
        result = self.request(f"pages/{page_id}")
        return dict(result) if result is not None else {}

    def append_children(self, page_id: str, children: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """Append block children to a Notion page.

        ``children`` is sent as-is; the caller is responsible for
        chunking to ``notion_max_blocks_per_request`` blocks per
        request. Returns the list of created block objects.
        """
        if not children:
            return []
        body = {"children": children}
        response = self.request(f"blocks/{page_id}/children", method="PATCH", body=body)
        return list(response.get("results", []))

    def get_async_task(self, task_id: str) -> dict[str, Any]:
        """Poll an async page-creation task (Fase 33 optional path)."""
        result = self.request(f"async_tasks/{task_id}")
        return dict(result) if result is not None else {}


def _translate_error(exc: APIResponseError) -> NotionAPIError:
    """Translate a :class:`notion_client.APIResponseError`."""
    status = int(getattr(exc, "status", 0) or 0)
    raw_code = getattr(exc, "code", "unknown") or "unknown"
    # ``notion_client`` 3.x returns the code as an ``APIErrorCode`` enum
    # whose ``.value`` is the snake_case string we want to expose.
    code = str(raw_code.value) if hasattr(raw_code, "value") else str(raw_code)
    message = str(getattr(exc, "message", str(exc)) or str(exc))
    retryable = status in (408, 425, 429, 500, 502, 503, 504, 529)
    return NotionAPIError(
        f"notion API error: {message}",
        status=502 if status == 0 else status,
        code=code,
        retryable=retryable,
    )


__all__ = [
    "NotionAPIError",
    "NotionClientWrapper",
    "RateLimitedSemaphore",
]
