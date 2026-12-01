"""Per-site content extraction (Phase 9).

Two adapters ship by default:

* :class:`~docscraper.extract.yaml_adapter.YAMLAdapter` — declarative,
  built from a :class:`SiteConfig` with a non-empty
  ``adapter_config``.
* :class:`~docscraper.extract.trafilatura_adapter.TrafilaturaAdapter` —
  fallback for sites without a specific configuration.

Use :func:`~docscraper.extract.registry.get_adapter_for` to pick the
right adapter for a site.
"""

from typing import Any

from docscraper.extract.base import Adapter, AdapterError
from docscraper.extract.common import (
    BREADCRUMB_SELECTORS,
    DEFAULT_CONTENT_SELECTOR,
    DEFAULT_REMOVE_SELECTORS,
)
from docscraper.extract.generic import GenericAdapter
from docscraper.extract.registry import get_adapter_for, list_registered, register
from docscraper.extract.trafilatura_adapter import TrafilaturaAdapter
from docscraper.extract.types import ExtractedPage
from docscraper.extract.yaml_adapter import YAMLAdapter

__all__ = [
    "Adapter",
    "AdapterError",
    "BREADCRUMB_SELECTORS",
    "DEFAULT_CONTENT_SELECTOR",
    "DEFAULT_REMOVE_SELECTORS",
    "ExtractedPage",
    "GenericAdapter",
    "TrafilaturaAdapter",
    "YAMLAdapter",
    "extract_url",
    "get_adapter_for",
    "list_registered",
    "register",
]


async def extract_url(adapter: Adapter, url: str, http: Any) -> ExtractedPage:
    """Convenience helper: fetch ``url`` via ``http`` and run ``adapter.extract``.

    Not part of the :class:`Adapter` Protocol — call this from the CLI
    or the worker (Phase 17) when you have an HTTP client handy.
    """
    resp = await http.fetch(url)
    if resp.status != 200 or resp.body is None:
        raise AdapterError(
            f"fetch returned status {resp.status} for {url}",
            context={"url": url, "status": resp.status},
        )
    return await adapter.extract(resp.body.decode("utf-8", errors="replace"), str(resp.url))
