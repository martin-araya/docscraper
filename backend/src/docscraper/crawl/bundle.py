"""Consolidated documentation bundle generator.

Compiles multiple scraped Markdown files into a single unified Markdown document
(combined.md) complete with a generated Table of Contents and anchor links.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from docscraper.crawl.plan import CrawlPlan


def _slugify_anchor(title: str) -> str:
    """Generate a GitHub/CommonMark-compatible heading anchor."""
    clean = re.sub(r"[^\w\s-]", "", title.lower())
    return re.sub(r"[-\s]+", "-", clean).strip("-") or "section"


def _extract_title_and_body(content: str, fallback: str) -> tuple[str, str]:
    """Extract page title and clean body (stripping YAML frontmatter)."""
    text = content.strip()
    # Strip frontmatter if present
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            text = parts[2].strip()

    title = fallback
    lines = text.splitlines()
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("# "):
            title = stripped[2:].strip()
            break

    return title, text


def generate_documentation_bundle(
    root_dir: Path,
    plan: CrawlPlan,
    *,
    output_filename: str = "combined.md",
    title: str | None = None,
) -> Path:
    """Generate a consolidated single-file documentation bundle from planned pages.

    Args:
        root_dir: Root directory where scraped files reside.
        plan: Executed CrawlPlan with planned pages.
        output_filename: Name of the consolidated file (default: ``combined.md``).
        title: Optional custom document title.

    Returns:
        Path to the generated bundle file.
    """
    doc_title = title or f"{plan.root_folder_name.capitalize()} Documentation"
    bundle_path = root_dir / output_filename

    entries: list[tuple[str, str, str]] = []  # (title, anchor, body)

    for p in plan.pages:
        target = root_dir / p.target_file
        if not target.is_file():
            continue
        try:
            content = target.read_text(encoding="utf-8")
        except Exception:
            continue

        fallback = p.relative_path.replace("/", " ").replace("-", " ").title() or "Overview"
        page_title, body = _extract_title_and_body(content, fallback)
        anchor = _slugify_anchor(page_title)
        entries.append((page_title, anchor, body))

    lines: list[str] = [
        f"# {doc_title}",
        "",
        f"> Generated from [{plan.seed_url}]({plan.seed_url})",
        f"> Total pages included: {len(entries)}",
        "",
        "## Table of Contents",
        "",
    ]

    # Generate TOC
    seen_anchors: dict[str, int] = {}
    for idx, (p_title, p_anchor, _) in enumerate(entries, start=1):
        if p_anchor in seen_anchors:
            seen_anchors[p_anchor] += 1
            unique_anchor = f"{p_anchor}-{seen_anchors[p_anchor]}"
        else:
            seen_anchors[p_anchor] = 0
            unique_anchor = p_anchor

        lines.append(f"{idx}. [{p_title}](#{unique_anchor})")

    lines.append("")
    lines.append("---")
    lines.append("")

    # Append each section
    seen_anchors.clear()
    for _p_title, p_anchor, body in entries:
        if p_anchor in seen_anchors:
            seen_anchors[p_anchor] += 1
            unique_anchor = f"{p_anchor}-{seen_anchors[p_anchor]}"
        else:
            seen_anchors[p_anchor] = 0
            unique_anchor = p_anchor

        lines.append(f'<a id="{unique_anchor}"></a>')
        lines.append("")
        lines.append(body)
        lines.append("")
        lines.append("---")
        lines.append("")

    bundle_path.write_text("\n".join(lines), encoding="utf-8")
    return bundle_path


__all__ = ["generate_documentation_bundle"]
