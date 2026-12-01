"""API-doc extraction adapters (Phase 15)."""

from docscraper.extract.api_doc.base import (
    APIDocAdapter,
    APIItem,
    render_item_markdown,
    wrap_impls_as_details,
)
from docscraper.extract.api_doc.javadoc import JavadocAdapter
from docscraper.extract.api_doc.rustdoc import RustdocAdapter
from docscraper.extract.api_doc.sphinx import SphinxAdapter
from docscraper.extract.api_doc.typedoc import TypeDocAdapter

__all__ = [
    "APIItem",
    "APIDocAdapter",
    "RustdocAdapter",
    "JavadocAdapter",
    "TypeDocAdapter",
    "SphinxAdapter",
    "render_item_markdown",
    "wrap_impls_as_details",
]
