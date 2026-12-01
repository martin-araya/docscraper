"""Rustdoc (docs.rs) API-doc adapter (Phase 15).

Parses the HTML emitted by ``rustdoc`` (the standard Rustdoc HTML
backend, hosted on docs.rs for crates). The default selectors cover
the typical structure of a module page:

* ``<section.method>`` for each item.
* ``<pre.rust-example>`` for the signature.
* ``<section.method > p`` for the description.
* ``<section.impl>`` for trait implementations.

The selectors are configurable per-site via
``SiteConfig.adapter_config``; defaults are applied if a key is
missing.
"""

from __future__ import annotations

from docscraper.extract.api_doc.base import (
    APIItem,
    _html,
    _select_all,
    _text,
    render_item_markdown,
)


class RustdocAdapter:
    """Adapter for ``rustdoc``-generated HTML (docs.rs)."""

    name = "rustdoc"

    def __init__(self, item_selector: str = "section.method", **kwargs: str) -> None:
        self._item_selector = item_selector
        # The signature lives in a ``<pre>`` block; we accept any
        # class that starts with a language token (rustdoc typically
        # uses ``rust rust-example`` or ``language-rust``). The
        # default selector targets rustdoc's convention.
        self._signature_selector = kwargs.get(
            "signature_selector",
            "pre.rust-example, pre.language-rust, pre[class*='rust ']",
        )
        self._description_selector = kwargs.get("description_selector", "section.method > p")
        self._impls_selector = kwargs.get("impls_selector", "section.impl")
        self._impls_label = kwargs.get("impls_label", "Trait impls")

    def extract_items(self, html: str, url: str) -> list[APIItem]:
        from selectolax.lexbor import LexborHTMLParser

        parser = LexborHTMLParser(html)
        module = _module_from_url(url)
        items: list[APIItem] = []
        for section in _select_all(parser, self._item_selector):
            heading = section.css_first("h2, h3")
            name = _text(heading) if heading is not None else ""
            if not name:
                continue
            signature = ""
            # Try the configured selector first, then fall back to the
            # first ``<pre>`` in the section.
            sig_el = section.css_first(self._signature_selector)
            if sig_el is None:
                sig_el = section.css_first("pre")
            if sig_el is not None:
                signature = _text(sig_el)
            description = ""
            desc_el = section.css_first(self._description_selector)
            if desc_el is not None:
                description = _text(desc_el)
            impls: list[str] = []
            for impl in _select_all(section, self._impls_selector):
                label = _text(impl.css_first(".impl-header, h3, h4")) or _html(impl)
                if label:
                    impls.append(label)
            items.append(
                APIItem(
                    name=name,
                    kind="function",
                    signature=signature,
                    description=description,
                    trait_impls=impls,
                    module=module,
                )
            )
        return items


def _module_from_url(url: str) -> str:
    from urllib.parse import urlsplit

    parts = urlsplit(url)
    path = parts.path.strip("/")
    if not path:
        return ""
    return path.split("/")[-1]


__all__ = ["RustdocAdapter", "render_item_markdown"]
