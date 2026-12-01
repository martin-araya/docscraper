"""Link and anchor resolution for the Markdown corpus (Phase 12).

This module owns the *maps* that :mod:`docscraper.links.rewrite` and
:mod:`docscraper.links.checker` consume:

* :class:`LinkMap` — the ``(source_url → md_path)`` table for a single
  tech/version, plus the per-page anchor map.
* :func:`build_link_map` — the constructor that takes the rows from the
  ``pages`` table (or any iterable of :class:`Page`).
* :func:`extract_anchors` — scans a Markdown body for the ``<a id="x">``
  markers emitted by the Fase 10 converter and the explicit ``## Title
  {#x}`` and ``## Title <a id="x"></a>`` forms, then canonicalises
  collisions with the same ``-2`` / ``-3`` suffix policy as the
  in-page renderer.

The module is pure: no I/O, no Pydantic models, no logging. Every
public function returns plain dataclasses.
"""

from __future__ import annotations

import os
import re
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlsplit

# ---------------------------------------------------------------------------
# ResolvedLink
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ResolvedLink:
    """The output of :meth:`LinkMap.resolve`."""

    relative_path: str
    """POSIX path of the target Markdown, relative to the source
    Markdown's parent directory. Always uses ``/`` separators."""

    anchor: str | None = None
    """Canonical anchor id on the target page, or ``None`` for a
    page-only link."""

    target_md: Path | None = None
    """Absolute path of the target Markdown on disk (informational)."""


# ---------------------------------------------------------------------------
# LinkMap
# ---------------------------------------------------------------------------


# Schemes we never rewrite — they are not HTTP(S) and cannot be a page
# of the corpus.
_NON_HTTP_SCHEMES: frozenset[str] = frozenset(
    {"mailto", "tel", "javascript", "data", "sms", "ftp", "file"}
)


@dataclass(frozen=True)
class LinkMap:
    """Immutable ``(source_url → md_path)`` table for a tech/version."""

    _pages: dict[str, Path] = field(default_factory=dict)
    _anchors: dict[str, dict[str, str]] = field(default_factory=dict)
    base_url: str | None = None

    def __len__(self) -> int:
        return len(self._pages)

    def __contains__(self, source_url: str) -> bool:
        return self._canonicalise(source_url) in self._pages

    def get(self, source_url: str) -> Path | None:
        return self._pages.get(self._canonicalise(source_url))

    @property
    def pages(self) -> dict[str, Path]:
        """A copy of the underlying source_url → md_path map."""
        return dict(self._pages)

    def resolve_anchor(self, md_path: Path, raw: str) -> str:
        """Return the canonical id for ``raw`` on ``md_path``.

        If the page has no entry for ``raw`` (e.g. it points to an id
        that no longer exists after a re-conversion), ``raw`` is
        returned unchanged.
        """
        page_anchors = self._anchors.get(md_path.as_posix())
        if not page_anchors:
            return raw
        return page_anchors.get(raw, raw)

    def resolve(
        self,
        target_url: str,
        *,
        from_md: Path,
    ) -> ResolvedLink | None:
        """Resolve ``target_url`` from the perspective of ``from_md``.

        Returns ``None`` for non-internal links, anchors-only links
        resolved against the same page, or links to unknown pages.
        """
        if not target_url:
            return None
        # Anchor-only — always refers to the current page.
        if target_url.startswith("#"):
            fragment: str = target_url[1:]
            return ResolvedLink(
                relative_path="",
                anchor=fragment,
                target_md=None,
            )
        # Strip leading whitespace and any markdown escapes
        # (CommonMark allows ``\[…\](url)`` to be escaped).
        clean = target_url.strip()
        # Mailto, tel, javascript:, data:, etc. — never rewritten.
        scheme = clean.split(":", 1)[0].lower() if ":" in clean else ""
        if scheme in _NON_HTTP_SCHEMES:
            return None
        # Parse the target.
        try:
            target_parts = urlsplit(clean)
        except ValueError:
            return None
        if not target_parts.scheme:
            # Relative URL — strip and assume it is internal; resolve
            # against the current page's base path.
            target_path = clean.split("#", 1)[0]
            target_path = target_path.lstrip("/")
            return self._resolve_internal_path(
                target_path,
                fragment=clean.split("#", 1)[1] if "#" in clean else None,
                from_md=from_md,
            )
        if not (target_parts.scheme == "http" or target_parts.scheme == "https"):
            return None
        if not self._is_internal_host(target_parts):
            return None
        # Internal HTTP(S) URL — match against the canonical map.
        canonical = self._canonicalise(clean)
        target_md = self._pages.get(canonical)
        if target_md is None:
            return None
        relative = _relative_path(from_md.parent, target_md)
        anchor: str | None = target_parts.fragment or None
        if anchor:
            anchor = self.resolve_anchor(target_md, anchor)
        return ResolvedLink(
            relative_path=relative,
            anchor=anchor,
            target_md=target_md,
        )

    # -- internals ---------------------------------------------------------

    def _is_internal_host(self, target_parts) -> bool:  # type: ignore[no-untyped-def]
        if not self.base_url:
            return False
        try:
            base_parts = urlsplit(self.base_url)
        except ValueError:
            return False
        if base_parts.scheme not in {"http", "https"}:
            return False
        if (target_parts.scheme or "").lower() != base_parts.scheme.lower():
            return False
        if (target_parts.netloc or "").lower() != (base_parts.netloc or "").lower():
            return False
        base_path = (base_parts.path or "").rstrip("/")
        target_path = target_parts.path or ""
        if not base_path or base_path == "/":
            return True
        if not target_path.startswith(base_path):
            return False
        # ``https://example.com/docs`` with base ``https://example.com``
        # should still match — both are ``/`` and ``/docs``.
        if target_path == base_path:
            return True
        return target_path.startswith(base_path + "/")

    def _resolve_internal_path(
        self,
        target_path: str,
        *,
        fragment: str | None,
        from_md: Path,
    ) -> ResolvedLink | None:
        # Build the absolute URL by joining ``target_path`` with
        # ``base_url`` so that ``../`` segments are resolved.
        from urllib.parse import urljoin

        if self.base_url:
            url = urljoin(self.base_url, target_path)
        else:
            url = urljoin("https://__local__/", target_path)
        canonical = self._canonicalise(url)
        target_md = self._pages.get(canonical)
        if target_md is None:
            return None
        relative = _relative_path(from_md.parent, target_md)
        anchor = self.resolve_anchor(target_md, fragment) if fragment else None
        return ResolvedLink(relative_path=relative, anchor=anchor, target_md=target_md)

    @staticmethod
    def _canonicalise(url: str) -> str:
        """Drop the query string and normalise the path for matching.

        The Fase 11 path layout already drops query/fragment, so the
        stored keys never contain them. The fragment is handled
        separately by :meth:`resolve`.

        We also strip a trailing ``/index.html`` / ``.html`` from the
        path so URLs that point to the underlying file (e.g.
        ``/docs/intro/index.html``) match the cleaner stored form
        (``/docs/intro``).
        """
        try:
            parts = urlsplit(url)
        except ValueError:
            return url
        path = parts.path or ""
        if len(path) > 1 and path.endswith("/"):
            path = path[:-1]
        # Strip a trailing ``index.html`` / ``index.htm`` /
        # ``/index.md`` / ``foo.html`` so the cleaner stored form matches.
        lower_path = path.lower()
        for suffix in (
            "/index.html",
            "/index.htm",
            "/index.md",
            ".html",
            ".htm",
        ):
            if lower_path.endswith(suffix):
                path = path[: -len(suffix)]
                break
        return f"{parts.scheme.lower()}://{(parts.netloc or '').lower()}{path}"


def _relative_path(from_dir: Path, to_md: Path) -> str:
    """Return the POSIX path of ``to_md`` relative to ``from_dir``.

    If both paths are in the same directory, returns ``"index.md"``
    (no ``./`` prefix). The leaf is always ``index.md`` per the
    Fase 11 layout.
    """
    from_dir = from_dir.resolve()
    to_md = to_md.resolve()
    if to_md.parent == from_dir:
        return "index.md"
    rel = os.path.relpath(str(to_md), str(from_dir))
    return Path(rel).as_posix()


# ---------------------------------------------------------------------------
# build_link_map
# ---------------------------------------------------------------------------


def build_link_map(
    pages: Iterable[object],
    *,
    base_url: str | None = None,
    anchor_maps: dict[str, dict[str, str]] | None = None,
) -> LinkMap:
    """Build a :class:`LinkMap` from an iterable of :class:`Page`-like
    objects.

    Each item must expose ``source_url`` and ``markdown_path``
    attributes; pages with ``markdown_path is None`` are skipped.
    The type is intentionally permissive (``Iterable[object]``) so
    callers can pass :class:`Page` instances, ``_FakePage`` shims, or
    any duck-typed equivalent.
    """
    page_map: dict[str, Path] = {}
    anchor_map: dict[str, dict[str, str]] = {}
    for page in pages:
        markdown_path = getattr(page, "markdown_path", None)
        source_url = getattr(page, "source_url", None)
        if not markdown_path or source_url is None:
            continue
        canonical = LinkMap._canonicalise(str(source_url))
        if canonical in page_map:
            # Two pages claim the same canonical URL — keep the first.
            continue
        page_map[canonical] = Path(markdown_path)
        anchors = (anchor_maps or {}).get(markdown_path)
        if anchors is not None:
            anchor_map[Path(markdown_path).as_posix()] = dict(anchors)
    return LinkMap(
        _pages=page_map,
        _anchors=anchor_map,
        base_url=base_url,
    )


# ---------------------------------------------------------------------------
# Anchor extraction
# ---------------------------------------------------------------------------


# Match ``<a id="x"></a>``, ``<a id='x'></a>``, ``<a name="x"></a>``
# or any element with an ``id="x"`` attribute (e.g. ``<h2 id="x">``).
# We use a permissive matcher to accept the various forms doc sites
# use: ``<h2 id="x">``, ``<section id="x">``, ``<a id="x"></a>``.
_RAW_ANCHOR_RE = re.compile(
    r'<(?:a|[\w-]+)\b[^>]*\bid\s*=\s*["\']([^"\']+)["\'][^>]*>',
    re.IGNORECASE,
)
# Match ``## Heading {#x}`` (Pandoc-style header attribute).
_PANDOC_HEADER_ID_RE = re.compile(
    r"^#{1,6}\s+.+?\s*\{#([A-Za-z][\w-]*)\}\s*$",
    re.MULTILINE,
)
# Match ``## Heading <a id="x"></a>`` (the form Fase 10 emits).
_INLINE_HEADER_ANCHOR_RE = re.compile(
    r"^#{1,6}\s+.+?<a\b[^>]*\bid\s*=\s*[\"']([^\"']+)[\"'][^>]*></a>\s*$",
    re.IGNORECASE | re.MULTILINE,
)


def extract_anchors(md: str) -> dict[str, str]:
    """Return ``{raw_id: canonical_id}`` for every anchor in ``md``.

    The canonical id is the raw id for the first occurrence; later
    duplicates of the **same** raw id are silent (they reference the
    same anchor, not a new one). A new raw id that collides with a
    canonical one gets the suffix ``-2`` / ``-3`` / ... so that
    references from other pages always resolve to a single id.

    In practice, the writer (Fase 10) already disambiguates with
    suffixes, so the input here is expected to contain ``<a id="x">``,
    ``<a id="x-2">``, ``<a id="x-3">`` for collisions. The function is
    robust to anomalies (3 raw ``x`` ids → ``{"x": "x"}``) so the
    rewrite pass never crashes on weird pages.
    """
    occurrences: list[str] = []
    for raw_id in _RAW_ANCHOR_RE.findall(md):
        occurrences.append(raw_id)
    for raw_id in _PANDOC_HEADER_ID_RE.findall(md):
        occurrences.append(raw_id)
    for raw_id in _INLINE_HEADER_ANCHOR_RE.findall(md):
        occurrences.append(raw_id)
    canonical: dict[str, str] = {}
    seen_raw: set[str] = set()
    for raw in occurrences:
        if raw in seen_raw:
            # Duplicate occurrence of an already-seen raw id — it
            # points at the same canonical, not a new one. The
            # writer is responsible for suffixing collisions.
            continue
        seen_raw.add(raw)
        if raw in canonical:
            n = 1
            while True:
                candidate = f"{raw}-{n + 1}"
                if candidate not in canonical:
                    canonical[raw] = candidate
                    break
                n += 1
        else:
            canonical[raw] = raw
    return canonical


def extract_anchors_from_file(path: Path) -> dict[str, str]:
    """Convenience: read the Markdown file at ``path`` and extract
    its anchors, skipping the YAML frontmatter block if present.
    """
    text = path.read_text(encoding="utf-8")
    body = _strip_frontmatter(text)
    return extract_anchors(body)


def _strip_frontmatter(text: str) -> str:
    """Drop the leading ``---\\n…\\n---\\n`` block if present."""
    if not text.startswith("---\n"):
        return text
    end = text.find("\n---\n", 4)
    if end == -1:
        return text
    return text[end + 5 :]


__all__ = [
    "LinkMap",
    "ResolvedLink",
    "build_link_map",
    "extract_anchors",
    "extract_anchors_from_file",
]
