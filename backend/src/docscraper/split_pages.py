"""``docscraper split-pages`` — split long pages by H2 headings (Phase 14).

A long page (e.g. a Micronaut guide with 7 H2 sections) becomes
unwieldy in Markdown: a single ``index.md`` with thousands of lines
is hard to navigate. This post-processor turns it into one
``index.md`` per H2 plus a tiny TOC ``index.md`` at the original
location, so the Fase 11 layout still produces a clean tree:

.. code-block:: text

    out/micronaut/4.0/first-app/
        index.md                              # TOC
        prerequisites/index.md
        generating-the-application/index.md
        adding-a-controller/index.md
        running-tests/index.md
        deploying/index.md
        whats-next/index.md

The CLI is invoked explicitly (``docscraper split-pages <tech>
--version``) so users stay in control. The split is detected by a
threshold: only MDs with more than ``--max-headings`` H2 are split.
The CLI is idempotent — second run produces 0 new files.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from docscraper.layout.paths import normalize_url_path

_H2_RE = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)


@dataclass
class SplitResult:
    """The output of :func:`split_markdown`."""

    pages: list[Path]  # absolute paths to the new sub-pages
    index: Path  # the TOC path
    headings: int  # the number of H2 sections


def split_markdown(
    md: str,
    *,
    slug_for: Callable[[str], str],
    base_dir: Path,
    original_slug: str,
) -> SplitResult | None:
    """Split ``md`` into sub-pages by H2.

    Returns ``None`` when the page has 1 or fewer H2 headings (no
    split needed). ``slug_for(heading)`` returns the directory slug
    for a heading (caller-provided). The ``base_dir`` is the
    absolute path where sub-pages are written; ``original_slug`` is
    the path-relative slug of the page being split (``"first-app"``).
    """
    sections = list(_H2_RE.finditer(md))
    if len(sections) <= 1:
        return None
    headings: list[str] = []
    sub_pages: list[Path] = []
    for i, match in enumerate(sections):
        heading = match.group(1).strip()
        headings.append(heading)
        slug = slug_for(heading)
        sub_dir = base_dir / original_slug / slug
        sub_dir.mkdir(parents=True, exist_ok=True)
        # Slice the body for this section: from the heading to the
        # next H2 (or end of doc).
        start = match.end()
        end = sections[i + 1].start() if i + 1 < len(sections) else len(md)
        body = md[start:end].rstrip()
        sub_path = sub_dir / "index.md"
        sub_path.write_text(body + "\n", encoding="utf-8")
        sub_pages.append(sub_path)
    # Build the index.md (TOC) at the original slug.
    toc_lines: list[str] = [f"# {original_slug.replace('-', ' ').title()}\n", "## Contents\n"]
    for heading, sub_path in zip(headings, sub_pages, strict=False):
        rel = _relative_link(sub_path, base_dir / original_slug)
        toc_lines.append(f"- [{heading}]({rel})")
    index_path = base_dir / original_slug / "index.md"
    index_path.write_text("\n".join(toc_lines) + "\n", encoding="utf-8")
    return SplitResult(
        pages=sub_pages,
        index=index_path,
        headings=len(headings),
    )


def _relative_link(target: Path, base: Path) -> str:
    """POSIX path from ``base`` to ``target``."""
    import os

    rel = os.path.relpath(str(target), str(base))
    return Path(rel).as_posix()


def slugify_heading(heading: str) -> str:
    """Reuse the Fase 11 path normalizer for consistency."""
    return normalize_url_path(heading.lower().replace(" ", "-"))


def split_corpus(
    *,
    out_root: Path,
    tech: str,
    version: str,
    max_headings: int = 4,
) -> list[SplitResult]:
    """Split every MD under ``out_root/tech/version/`` whose H2 count
    exceeds ``max_headings``.
    """
    base = out_root / tech / version
    if not base.exists():
        return []
    results: list[SplitResult] = []
    for md_path in sorted(base.rglob("index.md")):
        text = md_path.read_text(encoding="utf-8")
        # Count H2 headings.
        n = len(_H2_RE.findall(text))
        if n <= max_headings:
            continue
        # The slug for ``base/a/b/c/index.md`` is ``a/b/c``.
        rel = md_path.relative_to(base).parent.as_posix()
        # Skip if already split (i.e. a previous run produced a TOC
        # at this location).
        if "## Contents" in text:
            continue
        result = split_markdown(
            text,
            slug_for=slugify_heading,
            base_dir=base,
            original_slug=rel,
        )
        if result is not None:
            results.append(result)
    return results


__all__ = [
    "split_markdown",
    "split_corpus",
    "split_corpus_cli",
    "SplitResult",
    "slugify_heading",
]


def split_corpus_cli(
    *,
    out_root: Path,
    tech: str,
    version: str,
    max_headings: int = 4,
) -> int:
    """CLI entry point. Returns the number of pages split."""
    results = split_corpus(out_root=out_root, tech=tech, version=version, max_headings=max_headings)
    for r in results:
        print(f"split: {r.index} ({r.headings} H2)")
    return len(results)
