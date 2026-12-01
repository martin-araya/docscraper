"""Common interface for site adapters (Phase 9)."""

from __future__ import annotations

from typing import Any, Protocol, runtime_checkable

from docscraper.core.models import SiteConfig
from docscraper.extract.types import ExtractedPage
from docscraper.http.client import HttpClient


class AdapterError(Exception):
    """Raised by an adapter when extraction fails irrecoverably."""

    def __init__(self, message: str = "", *, context: dict[str, Any] | None = None) -> None:
        super().__init__(message)
        self.context: dict[str, Any] = context or {}


@runtime_checkable
class Adapter(Protocol):
    """Common interface for the per-site extractors.

    Implementations are expected to expose ``name`` and ``needs_js``
    as attributes (or properties). The protocol's runtime check uses
    ``hasattr`` semantics, so both work in practice.
    """

    name: str
    needs_js: bool

    async def discover(self, site: SiteConfig, http: HttpClient) -> list[str]: ...

    async def extract(self, html: str, url: str) -> ExtractedPage: ...

    async def breadcrumbs(self, html: str) -> list[str]: ...


__all__ = ["Adapter", "AdapterError"]
