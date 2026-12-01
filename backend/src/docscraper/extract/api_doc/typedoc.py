"""TypeDoc API-doc adapter (Phase 15)."""

from __future__ import annotations

from urllib.parse import urlsplit

from docscraper.extract.api_doc.base import APIItem, _select_all, _text


class TypeDocAdapter:
    """Adapter for TypeDoc HTML output."""

    name = "typedoc"

    def __init__(
        self,
        item_selector: str = "section.tsd-member",
        name_selector: str = "h3.tsd-member-title",
        description_selector: str = "div.tsd-comment",
        **kwargs: str,
    ) -> None:
        self._item_selector = item_selector
        self._name_selector = name_selector
        self._description_selector = description_selector

    def extract_items(self, html: str, url: str) -> list[APIItem]:
        from selectolax.lexbor import LexborHTMLParser

        parser = LexborHTMLParser(html)
        module = _module_from_url(url)
        items: list[APIItem] = []
        for entry in _select_all(parser, self._item_selector):
            name_el = entry.css_first(self._name_selector)
            name = _text(name_el) if name_el is not None else ""
            if not name:
                continue
            desc_el = entry.css_first(self._description_selector)
            description = _text(desc_el) if desc_el is not None else ""
            items.append(
                APIItem(
                    name=name,
                    kind="function",
                    description=description,
                    module=module,
                )
            )
        return items


def _module_from_url(url: str) -> str:
    parts = urlsplit(url)
    path = parts.path.strip("/")
    if not path:
        return ""
    return path.split("/")[-1]


__all__ = ["TypeDocAdapter"]
