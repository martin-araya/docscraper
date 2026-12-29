"""Plan the export layout and render each page.

The layout keeps the corpus hierarchy but gives every note a unique,
readable filename: ``<section>/<slug>.md`` instead of every folder
ending in ``index.md``. That is what makes the result useful in
Obsidian (note titles, graph, backlinks) and in AppFlowy (page titles
on import).

Internal links are rewritten against a :class:`LinkMap` built from the
**export** paths (not the on-disk corpus paths), so relative links in
the output point at the renamed notes. Frontmatter is preserved for
Obsidian and stripped for AppFlowy.
"""

from __future__ import annotations

import os
import re
from collections import Counter
from pathlib import Path
from types import SimpleNamespace
from typing import TYPE_CHECKING, Any
from urllib.parse import urlsplit

from docscraper.core.config import Settings
from docscraper.core.models import Page
from docscraper.core.output_paths import corpus_relative, resolve_output_file
from docscraper.export.options import ExportNote, ExportOptions, ExportTree
from docscraper.layout.strategy import clean_slug_segment
from docscraper.links.link_map import build_link_map
from docscraper.links.rewrite import rewrite_markdown
from docscraper.notion.markdown import strip_frontmatter

if TYPE_CHECKING:  # pragma: no cover - typing only
    from docscraper.http.client import HttpClient
    from docscraper.store.assets import AssetRepository

_MOC_NAME = "_MOC.md"
_WIKILINK_RE = re.compile(r"\[([^\]\n]+)\]\(([^)\s]+?\.md)(#[^)\s]+)?\)")


def _clean_rel(page: Page, tech: str, version: str, output_dir: Path) -> Path | None:
    """Return the page path relative to ``{tech}/{version}/``."""
    rel = corpus_relative(output_dir, page.markdown_path, tech, version)
    if rel is None:
        return None
    return Path(rel.as_posix())


def _assign_rel(clean: Path, used: set[Path]) -> Path:
    """Map a corpus-relative path to a unique ``<dir>/<slug>.md`` path."""
    if clean.name == "index.md":
        if clean.parent == Path("."):
            base = Path(".")
            slug = "root"
        else:
            base = clean.parent.parent
            slug = clean.parent.name
    else:
        base = clean.parent
        slug = clean.stem
    slug = clean_slug_segment(slug)
    candidate = Path(f"{slug}.md") if base == Path(".") else base / f"{slug}.md"
    suffix = 2
    while candidate in used:
        candidate = (
            Path(f"{slug}-{suffix}.md") if base == Path(".") else base / f"{slug}-{suffix}.md"
        )
        suffix += 1
    used.add(candidate)
    return candidate


def _infer_base_url(pages: list[Page]) -> str | None:
    """Pick the most common ``scheme://netloc`` among the corpus pages."""
    hosts: Counter[str] = Counter()
    for page in pages:
        parts = urlsplit(str(page.source_url))
        if parts.scheme in {"http", "https"} and parts.netloc:
            hosts[f"{parts.scheme}://{parts.netloc}"] += 1
    if not hosts:
        return None
    return hosts.most_common(1)[0][0]


def _escape_title(title: str) -> str:
    return title.replace("[", "\\[").replace("]", "\\]")


def _to_wikilinks(markdown: str, from_rel: Path) -> str:
    """Convert relative ``.md`` links to Obsidian wikilinks."""

    def replace(match: re.Match[str]) -> str:
        text, url, anchor = match.group(1), match.group(2), match.group(3) or ""
        if url.startswith(("http://", "https://", "/")):
            return match.group(0)
        target = os.path.normpath((from_rel.parent / url).as_posix()).replace("\\", "/")
        if target.startswith(".."):
            return match.group(0)
        if target.endswith(".md"):
            target = target[:-3]
        return f"[[{target}{anchor}|{text}]]"

    return _WIKILINK_RE.sub(replace, markdown)


def _build_moc(options: ExportOptions, notes: list[ExportNote]) -> ExportNote:
    """Build the root map-of-content note."""
    sections: dict[str, list[ExportNote]] = {}
    for note in notes:
        parts = note.export_rel.parts
        section = parts[0] if len(parts) > 1 else "General"
        sections.setdefault(section, []).append(note)

    lines: list[str] = []
    if options.keep_frontmatter:
        lines.extend(
            [
                "---",
                f'title: "{options.tech} {options.version}"',
                "tags:",
                "  - docscraper",
                f"  - {options.tech}",
                "---",
                "",
            ]
        )
    lines.extend(
        [
            f"# {options.tech} {options.version}",
            "",
            "Mapa de contenido generado por docscraper.",
            "",
        ]
    )
    for section in sorted(sections):
        lines.append(f"## {section}")
        lines.append("")
        for note in sorted(sections[section], key=lambda n: n.export_rel.as_posix()):
            lines.append(f"- [{_escape_title(note.title)}]({note.export_rel.as_posix()})")
        lines.append("")

    return ExportNote(
        source_url="",
        title=f"{options.tech} {options.version}",
        source_path=Path(),
        export_rel=Path(_MOC_NAME),
        content="\n".join(lines).encode("utf-8"),
    )


def build_export_tree(
    settings: Settings,
    tech: str,
    version: str,
    pages: list[Page],
    *,
    options: ExportOptions,
    export_root: Path,
    http: HttpClient | None = None,
    assets: AssetRepository | None = None,
) -> ExportTree:
    """Plan diffs and render every page into :class:`ExportNote` objects."""
    base_url = options.base_url or _infer_base_url(pages)
    planned: list[tuple[Page, Path, Path]] = []
    used: set[Path] = set()
    skipped: list[str] = []

    for page in pages:
        if not page.markdown_path:
            skipped.append(str(page.source_url))
            continue
        source = resolve_output_file(settings.output_dir, page.markdown_path)
        if source is None:
            skipped.append(str(page.source_url))
            continue
        clean = _clean_rel(page, tech, version, settings.output_dir)
        if clean is None:
            clean = Path(source.name)
        planned.append((page, source, _assign_rel(clean, used)))

    shims: list[Any] = [
        SimpleNamespace(
            source_url=str(page.source_url),
            markdown_path=str((export_root / rel).resolve()),
        )
        for page, _source, rel in planned
    ]
    link_map = build_link_map(shims, base_url=base_url)

    if options.download_images and http is None:
        raise ValueError("download_images requires an HttpClient")

    asset_dir = (export_root / options.attachment_dir).resolve()
    notes: list[ExportNote] = []
    downloaded: dict[Path, None] = {}
    for page, source, rel in planned:
        text = source.read_text(encoding="utf-8")
        if not options.keep_frontmatter:
            _, text = strip_frontmatter(text)
        result = rewrite_markdown(
            text,
            source_url=str(page.source_url),
            base_url=base_url,
            link_map=link_map,
            image_mode="download" if options.download_images else "absolute",
            asset_dir=asset_dir if options.download_images else None,
            http=http,
            assets=assets,
            tech=tech,
            version=version,
            from_md=(export_root / rel).resolve(),
        )
        body = result.markdown
        if options.wikilinks:
            body = _to_wikilinks(body, rel)
        for image in result.downloaded_images:
            downloaded[Path(image.local_path).resolve()] = None
        notes.append(
            ExportNote(
                source_url=str(page.source_url),
                title=page.title or str(page.source_url),
                source_path=source,
                export_rel=rel,
                content=body.encode("utf-8"),
            )
        )

    moc = _build_moc(options, notes) if options.include_moc and notes else None
    return ExportTree(
        options=options,
        export_root=export_root,
        notes=notes,
        moc=moc,
        assets=sorted(downloaded),
        skipped_sources=skipped,
    )


__all__ = ["build_export_tree"]
