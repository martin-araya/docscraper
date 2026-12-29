"""DocC (Swift/Apple) documentation adapter.

DocC archives serve the documentation as a client-side application plus a
tree of JSON payloads under ``<version>/data/documentation/``. Every page
URL maps 1:1 to a JSON payload that already contains the article text, the
code declarations and the topic hierarchy, so the payload can be rendered
into HTML and handed to the regular ``extract -> convert`` pipeline without
launching a browser.

Public helpers
--------------
* :func:`docc_json_url_for` — map a page URL to its JSON payload URL.
* :func:`docc_json_to_html` — render a DocC payload as an HTML document.
* :func:`docc_child_urls` — list the child pages declared by a payload.
* :func:`docc_title` — human title of a payload.
"""

from __future__ import annotations

import html
from typing import Any
from urllib.parse import quote, unquote, urlsplit

DOCS_SEGMENT = "/documentation"

_SAFE_PATH_CHARS = "/:()_-.~'!*+,@$"


def docc_base_prefix(page_url: str) -> str | None:
    """Return the ``scheme://host/<version>`` prefix owning the DocC archive.

    ``https://docs.swift.org/latest/documentation/swift/array`` ->
    ``https://docs.swift.org/latest``.
    """
    parts = urlsplit(page_url)
    index = parts.path.find(DOCS_SEGMENT)
    if index < 0:
        return None
    prefix_path = parts.path[:index].rstrip("/")
    return f"{parts.scheme}://{parts.netloc}{prefix_path}"


def docc_json_url_for(page_url: str) -> str | None:
    """Map a DocC page URL to the URL of its JSON payload.

    ``https://docs.swift.org/latest/documentation`` ->
    ``https://docs.swift.org/latest/data/documentation.json`` and
    ``https://docs.swift.org/latest/documentation/swift/array`` ->
    ``https://docs.swift.org/latest/data/documentation/swift/array.json``.
    """
    base = docc_base_prefix(page_url)
    if base is None:
        return None
    path = urlsplit(page_url).path
    index = path.find(DOCS_SEGMENT)
    rest = unquote(path[index + len(DOCS_SEGMENT) :])
    if not rest.strip("/"):
        return f"{base}/data/documentation.json"
    quoted = quote(rest, safe=_SAFE_PATH_CHARS)
    return f"{base}/data/documentation{quoted}.json"


def docc_relative_path(page_url: str) -> str:
    """Return the page path relative to the DocC root (``""`` for the root)."""
    path = urlsplit(page_url).path
    index = path.find(DOCS_SEGMENT)
    if index < 0:
        return ""
    return unquote(path[index + len(DOCS_SEGMENT) :]).strip("/")


def docc_title(data: dict[str, Any]) -> str:
    """Return the human title of a DocC payload."""
    metadata = data.get("metadata") or {}
    title = metadata.get("title")
    if title:
        return str(title)
    hierarchy = data.get("hierarchy") or {}
    if hierarchy.get("title"):
        return str(hierarchy["title"])
    return "Documentation"


def _absolute(url: str, base: str | None) -> str:
    if not url:
        return ""
    if url.startswith("http://") or url.startswith("https://"):
        return url
    if not base:
        return url
    if url.startswith("/"):
        return f"{base}{url}"
    return f"{base}/{url}"


def _escape(value: Any) -> str:
    return html.escape(str(value if value is not None else ""), quote=True)


def docc_child_urls(data: dict[str, Any], page_url: str) -> list[str]:
    """Return the child page URLs declared by the topic sections of a payload."""
    base = docc_base_prefix(page_url)
    references = data.get("references") or {}
    children: list[str] = []
    seen: set[str] = set()
    for section in data.get("topicSections") or []:
        for identifier in section.get("identifiers") or []:
            reference = references.get(identifier) or {}
            url = reference.get("url")
            if not url:
                continue
            absolute = _absolute(str(url), base)
            if absolute and absolute not in seen:
                seen.add(absolute)
                children.append(absolute)
    return children


def _inline_html(items: Any, references: dict[str, Any], base: str | None) -> str:
    parts: list[str] = []
    for item in items or []:
        if not isinstance(item, dict):
            continue
        kind = item.get("type")
        if kind == "text":
            parts.append(_escape(item.get("text")))
        elif kind == "codeVoice":
            parts.append(f"<code>{_escape(item.get('code'))}</code>")
        elif kind == "emphasis":
            parts.append(f"<em>{_inline_html(item.get('inlineContent'), references, base)}</em>")
        elif kind == "strong":
            parts.append(
                f"<strong>{_inline_html(item.get('inlineContent'), references, base)}</strong>"
            )
        elif kind == "inlineHead":
            parts.append(f"<strong>{_escape(item.get('text'))}</strong>")
        elif kind == "reference":
            identifier = item.get("identifier")
            reference = references.get(str(identifier)) if identifier else None
            reference = reference or {}
            url = reference.get("url")
            label = reference.get("title") or item.get("text") or ""
            if url:
                parts.append(f'<a href="{_escape(_absolute(str(url), base))}">{_escape(label)}</a>')
            else:
                parts.append(_escape(label))
        elif kind == "image":
            source = item.get("source") or ""
            alt = item.get("alt") or ""
            parts.append(
                f'<img src="{_escape(_absolute(str(source), base))}" alt="{_escape(alt)}">'
            )
        elif kind == "newTerm":
            parts.append(f"<em>{_escape(item.get('inlineContent') or item.get('text'))}</em>")
        else:
            parts.append(_escape(item.get("text") or item.get("code") or ""))
    return "".join(parts)


def _table_html(block: dict[str, Any], references: dict[str, Any], base: str | None) -> str:
    rows: list[str] = []
    header_kind = block.get("header")
    body = block.get("rows") or []
    if header_kind == "row" and body:
        head_cells = "".join(f"<th>{_cell_html(cell, references, base)}</th>" for cell in body[0])
        rows.append(f"<thead><tr>{head_cells}</tr></thead>")
        body = body[1:]
    for row in body:
        cells = "".join(f"<td>{_cell_html(cell, references, base)}</td>" for cell in row)
        rows.append(f"<tr>{cells}</tr>")
    return f"<table>{''.join(rows)}</table>"


def _cell_html(cell: Any, references: dict[str, Any], base: str | None) -> str:
    if isinstance(cell, list):
        return _blocks_html(cell, references, base)
    if isinstance(cell, dict):
        if "inlineContent" in cell:
            return _inline_html(cell.get("inlineContent"), references, base)
        return _blocks_html([cell], references, base)
    return _escape(cell)


def _blocks_html(blocks: Any, references: dict[str, Any], base: str | None) -> str:
    out: list[str] = []
    for block in blocks or []:
        if not isinstance(block, dict):
            continue
        kind = block.get("type")
        if kind == "paragraph":
            out.append(f"<p>{_inline_html(block.get('inlineContent'), references, base)}</p>")
        elif kind == "heading":
            try:
                level = int(block.get("level") or 2)
            except (TypeError, ValueError):
                level = 2
            level = max(2, min(level, 6))
            out.append(f"<h{level}>{_escape(block.get('text'))}</h{level}>")
        elif kind == "codeListing":
            language = block.get("syntax") or "swift"
            code = "\n".join(block.get("code") or [])
            out.append(
                f'<pre><code class="language-{_escape(language)}">{_escape(code)}</code></pre>'
            )
        elif kind in ("unorderedList", "orderedList"):
            tag = "ul" if kind == "unorderedList" else "ol"
            items = []
            for item in block.get("items") or []:
                content = item.get("content") if isinstance(item, dict) else None
                if content:
                    items.append(f"<li>{_blocks_html(content, references, base)}</li>")
                else:
                    items.append(
                        f"<li>{_inline_html(item.get('inlineContent'), references, base)}</li>"
                    )
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
        elif kind == "aside":
            style = _escape(block.get("style") or "note")
            inner = _blocks_html(block.get("content"), references, base)
            out.append(f'<div class="docc-aside docc-aside-{style}">{inner}</div>')
        elif kind == "table":
            out.append(_table_html(block, references, base))
        elif kind == "blockQuote":
            inner = _blocks_html(block.get("content"), references, base)
            out.append(f"<blockquote>{inner}</blockquote>")
        elif kind == "image":
            source = block.get("source") or ""
            alt = block.get("alt") or ""
            out.append(f'<img src="{_escape(_absolute(str(source), base))}" alt="{_escape(alt)}">')
        elif kind == "termList":
            items = []
            for item in block.get("items") or []:
                term = _inline_html(item.get("term", {}).get("inlineContent"), references, base)
                definition = _blocks_html(item.get("definition") or [], references, base)
                items.append(f"<dt>{term}</dt><dd>{definition}</dd>")
            out.append(f"<dl>{''.join(items)}</dl>")
        elif kind == "codeVoice":
            out.append(f"<p><code>{_escape(block.get('code'))}</code></p>")
        elif kind in ("tableOfContents", "topicList"):
            continue
        else:
            inline = _inline_html(block.get("inlineContent"), references, base)
            if inline:
                out.append(f"<p>{inline}</p>")
    return "\n".join(out)


def _declaration_html(declaration: dict[str, Any]) -> str:
    """Render one declaration entry as a fenced code block.

    DocC publishes declarations either as a token stream (``tokens``) or as
    an embedded code listing (``declarations`` with a ``codeListing``).
    """
    languages = declaration.get("languages") or []
    default_language = languages[0] if languages else "swift"

    code_listing: dict[str, Any] | None = None
    for block in declaration.get("declarations", []) or []:
        if isinstance(block, dict) and block.get("kind") == "codeListing":
            code_listing = block
            break
    if code_listing is not None:
        language = code_listing.get("language") or default_language
        code = "\n".join(code_listing.get("code") or [])
        return f'<pre><code class="language-{_escape(language)}">{_escape(code)}</code></pre>'

    tokens = declaration.get("tokens") or []
    if tokens:
        language = default_language
        code = "".join(str(token.get("text", "")) for token in tokens if isinstance(token, dict))
        return f'<pre><code class="language-{_escape(language)}">{_escape(code)}</code></pre>'
    return ""


def _parameters_html(parameters: Any, references: dict[str, Any], base: str | None) -> str:
    items: list[str] = []
    for parameter in parameters or []:
        if not isinstance(parameter, dict):
            continue
        name = _escape(parameter.get("name"))
        type_text = _escape(parameter.get("type"))
        content = parameter.get("content")
        if isinstance(content, list):
            description = _blocks_html(content, references, base)
        else:
            description = _inline_html(parameter.get("discussion"), references, base)
        head = name if not type_text else f"{name}: {type_text}"
        items.append(f"<dt>{head}</dt><dd>{description}</dd>")
    if not items:
        return ""
    return "<h2>Parameters</h2>\n<dl>" + "".join(items) + "</dl>"


def _mentions_html(section: dict[str, Any], references: dict[str, Any], base: str | None) -> str:
    items: list[str] = []
    for mention in section.get("mentions") or []:
        if isinstance(mention, str):
            reference = references.get(mention) or {}
            url = reference.get("url")
            label = reference.get("title") or mention
            if url:
                items.append(
                    f'<li><a href="{_escape(_absolute(str(url), base))}">{_escape(label)}</a></li>'
                )
            else:
                items.append(f"<li>{_escape(label)}</li>")
            continue
        if not isinstance(mention, dict):
            continue
        name = _escape(mention.get("name"))
        discussion = _inline_html(mention.get("discussion"), references, base)
        items.append(f"<dt>{name}</dt><dd>{discussion}</dd>")
    if not items:
        return ""
    if any(item.startswith("<li>") for item in items):
        return "<h2>Requirements</h2>\n<ul>" + "".join(items) + "</ul>"
    return "<h2>Requirements</h2>\n<dl>" + "".join(items) + "</dl>"


def _relationships_html(data: dict[str, Any], base: str | None) -> str:
    references = data.get("references") or {}
    chunks: list[str] = []
    for section in data.get("relationshipsSections") or []:
        title = section.get("title") or "Relationships"
        identifiers: list[Any] = list(section.get("identifiers") or [])
        for group in section.get("groups") or []:
            identifiers.extend(group.get("identifiers") or [])
        links: list[str] = []
        for identifier in identifiers:
            reference = references.get(str(identifier)) or {}
            url = reference.get("url")
            label = reference.get("title") or str(identifier)
            if url:
                links.append(f'<a href="{_escape(_absolute(str(url), base))}">{_escape(label)}</a>')
        if links:
            chunks.append(f"<h2>{_escape(title)}</h2>\n<p>{' · '.join(links)}</p>")
    return "\n".join(chunks)


def _see_also_html(data: dict[str, Any], base: str | None) -> str:
    references = data.get("references") or {}
    chunks: list[str] = []
    for section in data.get("seeAlsoSections") or []:
        title = section.get("title") or "See Also"
        links: list[str] = []
        for identifier in section.get("identifiers") or []:
            reference = references.get(identifier) or {}
            url = reference.get("url")
            label = reference.get("title") or identifier
            if url:
                links.append(f'<a href="{_escape(_absolute(str(url), base))}">{_escape(label)}</a>')
        if links:
            chunks.append(
                f"<h2>{_escape(title)}</h2>\n<ul>"
                + "".join(f"<li>{link}</li>" for link in links)
                + "</ul>"
            )
    return "\n".join(chunks)


def docc_json_to_html(data: dict[str, Any], *, page_url: str) -> str:
    """Render a DocC payload as a full HTML document with the content in ``<main>``."""
    references = data.get("references") or {}
    base = docc_base_prefix(page_url)
    title = docc_title(data)

    body: list[str] = [f"<h1>{_escape(title)}</h1>"]
    abstract = _inline_html(data.get("abstract"), references, base)
    if abstract:
        body.append(f"<p>{abstract}</p>")

    for section in data.get("primaryContentSections") or []:
        kind = section.get("kind")
        if kind == "declarations":
            for declaration in section.get("declarations") or []:
                if not isinstance(declaration, dict):
                    continue
                rendered = _declaration_html(declaration)
                if rendered:
                    body.append(rendered)
        elif kind == "content":
            rendered = _blocks_html(section.get("content"), references, base)
            if rendered:
                body.append(rendered)
        elif kind == "parameters":
            rendered = _parameters_html(section.get("parameters"), references, base)
            if rendered:
                body.append(rendered)
        elif kind == "mentions":
            rendered = _mentions_html(section, references, base)
            if rendered:
                body.append(rendered)

    relationships = _relationships_html(data, base)
    if relationships:
        body.append(relationships)

    see_also = _see_also_html(data, base)
    if see_also:
        body.append(see_also)

    return (
        '<!doctype html>\n<html lang="en">\n<head>\n'
        f'<meta charset="utf-8">\n<title>{_escape(title)}</title>\n'
        "</head>\n<body>\n<main>\n" + "\n".join(body) + "\n</main>\n</body>\n</html>\n"
    )


__all__ = [
    "docc_base_prefix",
    "docc_child_urls",
    "docc_json_to_html",
    "docc_json_url_for",
    "docc_relative_path",
    "docc_title",
]
