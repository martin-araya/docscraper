"""Tests for the export tree planner (Obsidian/AppFlowy layout)."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from docscraper.core.config import Settings
from docscraper.core.models import Page
from docscraper.export.options import ExportOptions
from docscraper.export.tree import build_export_tree


def _obsidian(**overrides: object) -> ExportOptions:
    base = {
        "target": "obsidian",
        "tech": "demo",
        "version": "adhoc",
    }
    base.update(overrides)
    return ExportOptions(**base)  # type: ignore[arg-type]


def _build(
    settings: Settings,
    pages: list[Page],
    root: Path,
    options: ExportOptions,
):
    return build_export_tree(
        settings,
        "demo",
        "adhoc",
        pages,
        options=options,
        export_root=root,
    )


def test_renames_index_to_unique_slug_and_rewrites_links(
    settings: Settings, make_page: Callable[..., Page], tmp_path: Path
) -> None:
    routing = make_page(
        "guia/routing/index.md",
        "---\ntitle: Routing\n---\n\n# Routing\n\n"
        "[Intro](../intro/index.md)\n\n[API](../../referencia/api/index.md)\n",
        title="Routing",
        source_url="https://docs.example.com/guia/routing/",
    )
    intro = make_page(
        "guia/intro/index.md",
        "# Intro\n\n[Routing](../routing/index.md)\n",
        title="Intro",
        source_url="https://docs.example.com/guia/intro/",
    )
    api = make_page(
        "referencia/api/index.md",
        "# API\n",
        title="API",
        source_url="https://docs.example.com/referencia/api/",
    )

    tree = _build(settings, [routing, intro, api], tmp_path / "vault", _obsidian())
    notes = {n.export_rel.as_posix(): n for n in tree.notes}
    assert set(notes) == {"guia/routing.md", "guia/intro.md", "referencia/api.md"}

    routing_md = notes["guia/routing.md"].content.decode()
    assert routing_md.startswith("---\n")
    assert "[Intro](intro.md)" in routing_md
    assert "[API](../referencia/api.md)" in routing_md

    assert tree.moc is not None
    moc = tree.moc.content.decode()
    assert "## guia" in moc
    assert "- [Routing](guia/routing.md)" in moc


def test_appflowy_strips_frontmatter(
    settings: Settings, make_page: Callable[..., Page], tmp_path: Path
) -> None:
    page = make_page(
        "guia/routing/index.md",
        "---\ntitle: Routing\n---\n\n# Routing\n\nbody\n",
        title="Routing",
    )
    options = _obsidian(keep_frontmatter=False, target="appflowy")
    tree = _build(settings, [page], tmp_path / "vault", options)
    content = tree.notes[0].content.decode()
    assert not content.startswith("---")
    assert content.lstrip().startswith("# Routing")


def test_wikilinks_option(
    settings: Settings, make_page: Callable[..., Page], tmp_path: Path
) -> None:
    routing = make_page(
        "guia/routing/index.md",
        "# Routing\n\n[Intro](../intro/index.md)\n",
        title="Routing",
        source_url="https://docs.example.com/guia/routing/",
    )
    intro = make_page(
        "guia/intro/index.md",
        "# Intro\n",
        title="Intro",
        source_url="https://docs.example.com/guia/intro/",
    )
    tree = _build(
        settings,
        [routing, intro],
        tmp_path / "vault",
        _obsidian(wikilinks=True),
    )
    routing_md = next(n.content.decode() for n in tree.notes if n.export_rel.name == "routing.md")
    assert "[[guia/intro|Intro]]" in routing_md


def test_slug_collision_gets_suffix(
    settings: Settings, make_page: Callable[..., Page], tmp_path: Path
) -> None:
    first = make_page("a/b/index.md", "# First\n")
    second = make_page("a/b.md", "# Second\n")
    tree = _build(settings, [first, second], tmp_path / "vault", _obsidian())
    rels = [n.export_rel.as_posix() for n in tree.notes]
    assert rels == ["a/b.md", "a/b-2.md"]


def test_handles_relative_out_prefix(
    settings: Settings,
    make_page: Callable[..., Page],
    tmp_path: Path,
    monkeypatch,
) -> None:
    """The real DB stores markdown_path as ``out/{tech}/{version}/...``."""
    page = make_page("guia/routing/index.md", "# Routing\n")
    monkeypatch.chdir(tmp_path)
    page = page.model_copy(update={"markdown_path": "out/demo/adhoc/guia/routing/index.md"})
    tree = _build(settings, [page], tmp_path / "vault", _obsidian())
    assert [n.export_rel.as_posix() for n in tree.notes] == ["guia/routing.md"]
