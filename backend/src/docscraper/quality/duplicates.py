"""Content-duplicate detection for Markdown corpora.

The canonical page is always the first one by the caller-provided
order (``(order, id)`` for DB pages, plan order for ``crawl-links``).
Only pages whose Markdown file exists are considered, so a failed
canonical never hides an otherwise valid duplicate.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path

from docscraper.core.models import Page, PageStatus


@dataclass(frozen=True)
class DuplicatePair:
    """A page whose body is identical to an earlier page."""

    canonical: Page
    duplicate: Page


@dataclass(frozen=True)
class DuplicateFilePair:
    """A file whose body is identical to an earlier plan entry."""

    canonical_url: str
    canonical_target: str
    duplicate_url: str
    duplicate_target: str


def strip_frontmatter(text: str) -> str:
    """Drop the leading ``---\\n…\\n---\\n`` block if present."""
    if not text.startswith("---\n"):
        return text
    end = text.find("\n---\n", 4)
    if end == -1:
        return text
    return text[end + 5 :]


def body_digest(text: str) -> str:
    """SHA-256 of the Markdown body, ignoring frontmatter and line endings."""
    normalized = strip_frontmatter(text).replace("\r\n", "\n").strip()
    return sha256(normalized.encode("utf-8")).hexdigest()


def find_markdown_duplicates(pages: Iterable[Page]) -> list[DuplicatePair]:
    """Return duplicate pages, keeping the first by ``(order, id)``."""
    canonical_by_digest: dict[str, Page] = {}
    pairs: list[DuplicatePair] = []
    for page in sorted(pages, key=lambda p: (p.order, p.id)):
        if page.status is PageStatus.DUPLICATE:
            continue
        if not page.markdown_path:
            continue
        path = Path(page.markdown_path)
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        if not strip_frontmatter(text).strip():
            # An empty conversion is a failure to review, not a duplicate.
            continue
        digest = body_digest(text)
        canonical = canonical_by_digest.get(digest)
        if canonical is None:
            canonical_by_digest[digest] = page
        else:
            pairs.append(DuplicatePair(canonical=canonical, duplicate=page))
    return pairs


def count_duplicates(pages: Iterable[Page]) -> int:
    """Count aliases already marked ``DUPLICATE`` plus body-identical files."""
    page_list = list(pages)
    marked = sum(1 for p in page_list if p.status is PageStatus.DUPLICATE)
    return marked + len(find_markdown_duplicates(page_list))


def find_file_duplicates(
    root_dir: Path,
    targets_in_order: Iterable[tuple[str, str]],
) -> list[DuplicateFilePair]:
    """Compare rendered files by bytes, keeping the first plan entry.

    ``targets_in_order`` yields ``(url, relative_target_path)`` pairs in
    the deterministic order chosen by the caller.
    """
    canonical_by_digest: dict[str, tuple[str, str]] = {}
    pairs: list[DuplicateFilePair] = []
    for url, target in targets_in_order:
        path = root_dir / target
        if not path.is_file():
            continue
        try:
            raw = path.read_bytes()
        except OSError:
            continue
        if not raw.strip():
            continue
        digest = sha256(raw).hexdigest()
        canonical = canonical_by_digest.get(digest)
        if canonical is None:
            canonical_by_digest[digest] = (url, target)
        else:
            pairs.append(
                DuplicateFilePair(
                    canonical_url=canonical[0],
                    canonical_target=canonical[1],
                    duplicate_url=url,
                    duplicate_target=target,
                )
            )
    return pairs


__all__ = [
    "DuplicatePair",
    "DuplicateFilePair",
    "strip_frontmatter",
    "body_digest",
    "find_markdown_duplicates",
    "count_duplicates",
    "find_file_duplicates",
]
