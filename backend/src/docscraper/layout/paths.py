"""Deterministic filesystem layout for scraped pages (Phase 11).

The contract:

* :func:`page_relpath` returns the **relative** path of a page under
  ``out/{tech}/{version}/``. The same ``source_url`` always produces
  the same relative path; different URLs do not collide.
* :func:`page_outpath` adds the ``out_root/tech/version`` prefix to
  produce the absolute file path on disk (always ``index.md`` at the
  leaf).
* :func:`normalize_url_path` does the heavy lifting: percent-unescape,
  drop query/fragment, collapse ``//`` and resolve ``.`` / ``..``,
  re-encode each segment with a filesystem-safe alphabet, and replace
  any remaining forbidden characters with ``_``.

The module is pure: it does not touch the filesystem, the network, or
any other docscraper subsystem. It can be imported by the CLI, the
worker (Fase 17) and the API (Fase 24) without side effects.
"""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Final
from urllib.parse import quote, unquote, urlsplit

# Characters that are unsafe on any major filesystem. ``:`` is forbidden
# on Windows and would confuse some shells; ``*``, ``?``, ``"``, ``<``,
# ``>``, ``|`` are forbidden on Windows; ``\0`` and other control chars
# are forbidden everywhere. We replace them with ``_`` in the segment.
_FORBIDDEN_SEGMENT_CHARS: Final[frozenset[str]] = frozenset(
    set('<>"|?*') | set(chr(i) for i in range(32))
)

# Maximum length of a single segment. NTFS, ext4 and APFS all support
# 255 bytes per component; we cap below that to leave room for the
# collision suffix and the parent directory.
_MAX_SEGMENT_LEN: Final[int] = 200

# Reserved Windows device names — case-insensitive. We never want a
# page to end up in ``CON.md`` or ``AUX/index.md``.
_WINDOWS_RESERVED: Final[frozenset[str]] = frozenset(
    {
        "CON",
        "PRN",
        "AUX",
        "NUL",
        *(f"COM{i}" for i in range(1, 10)),
        *(f"LPT{i}" for i in range(1, 10)),
    }
)

# Allowed alphabet for ``urllib.parse.quote``. The default safe set
# would percent-encode ``+`` and ``,`` which is fine; we extend the
# safe set with the characters that doc sites commonly use inside
# slugs and that are safe on every filesystem.
_SAFE_CHARS: Final[str] = "-._~!$&'()*+,;=:@"


@dataclass(frozen=True)
class PageLayout:
    """The on-disk location of a converted page.

    * ``relpath`` is the path **relative to** ``out/{tech}/{version}/``.
      It is always POSIX-style (forward slashes), suitable for embedding
      in Markdown links.
    * ``filename`` is always ``"index.md"`` — Fase 11 fixes the leaf
      filename to keep Notion's *Import → Markdown* happy and to give
      every page its own directory in case Fase 16 needs to add
      sibling files (images, attachments).
    """

    relpath: Path
    filename: str = "index.md"

    def as_posix(self) -> str:
        """Return the relative path as a POSIX string."""
        # ``Path('').as_posix()`` returns ``'.'``; we want the empty
        # string to render as the bare filename so the result is
        # ``"index.md"`` for a root-level page.
        joined = self.relpath.as_posix()
        if joined == ".":
            return self.filename
        return f"{joined}/{self.filename}"


def normalize_url_path(raw_path: str) -> str:
    """Return a stable, filesystem-safe path string derived from a URL path.

    Steps:

    1. ``urllib.parse.unquote`` to collapse percent escapes.
    2. Replace forbidden characters with ``_``.
    3. Re-encode each segment with :func:`urllib.parse.quote` using a
       conservative ``safe`` set so any character the OS rejects stays
       percent-encoded.
    4. Collapse ``//+`` → ``/`` and resolve ``.`` / ``..`` segments
       without escaping the prefix.
    5. Strip leading and trailing ``/``.

    The function never raises; an empty or pathological input collapses
    to the empty string.
    """
    if not raw_path:
        return ""
    # 1. unquote
    try:
        decoded = unquote(raw_path)
    except Exception:  # pragma: no cover - defensive
        decoded = raw_path
    # 2. NFKC normalisation so visually-equivalent sequences
    # (e.g. full-width slashes) collapse to the same path.
    decoded = unicodedata.normalize("NFKC", decoded)
    # 3. replace forbidden characters
    sanitized = "".join("_" if ch in _FORBIDDEN_SEGMENT_CHARS else ch for ch in decoded)
    # 4. split on '/' so we can re-encode each segment with the
    #    conservative safe set. This keeps ``/`` as a separator and
    #    percent-encodes anything else the OS would reject.
    raw_segments = [seg for seg in sanitized.split("/") if seg != ""]
    encoded_segments = [_encode_segment(seg) for seg in raw_segments if seg not in ("", ".")]
    # 5. resolve . and .. without escaping the prefix
    resolved = _resolve_dots(encoded_segments)
    return "/".join(resolved)


def _encode_segment(segment: str) -> str:
    if not segment:
        return ""
    if segment == "..":
        return ".."
    # Trim reserved device names and trailing dots/spaces (Windows hates them).
    base, dot, ext = segment.rpartition(".")
    has_ext = bool(dot and ext)
    stripped = base.rstrip(" .") if base else segment.rstrip(" .")
    candidate = f"{stripped}.{ext}" if has_ext else stripped
    if not candidate:
        candidate = "_"
    # Reserved device names are forbidden as a full filename (no ext).
    if not has_ext and candidate.upper() in _WINDOWS_RESERVED:
        candidate = f"_{candidate}"
    if len(candidate) > _MAX_SEGMENT_LEN:
        if has_ext:
            stem, ext2 = candidate[: -len(ext) - 1], ext
            keep = _MAX_SEGMENT_LEN - len(ext2) - 1
            candidate = (stem[:keep] if keep > 0 else "") + f".{ext2}"
        else:
            candidate = candidate[:_MAX_SEGMENT_LEN]
    # Re-encode with the conservative safe set so any char outside the
    # alphabet gets percent-encoded.
    return quote(candidate, safe=_SAFE_CHARS)


def _resolve_dots(segments: list[str]) -> list[str]:
    """Resolve ``.`` and ``..`` without escaping the prefix."""
    out: list[str] = []
    for seg in segments:
        if seg == "":
            continue
        if seg == ".":
            continue
        if seg == "..":
            if out:
                out.pop()
            continue
        out.append(seg)
    return out


def page_relpath(source_url: str, *, base_url: str | None = None) -> PageLayout:
    """Compute the relative path of ``source_url`` under ``out/{tech}/{version}/``.

    ``base_url``, if given, is stripped from the URL path so that
    ``https://actix.rs/docs/intro/`` with
    ``base_url="https://actix.rs"`` becomes ``docs/intro`` (not
    ``/docs/intro``). The query string and fragment are **always**
    ignored for layout purposes; the original URL is preserved in the
    frontmatter.

    Page-style extensions (``html``, ``htm``) are stripped from the
    leaf: ``/docs/intro.html`` becomes ``docs/intro`` so the output
    ``index.md`` lives in a directory of the same name. The original
    URL is still in the frontmatter.

    The function is pure and does not touch the filesystem.
    """
    if not source_url:
        return PageLayout(Path(""))
    try:
        parts = urlsplit(source_url)
    except ValueError:  # pragma: no cover - urlsplit is very permissive
        return PageLayout(Path(""))
    raw_path = parts.path or ""
    if base_url:
        try:
            base = urlsplit(base_url)
        except ValueError:  # pragma: no cover
            base = None
        if base is not None and base.path and base.path != "/":
            base_prefix = base.path.rstrip("/")
            if raw_path.startswith(base_prefix + "/"):
                raw_path = raw_path[len(base_prefix) :]
            elif raw_path == base_prefix:
                raw_path = ""
    normalized = normalize_url_path(raw_path)
    relpath = _strip_page_extension(normalized)
    return PageLayout(relpath=Path(relpath) if relpath else Path(""), filename="index.md")


# Page-style extensions that we strip from the leaf so the output
# ``index.md`` lives in a directory of the same name.
_PAGE_EXTENSIONS: Final[frozenset[str]] = frozenset({"html", "htm"})


def _strip_page_extension(path: str) -> str:
    if not path:
        return path
    # Only strip the last segment if it has a known page extension.
    if "/" not in path:
        leaf = path
    else:
        _head, leaf = path.rsplit("/", 1)
    if "." not in leaf:
        return path
    stem, _, ext = leaf.rpartition(".")
    if ext.lower() not in _PAGE_EXTENSIONS:
        return path
    if not stem:
        # ``/foo/.html`` — keep the dot, unusual case.
        return path
    if "/" not in path:
        return stem
    return f"{path.rsplit('/', 1)[0]}/{stem}"


def page_outpath(
    source_url: str,
    *,
    tech: str,
    version: str,
    out_root: Path,
    base_url: str | None = None,
) -> Path:
    """Compute the absolute path for a page's Markdown output.

    The returned path is always
    ``out_root / tech / version / relpath / index.md`` where
    ``relpath`` comes from :func:`page_relpath`.
    """
    if not tech:
        raise ValueError("tech must be a non-empty string")
    if not version:
        raise ValueError("version must be a non-empty string")
    if out_root is None:
        raise ValueError("out_root must be a Path")
    layout = page_relpath(source_url, base_url=base_url)
    return out_root / tech / version / layout.relpath / layout.filename


def adhoc_slug_for_url(source_url: str) -> str:
    """Produce a deterministic, filesystem-safe slug for an ad-hoc URL."""
    parsed = urlsplit(str(source_url))
    path = parsed.path.strip("/")
    if path:
        if path.endswith(".html"):
            path = path[:-5]
        elif path.endswith(".htm"):
            path = path[:-4]
        slug = path.replace("/", "-")
    else:
        host = parsed.netloc.split(":")[0].replace(".", "-")
        slug = host or "index"

    clean = "".join(c if c.isalnum() or c in ("-", "_") else "_" for c in slug)
    while "--" in clean:
        clean = clean.replace("--", "-")
    while "__" in clean:
        clean = clean.replace("__", "_")
    clean = clean.strip("-_")
    return clean[:120] or "index"


def adhoc_page_outpath(
    source_url: str,
    *,
    run_id: str,
    out_root: Path,
    suffix: str = ".md",
) -> Path:
    """Deterministic output path for ad-hoc runs: ``out_root/adhoc/<run_id>/<slug>.md``."""
    slug = adhoc_slug_for_url(source_url)
    return out_root / "adhoc" / run_id / f"{slug}{suffix}"


__all__ = [
    "PageLayout",
    "page_relpath",
    "page_outpath",
    "adhoc_slug_for_url",
    "adhoc_page_outpath",
    "normalize_url_path",
]
