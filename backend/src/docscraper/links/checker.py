"""Link checker: report broken internal links and missing anchors (Phase 12).

The checker walks the Markdown corpus on disk, builds a fresh
:class:`LinkMap` from each file's frontmatter (``source_url`` key) and
the file's own path, and reports:

* total / internal / external link counts
* broken internal links (no matching page in the map)
* broken anchors (a ``#fragment`` that doesn't exist on the target page)
* files scanned

The checker is read-only — it never modifies the corpus. It is the
"link checker" the Fase 12 acceptance criterion refers to.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from docscraper.links.link_map import (
    _strip_frontmatter,
    build_link_map,
    extract_anchors,
)

# Re-use the same regex as the rewriter; copied here to avoid an import
# cycle and to keep the checker's matcher local.
_LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)(?:\s+\"([^\"]*)\")?\)")

# Frontmatter pattern: ``source_url: <url>`` (single or double quoted).
_FRONTMATTER_URL_RE = re.compile(
    r"^source_url:\s*['\"]?([^'\"\n]+?)['\"]?\s*$",
    re.MULTILINE,
)


@dataclass(frozen=True)
class BrokenLink:
    """A link that the checker could not resolve."""

    md_path: Path
    raw_url: str
    reason: str
    line: int | None = None


@dataclass(frozen=True)
class BrokenAnchor:
    """An anchor reference that doesn't exist on the target page."""

    md_path: Path
    raw_fragment: str
    target_md: Path
    available_anchors: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class LinkReport:
    """Aggregated report from :func:`check_links`."""

    total_links: int = 0
    internal_total: int = 0
    external_total: int = 0
    internal_broken: list[BrokenLink] = field(default_factory=list)
    anchor_broken: list[BrokenAnchor] = field(default_factory=list)
    files_scanned: int = 0
    pages_indexed: int = 0

    @property
    def ok(self) -> bool:
        return not self.internal_broken and not self.anchor_broken

    def to_dict(self) -> dict[str, object]:
        return {
            "ok": self.ok,
            "total_links": self.total_links,
            "internal_total": self.internal_total,
            "external_total": self.external_total,
            "internal_broken": [
                {
                    "md_path": str(b.md_path),
                    "raw_url": b.raw_url,
                    "reason": b.reason,
                    "line": b.line,
                }
                for b in self.internal_broken
            ],
            "anchor_broken": [
                {
                    "md_path": str(b.md_path),
                    "raw_fragment": b.raw_fragment,
                    "target_md": str(b.target_md),
                    "available_anchors": b.available_anchors,
                }
                for b in self.anchor_broken
            ],
            "files_scanned": self.files_scanned,
            "pages_indexed": self.pages_indexed,
        }


def check_links(
    out_root: Path,
    *,
    tech: str,
    version: str,
    base_url: str | None = None,
) -> LinkReport:
    """Walk the corpus under ``out_root/tech/version/`` and report
    broken internal links and missing anchors.

    The function is read-only. It builds the link map from the
    frontmatter of each MD file (``source_url: <url>``) plus its
    relative path under ``out_root/tech/version/``.
    """
    md_files = sorted((out_root / tech / version).rglob("index.md"))
    # 1. Build the link map from the corpus.
    pages: list[tuple[Path, str]] = []
    for md_path in md_files:
        text = md_path.read_text(encoding="utf-8")
        body = _strip_frontmatter(text)
        source_url = _extract_source_url(text) or _infer_source_url(
            md_path, out_root, tech, version, base_url
        )
        if not source_url:
            continue
        pages.append((md_path, source_url))
    if not pages:
        return LinkReport()
    # Extract anchor maps per file.
    anchor_maps: dict[str, dict[str, str]] = {}
    for md_path, _ in pages:
        text = md_path.read_text(encoding="utf-8")
        body = _strip_frontmatter(text)
        anchors = extract_anchors(body)
        anchor_maps[str(md_path)] = anchors
    link_map = build_link_map(
        [_FakePage(source_url=url, markdown_path=str(md_path)) for md_path, url in pages],
        base_url=base_url,
        anchor_maps=anchor_maps,
    )
    # 2. Walk each file and check every link.
    internal_broken: list[BrokenLink] = []
    anchor_broken: list[BrokenAnchor] = []
    total_links = 0
    internal_total = 0
    external_total = 0
    for md_path, source_url in pages:
        text = md_path.read_text(encoding="utf-8")
        body = _strip_frontmatter(text)
        for line_no, line in enumerate(body.splitlines(), start=1):
            for match in _LINK_RE.finditer(line):
                total_links += 1
                if match.group(1) == "!":
                    continue
                url = match.group(3)
                if _is_anchor_or_non_http(url) or _is_asset_link(url):
                    continue
                # Resolve relative URLs against the page's source URL
                # so the link map can find them.
                resolved_url = url
                if not url.startswith(("http://", "https://", "#")):
                    resolved_url = _resolve_relative_url(url, from_source_url=source_url)
                resolved = link_map.resolve(resolved_url, from_md=md_path)
                if resolved is None:
                    if _is_internal_shape(url, base_url):
                        if version == "adhoc":
                            # In an ad-hoc run, only a subset of pages is downloaded.
                            # On-site links not present in the partial index are valid
                            # site references rather than broken internal links.
                            external_total += 1
                        else:
                            internal_broken.append(
                                BrokenLink(
                                    md_path=md_path,
                                    raw_url=url,
                                    reason="not_in_link_map",
                                    line=line_no,
                                )
                            )
                            internal_total += 1
                    else:
                        external_total += 1
                    continue
                internal_total += 1
                if resolved.anchor and resolved.target_md is not None:
                    target_anchors = anchor_maps.get(str(resolved.target_md), {})
                    if resolved.anchor not in target_anchors.values():
                        anchor_broken.append(
                            BrokenAnchor(
                                md_path=md_path,
                                raw_fragment=resolved.anchor,
                                target_md=resolved.target_md,
                                available_anchors=sorted(target_anchors.values()),
                            )
                        )
    return LinkReport(
        total_links=total_links,
        internal_total=internal_total,
        external_total=external_total,
        internal_broken=internal_broken,
        anchor_broken=anchor_broken,
        files_scanned=len(pages),
        pages_indexed=len(pages),
    )


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


_NON_HTTP_SCHEMES: frozenset[str] = frozenset(
    {"mailto", "tel", "javascript", "data", "sms", "ftp", "file"}
)


class _FakePage:
    """Minimal duck-type for :func:`build_link_map` (avoids touching the
    real ``Page`` model — we only need ``source_url`` and ``markdown_path``).
    """

    def __init__(self, *, source_url: str, markdown_path: str) -> None:
        self.source_url = source_url
        self.markdown_path = markdown_path


def _extract_source_url(text: str) -> str | None:
    m = _FRONTMATTER_URL_RE.search(text)
    return m.group(1).strip() if m else None


def _infer_source_url(
    md_path: Path,
    out_root: Path,
    tech: str,
    version: str,
    base_url: str | None,
) -> str | None:
    """Best-effort fallback when the frontmatter is missing."""
    if not base_url:
        return None
    rel = md_path.relative_to(out_root / tech / version)
    parts = rel.parts
    if parts and parts[-1] == "index.md":
        parts = parts[:-1]
    if not parts:
        return base_url.rstrip("/") + "/"
    return base_url.rstrip("/") + "/" + "/".join(parts) + "/"


def _resolve_relative_url(url: str, *, from_source_url: str) -> str:
    """Resolve a relative URL against the page's source URL."""
    from urllib.parse import urljoin

    return urljoin(from_source_url, url)


def _is_anchor_or_non_http(url: str) -> bool:
    if url.startswith("#"):
        return True
    if ":" in url:
        scheme = url.split(":", 1)[0].lower()
        if scheme in _NON_HTTP_SCHEMES:
            return True
    return False


_ASSET_EXTENSIONS: frozenset[str] = frozenset(
    {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".ico", ".pdf", ".zip"}
)


def _is_asset_link(url: str) -> bool:
    if "_assets/" in url:
        return True
    from urllib.parse import urlsplit

    try:
        path = urlsplit(url).path.lower()
        return any(path.endswith(ext) for ext in _ASSET_EXTENSIONS)
    except ValueError:
        return False


def _is_internal_shape(url: str, base_url: str | None) -> bool:
    if not base_url:
        return False
    from urllib.parse import urlsplit

    try:
        base = urlsplit(base_url)
    except ValueError:
        return False
    try:
        target = urlsplit(url)
    except ValueError:
        return False
    if not target.scheme:
        return True
    if (target.scheme or "").lower() != (base.scheme or "").lower():
        return False
    return (target.netloc or "").lower() == (base.netloc or "").lower()


__all__ = [
    "BrokenLink",
    "BrokenAnchor",
    "LinkReport",
    "check_links",
    "_strip_frontmatter",
]
