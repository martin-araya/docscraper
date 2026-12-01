"""API-doc extraction adapters (Phase 15).

Unlike the per-page ``YAMLAdapter``/``TrafilaturaAdapter`` that return
one :class:`~docscraper.extract.types.ExtractedPage` per URL, the
adapters in this package return **multiple API items per page**
(functions, classes, methods, trait impls).

The :class:`APIDocAdapter` protocol defines the contract. The
:func:`extract_items` coroutine returns a list of :class:`APIItem`
records. The CLI ``docscraper extract-api <tech>`` then materialises
each item as a separate Markdown file under
``out/{tech}/{version}/{module}/{item}/index.md`` and generates a
``{module}/index.md`` with the item list.

The four concrete adapters (rustdoc, javadoc, typedoc, sphinx) are
driven by CSS selectors taken from the ``adapter_config`` of the
site YAML; they share the same internal scaffolding (item iteration
+ ``<details>`` wrapping for trait impls).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any, Protocol, runtime_checkable

if TYPE_CHECKING:
    pass


@dataclass
class APIItem:
    """A single API-doc item (function, class, method, ...)."""

    name: str
    kind: str = "function"  # "function" | "class" | "method" | "trait" | ...
    signature: str = ""
    description: str = ""
    examples: list[str] = field(default_factory=list)
    trait_impls: list[str] = field(default_factory=list)
    module: str = ""


@runtime_checkable
class APIDocAdapter(Protocol):
    """Adapter that returns multiple items per page.

    Concrete adapters parse the typical HTML emitted by their source
    (``<section.method>`` for rustdoc, ``<dl.method-summary>`` for
    Javadoc, ...) using the selectors in
    :class:`docscraper.core.models.SiteConfig.adapter_config`.
    """

    name: str

    def extract_items(self, html: str, url: str) -> list[APIItem]: ...


def _select_all(parser: Any, selector: str) -> list[Any]:
    """Run ``parser.css(selector)`` and return a list (empty if the
    selector does not match anything).
    """
    try:
        return list(parser.css(selector))
    except Exception:  # pragma: no cover - defensive
        return []


def _text(el: Any) -> str:
    try:
        return (el.text() or "").strip()
    except Exception:  # pragma: no cover
        return ""


def _html(el: Any) -> str:
    try:
        return (el.html or "").strip()
    except Exception:  # pragma: no cover
        return ""


def wrap_impls_as_details(impls: list[str]) -> str:
    """Render the list of trait impl labels as a GFM ``<details>``.

    The Fase 10 converter preserves ``<details>`` blocks, so this
    works as a portable collapsed-trait-impls widget.
    """
    if not impls:
        return ""
    items = "\n".join(f"- {label}" for label in impls)
    return f"<details><summary>Trait impls</summary>\n\n{items}\n\n</details>"


def render_item_markdown(item: APIItem, *, include_details: bool = True) -> str:
    """Build the Markdown body for one :class:`APIItem`."""
    parts: list[str] = []
    if item.signature:
        parts.append(f"```{item.kind}\n{item.signature}\n```")
    if item.description:
        parts.append(item.description)
    if include_details and item.trait_impls:
        details = wrap_impls_as_details(item.trait_impls)
        if details:
            parts.append(details)
    if item.examples:
        parts.append("## Examples")
        for ex in item.examples:
            parts.append(f"```{item.kind}\n{ex}\n```")
    return "\n\n".join(parts).strip() + "\n"


__all__ = [
    "APIItem",
    "APIDocAdapter",
    "render_item_markdown",
    "wrap_impls_as_details",
]
