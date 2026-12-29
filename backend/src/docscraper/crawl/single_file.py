"""Join the pages of a site into one Markdown document.

The pages were written to be read on their own: each has its own ``#``
title, its own anchors and links relative to its address. In a single file
the titles go down one level, every page gets a prefix for its anchors
(``p3``, ``p3-setup``) and links point to the page inside the file or, when
it is not there, to its full address on the web.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Callable, Iterator, Sequence
from dataclasses import dataclass
from datetime import date
from urllib.parse import unquote, urldefrag, urljoin, urlsplit

_MAX_NAME = 100
_MAX_TITLE = 120

_FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
_HEADING = re.compile(r"^(#{1,6})(?=\s)")
_ANCHOR = re.compile(r'<a (?:id|name)="([^"]*)"\s*>\s*</a>')
_IMAGE = re.compile(r"!\[([^\]]*)\]\([^)]*\)")
# The "¶" that documentation sites put next to every heading.
_PERMALINK = re.compile(r"\[[¶#§🔗\s]*\]\(#[^)]*\)")
# Icons with a link and no text.
_EMPTY_LINK = re.compile(r"(?<!!)\[\s*\]\([^()\s]*\)")
_FRONT_MATTER = re.compile(r"\A---\n(?:[\w-]+:.*\n)+---\n")
_LINK_TEXT = re.compile(r"\[([^\]]*)\]\([^)]*\)")
# Code spans first, so that whatever they contain is left alone.
_REWRITABLE = re.compile(
    r"(?P<code>(?P<ticks>`+)(?!`).*?(?<!`)(?P=ticks)(?!`))"
    r"|(?P<open>\]\()(?P<target><[^>\n]*>|[^\s()<]*(?:\([^\s()]*\)[^\s()]*)*)"
    r'|(?P<anchor><a (?:id|name)=")(?P<id>[^"]*)(?=")'
)


@dataclass(frozen=True)
class ScannedPage:
    """One page as Markdown."""

    url: str
    title: str | None
    markdown: str
    base_url: str = ""
    """Address after redirects; relative links start from it."""
    aliases: tuple[str, ...] = ()
    """Addresses of pages with the same content."""


def page_key(url: str) -> str:
    """Identify a page: ``http``/``www``/final slash/``index.html`` are noise."""
    parts = urlsplit(url)
    path = re.sub(r"/index\.html?$", "/", parts.path).rstrip("/")
    query = f"?{parts.query}" if parts.query else ""
    return parts.netloc.lower().removeprefix("www.") + path + query


def single_file_name(url: str, *, only_page: bool = False) -> str:
    """File name (without ``.md``) for the scan of ``url``.

    It keeps the whole host, so two sites never share a file.
    """
    name = re.sub(r"[^\w.-]+", "-", unquote(page_key(url))).strip("-")[:_MAX_NAME]
    return f"{name}-pagina" if only_page else name


def _outside_code(markdown: str) -> Iterator[tuple[str, bool]]:
    """Yield ``(line, is_text)``; lines of fenced code are not text."""
    fence = ""
    for line in markdown.splitlines():
        match = _FENCE.match(line)
        if fence:
            yield line, False
            if match and match[1].startswith(fence) and not line.strip(" `~"):
                fence = ""
        elif match:
            fence = match[1]
            yield line, False
        else:
            yield line, True


def _tidy(markdown: str) -> list[tuple[str, bool]]:
    """Lines of a page, without metadata, permalinks or runs of blanks."""
    lines: list[tuple[str, bool]] = []
    for line, is_text in _outside_code(_FRONT_MATTER.sub("", markdown.strip() + "\n")):
        if is_text:
            line = _EMPTY_LINK.sub("", line)
            line = "" if not line.strip() else line
            if _HEADING.match(line):
                line = _PERMALINK.sub("", line)
            after_blank = not lines or not lines[-1][0]
            if not line and after_blank:
                continue
            if line == "---" and not after_blank:
                lines.append(("", True))  # or it would turn the text above into a heading
        lines.append((line, is_text))
    return lines


def _plain(heading: str) -> str:
    """Text of a heading, without anchors, links or images."""
    text = _ANCHOR.sub("", heading.lstrip("#")).replace("¶", "")
    text = _LINK_TEXT.sub(r"\1", _IMAGE.sub("", text))
    return " ".join(text.replace("\\[", "[").replace("\\]", "]").split())


def _escaped(title: str) -> str:
    if len(title) > _MAX_TITLE:
        title = title[: _MAX_TITLE - 3].rstrip() + "..."
    return title.replace("[", "\\[").replace("]", "\\]")


@dataclass
class _Section:
    page: ScannedPage
    anchor: str
    title: str
    heading: str
    lines: list[tuple[str, bool]]
    ids: set[str]


def _sections(pages: Sequence[ScannedPage]) -> list[_Section]:
    sections: list[_Section] = []
    for number, page in enumerate(pages, start=1):
        lines = _tidy(page.markdown)
        found = next(
            (
                index
                for index, (line, is_text) in enumerate(lines)
                if is_text and line.startswith("# ") and _plain(line)
            ),
            None,
        )
        heading = lines.pop(found)[0] if found is not None else ""
        ids = {anchor for line, is_text in lines if is_text for anchor in _ANCHOR.findall(line)}
        ids.update(_ANCHOR.findall(heading))
        title = _plain(heading) or _plain(page.title or "") or urlsplit(page.url).path
        sections.append(_Section(page, f"p{number}", title, heading, lines, ids))

    # A heading repeated on every page is the site's name, not a title.
    repeated = Counter(section.title for section in sections)
    for section in sections:
        own = _plain(section.page.title or "")
        if repeated[section.title] > max(2, len(sections) // 2) and own:
            section.title = own
            section.heading = ""
    return sections


def _index(sections: Sequence[_Section]) -> list[str]:
    repeated = Counter(section.title for section in sections)
    entries: list[str] = []
    for number, section in enumerate(sections, start=1):
        entry = f"{number}. [{_escaped(section.title)}](#{section.anchor})"
        if repeated[section.title] > 1:
            parts = urlsplit(section.page.url)
            entry += f" · {parts.path or '/'}" + (f"?{parts.query}" if parts.query else "")
        entries.append(entry)
    return entries


def _link_resolver(sections: Sequence[_Section]) -> Callable[[_Section, str], str]:
    by_key: dict[str, _Section] = {}
    for section in sections:
        for url in (section.page.url, section.page.base_url, *section.page.aliases):
            if url:
                by_key.setdefault(page_key(url), section)

    def resolve(current: _Section, target: str) -> str:
        if not target:
            return target
        if target.startswith("#"):
            found: _Section | None = current
            fragment = target[1:]
        else:
            try:
                target = urljoin(current.page.base_url or current.page.url, target)
                address, fragment = urldefrag(target)
                if urlsplit(address).scheme not in {"http", "https"}:
                    return target
                found = by_key.get(page_key(address))
            except ValueError:  # malformed address: leave it as the page had it
                return target
        if found is None:
            return target
        return f"#{found.anchor}-{fragment}" if fragment in found.ids else f"#{found.anchor}"

    return resolve


def build_single_markdown(
    *,
    seed_url: str,
    pages: Sequence[ScannedPage],
    missing: Sequence[tuple[str, str]],
    scanned_on: date,
) -> str:
    """Return the document: title, index and one section per page.

    ``missing`` are the ``(url, reason)`` of pages that could not be read.
    """
    sections = _sections(pages)
    resolve = _link_resolver(sections)

    def rewrite(section: _Section, line: str) -> str:
        def replace(match: re.Match[str]) -> str:
            if match["code"]:
                return match[0]
            if match["anchor"]:
                return f"{match['anchor']}{section.anchor}-{match['id']}"
            target = match["target"]
            if target.startswith("<"):
                return f"{match['open']}<{resolve(section, target[1:-1])}>"
            return match["open"] + resolve(section, target)

        return _HEADING.sub(
            lambda match: "#" * min(6, len(match[1]) + 1), _REWRITABLE.sub(replace, line)
        )

    count = f"{len(sections)} página" + ("" if len(sections) == 1 else "s")
    if missing:
        count += (
            f" · falta{'n' if len(missing) > 1 else ''} {len(missing)} (al final, con el motivo)"
        )
    parts = [
        f"# {urlsplit(seed_url).netloc.removeprefix('www.')}",
        "",
        f"> Escaneado de <{seed_url}> el {scanned_on.isoformat()} · {count}",
    ]
    parts += ["", "## Contenido", ""]
    parts += _index(sections)
    for section in sections:
        heading = (
            rewrite(section, section.heading)
            if section.heading
            else f"## {_escaped(section.title)}"
        )
        parts += [
            "",
            "---",
            "",
            f'<a id="{section.anchor}"></a>',
            "",
            heading,
            "",
            f"Fuente: <{section.page.url}>",
            "",
        ]
        body = [rewrite(section, line) if is_text else line for line, is_text in section.lines]
        parts.append("\n".join(body).strip())
    if missing:
        parts += ["", "---", "", "## Páginas que faltan", ""]
        parts += [f"- <{url}>: {' '.join(reason.split())}" for url, reason in missing]
    return "\n".join(parts) + "\n"


__all__ = ["ScannedPage", "build_single_markdown", "page_key", "single_file_name"]
