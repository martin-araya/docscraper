"""Joining the pages of a site into one Markdown document."""

from __future__ import annotations

from datetime import date

import pytest

from docscraper.crawl.single_file import ScannedPage, build_single_markdown, single_file_name

HOME = ScannedPage(
    url="https://example.com/",
    title="Example | Home",
    markdown=(
        '# Welcome <a id="top"></a>\n\n'
        "See [guide](guide/#setup), [missing](guide/#nope), [self](#top), "
        "[other](https://other.org/x), [mail](mailto:a@b.c) and ![logo](/logo.png).\n\n"
        "Old [alias](/guide-copy) and `[code](guide/)`.\n\n"
        "## Details\n\n"
        "```bash\n# not a heading\n[x](guide/)\n```\n"
    ),
)
GUIDE = ScannedPage(
    url="https://example.com/guide",
    base_url="https://example.com/guide/",
    title="Guide",
    markdown='Breadcrumb\n\n# The [Guide]\n\n## Setup <a id="setup"></a>\n\n[next](part/two)\n',
    aliases=("https://example.com/guide-copy",),
)


def build(*pages: ScannedPage, missing: list[tuple[str, str]] | None = None) -> str:
    return build_single_markdown(
        seed_url="https://example.com/",
        pages=pages,
        missing=missing or [],
        scanned_on=date(2026, 12, 28),
    )


def test_one_title_and_an_index_that_points_to_every_page() -> None:
    text = build(HOME, GUIDE)
    outside_code = text.replace("# not a heading", "")
    assert [line for line in outside_code.splitlines() if line.startswith("# ")] == [
        "# example.com"
    ]
    assert "> Escaneado de <https://example.com/> el 2026-12-28 · 2 páginas" in text
    assert "1. [Welcome](#p1)\n2. [The \\[Guide\\]](#p2)" in text
    for anchor in ("p1", "p2"):
        assert text.count(f'<a id="{anchor}"></a>') == 1


def test_headings_go_down_one_level_but_code_is_untouched() -> None:
    text = build(HOME, GUIDE)
    assert "\n## Welcome " in text
    assert "\n### Details\n" in text
    assert "```bash\n# not a heading\n[x](guide/)\n```" in text
    assert "`[code](guide/)`" in text


def test_the_page_title_comes_first_and_only_once() -> None:
    text = build(HOME, GUIDE)
    assert text.index("## The [Guide]") < text.index("Breadcrumb")
    assert text.count("The [Guide]") == 1


def test_links_work_from_the_new_file() -> None:
    text = build(HOME, GUIDE)
    assert "[guide](#p2-setup)" in text
    assert "[missing](#p2)" in text
    assert "[self](#p1-top)" in text
    assert "[alias](#p2)" in text
    assert "[other](https://other.org/x)" in text
    assert "[mail](mailto:a@b.c)" in text
    assert "![logo](https://example.com/logo.png)" in text
    # Relative to the address the server redirected to.
    assert "[next](https://example.com/guide/part/two)" in text
    assert '<a id="p2-setup"></a>' in text


def test_link_titles_and_parentheses_survive() -> None:
    page = ScannedPage(
        url="https://e.com/a", title="A", markdown='[w](/x_(y) "un título") [z](<c d>)\n'
    )
    text = build(page)
    assert '[w](https://e.com/x_(y) "un título")' in text
    assert "[z](<https://e.com/c d>)" in text


def test_a_title_shared_by_all_pages_gives_way_to_the_page_title() -> None:
    pages = [
        ScannedPage(url=f"https://e.com/{n}", title=f"Page {n}", markdown="# Brand\n\ntext\n")
        for n in range(3)
    ]
    text = build(*pages)
    assert "1. [Page 0](#p1)\n2. [Page 1](#p2)\n3. [Page 2](#p3)" in text


def test_a_page_without_any_title_uses_its_address() -> None:
    text = build(ScannedPage(url="https://e.com/a/b", title=None, markdown="hola\n"))
    assert "## /a/b" in text
    text = build(
        ScannedPage(url="https://e.com/a", title="Libros |\n    Tienda", markdown="hola\n")
    )
    assert "1. [Libros | Tienda](#p1)" in text
    assert "## Libros | Tienda\n" in text


def test_missing_pages_are_listed() -> None:
    text = build(HOME, missing=[("https://example.com/gone", "HTTP 404")])
    assert "falta 1 " in text
    assert "- <https://example.com/gone>: HTTP 404" in text


@pytest.mark.parametrize(
    ("url", "only_page", "expected"),
    [
        ("https://www.example.com/", False, "example.com"),
        ("https://example.org", False, "example.org"),
        ("https://docs.astral.sh/uv/", False, "docs.astral.sh-uv"),
        ("https://e.com/blog/a%20b.html?x=1", True, "e.com-blog-a-b.html-x-1-pagina"),
        ("http://localhost:8000/docs", False, "localhost-8000-docs"),
        ("https://e.com/" + "a" * 300, False, "e.com-" + "a" * 94),
        ("https://e.com/../../etc", False, "e.com-..-..-etc"),
    ],
)
def test_file_name_identifies_the_site(url: str, only_page: bool, expected: str) -> None:
    assert single_file_name(url, only_page=only_page) == expected


def test_leftovers_of_the_conversion_are_cleaned() -> None:
    page = ScannedPage(
        url="https://e.com/a",
        title="A",
        markdown=(
            "---\ntitle: A\ntags: ['x']\n---\n"
            "# Intro[¶](#intro)\n\n   \n\n\nTexto\n---\nMás [](https://e.com/rss)\n\n```\na\n\n\nb\n```\n"
        ),
    )
    text = build(page)
    assert "1. [Intro](#p1)" in text
    assert "/rss" not in text
    assert "¶" not in text and "tags:" not in text
    assert "Texto\n\n---\nMás" in text
    assert "a\n\n\nb" in text
    assert "\n\n\n" not in text.replace("a\n\n\nb", "")


def test_index_tells_apart_pages_with_the_same_title() -> None:
    pages = [
        ScannedPage(url=f"https://e.com/{path}", title="Lista", markdown="texto\n")
        for path in ("", "p?n=2")
    ]
    assert "1. [Lista](#p1) · /\n2. [Lista](#p2) · /p?n=2" in build(*pages)
