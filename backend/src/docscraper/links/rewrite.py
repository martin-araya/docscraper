"""Rewrite internal links and (optionally) download images (Phase 12).

The rewriter is a pure-ish function over a Markdown body: it parses
``[text](url)`` and ``![alt](url)`` patterns, asks the
:class:`LinkMap` to resolve internal URLs, and emits the new path.

It is *idempotent*: running the rewriter twice on the same input
produces the same output. Image downloads (when ``image_mode='download'``)
are recorded in the ``assets`` table so re-runs reuse the same file.
"""

from __future__ import annotations

import hashlib
import logging
import os
import re
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import TYPE_CHECKING, Literal
from urllib.parse import urlsplit

from docscraper.core.models import Asset, new_id
from docscraper.links.link_map import LinkMap

if TYPE_CHECKING:
    from docscraper.http.client import HttpClient
    from docscraper.store import AssetRepository


logger = logging.getLogger(__name__)


# Regex matches both `[text](url)` and `![alt](url)` (the ``!`` is
# captured in group 1 if present). Group 2 captures the link text or
# the alt, group 3 the URL.
_LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)(?:\s+\"([^\"]*)\")?\)")
# Non-HTTP schemes we never rewrite.
_NON_HTTP_SCHEMES: frozenset[str] = frozenset(
    {"mailto", "tel", "javascript", "data", "sms", "ftp", "file"}
)


@dataclass(frozen=True)
class BrokenLink:
    """A link that the rewriter could not resolve."""

    raw_url: str
    reason: Literal["not_in_link_map", "anchor_missing", "unresolvable"]
    location: tuple[int, int] | None = None  # (line, col) — best effort


@dataclass(frozen=True)
class DownloadedImage:
    """Record of a successful image download (Phase 12, ``download`` mode)."""

    raw_url: str
    local_path: str
    sha256: str
    bytes: int


@dataclass(frozen=True)
class RewriteResult:
    """The output of :func:`rewrite_markdown`."""

    markdown: str
    internal_rewritten: int = 0
    external_left: int = 0
    anchors_resolved: int = 0
    broken_internal: list[BrokenLink] = field(default_factory=list)
    downloaded_images: list[DownloadedImage] = field(default_factory=list)


def rewrite_markdown(
    md: str,
    *,
    source_url: str,
    base_url: str | None,
    link_map: LinkMap,
    image_mode: Literal["absolute", "download"] = "absolute",
    asset_dir: Path | None = None,
    http: HttpClient | None = None,
    assets: AssetRepository | None = None,
    tech: str | None = None,
    version: str | None = None,
    from_md: Path | None = None,
) -> RewriteResult:
    """Rewrite a Markdown body in-place.

    Parameters
    ----------
    md:
        The Markdown body. Frontmatter (``---\\n…\\n---\\n``) is
        preserved verbatim — only the body is rewritten.
    source_url:
        The page's source URL, used to resolve relative URLs.
    base_url:
        The site's ``base_url`` (the same one used to build the
        ``link_map``); passed separately so the caller does not have
        to introspect the map.
    link_map:
        The :class:`LinkMap` to resolve internal URLs against.
    image_mode:
        ``"absolute"`` keeps the original ``src``; ``"download"``
        fetches the image via ``http`` and writes it under
        ``asset_dir`` keyed by ``sha256``.
    asset_dir, http, assets, tech, version:
        Required when ``image_mode='download'``. The asset is recorded
        in ``assets`` for idempotency.
    from_md:
        Absolute path of the MD file being rewritten. Used as the
        origin of the relative-path computation. If omitted, the
        function falls back to looking the source_url up in the
        link map; if not found, a placeholder is used (which is fine
        for tests but should be supplied in production).
    """
    if image_mode == "download" and (asset_dir is None or http is None):
        raise ValueError("image_mode='download' requires both asset_dir and http")
    body, prefix = _split_frontmatter(md)
    if from_md is None:
        from_md = _from_md_for_source_url(source_url, base_url, link_map)
    broken: list[BrokenLink] = []
    downloaded: list[DownloadedImage] = []
    internal_rewritten = 0
    external_left = 0
    anchors_resolved = 0

    def replace(match: re.Match[str]) -> str:
        nonlocal internal_rewritten, external_left, anchors_resolved
        is_image = match.group(1) == "!"
        text = match.group(2)
        url = match.group(3)
        title = match.group(4) or ""
        # Images are handled by the second pass (download or leave-
        # alone). The first pass only rewrites page-to-page links.
        if is_image:
            return match.group(0)
        # Anchor-only: leave alone (or canonicalise the fragment).
        if url.startswith("#"):
            new_url = _resolve_fragment(url, link_map, source_url, from_md)
            anchors_resolved += 1
            return _rebuild_link(is_image, text, new_url, title)
        # Non-HTTP: leave alone.
        if _is_non_http(url):
            external_left += 1
            return match.group(0)
        # Resolve relative URLs against the page's source URL so
        # ``../usage/index.md`` from ``/docs/intro/`` becomes
        # ``/docs/usage/index.md``.
        resolved_url = url
        if not url.startswith(("http://", "https://")):
            resolved_url = _resolve_relative_url(url, from_source_url=source_url)
        # Try to resolve against the link map.
        resolved = link_map.resolve(resolved_url, from_md=from_md)
        if resolved is None:
            # Could be a relative URL that didn't resolve, or an
            # external URL. Either way, leave it literal and count
            # it as "broken internal" only when it parses as a
            # same-host URL.
            if _looks_like_internal(url, base_url):
                broken.append(BrokenLink(raw_url=url, reason="not_in_link_map"))
            external_left += 1
            return match.group(0)
        new_url = resolved.relative_path
        if resolved.anchor:
            new_url = f"{new_url}#{resolved.anchor}"
            anchors_resolved += 1
        if new_url != url:
            internal_rewritten += 1
        else:
            external_left += 1  # rewritten to the same form
        return _rebuild_link(is_image, text, new_url, title)

    # Two passes: first rewrite links, then images (in ``download``
    # mode the image pass needs to be sequential per match because it
    # performs network I/O).
    new_body = _LINK_RE.sub(replace, body)

    if image_mode == "download":
        new_body = _LINK_RE.sub(
            lambda m: _maybe_download_image(
                m,
                from_md=from_md,
                base_url=base_url,
                asset_dir=asset_dir,  # type: ignore[arg-type]
                http=http,  # type: ignore[arg-type]
                assets=assets,
                tech=tech,
                version=version,
                broken=broken,
                downloaded=downloaded,
            ),
            new_body,
        )

    return RewriteResult(
        markdown=prefix + new_body,
        internal_rewritten=internal_rewritten,
        external_left=external_left,
        anchors_resolved=anchors_resolved,
        broken_internal=broken,
        downloaded_images=downloaded,
    )


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _split_frontmatter(md: str) -> tuple[str, str]:
    """Return ``(body, prefix)`` where ``prefix`` is the frontmatter block
    (or ``""`` if absent). The prefix is restored verbatim on output.
    """
    if not md.startswith("---\n"):
        return md, ""
    end = md.find("\n---\n", 4)
    if end == -1:
        return md, ""
    return md[end + 5 :], md[: end + 5]


def _from_md_for_source_url(
    source_url: str,
    base_url: str | None,
    link_map: LinkMap,
) -> Path:
    """Return a synthetic ``from_md`` for the relative-path computation.

    The rewriter is normally called per page, with the caller
    providing the real ``from_md`` (the absolute path of the page's
    MD). When the caller omits it, this helper provides a fallback
    based on the link map.
    """
    target = link_map.get(source_url)
    if target is not None:
        return target
    if link_map.pages:
        first = next(iter(link_map.pages.values()))
        return first
    return Path("/placeholder/index.md")


def _rebuild_link(is_image: bool, text: str, url: str, title: str) -> str:
    title_part = f' "{title}"' if title else ""
    prefix = "!" if is_image else ""
    return f"{prefix}[{text}]({url}{title_part})"


def _resolve_fragment(raw: str, link_map: LinkMap, source_url: str, from_md: Path) -> str:
    """Resolve a ``#x`` fragment to the canonical id on the current page."""
    fragment = raw[1:]
    # The current page's canonical anchor is whatever the link map
    # has for it; if the page isn't in the map, the fragment is
    # already canonical.
    target = link_map.get(source_url)
    if target is None or target != from_md:
        return raw
    return f"#{link_map.resolve_anchor(from_md, fragment)}"


def _is_non_http(url: str) -> bool:
    if url.startswith("//"):
        return False
    if ":" not in url:
        return False
    scheme = url.split(":", 1)[0].lower()
    return scheme in _NON_HTTP_SCHEMES


def _resolve_relative_url(url: str, *, from_source_url: str) -> str:
    """Resolve a relative URL against the page's source URL."""
    from urllib.parse import urljoin

    return urljoin(from_source_url, url)


def _looks_like_internal(url: str, base_url: str | None) -> bool:
    if not base_url:
        return False
    try:
        target = urlsplit(url)
    except ValueError:
        return False
    if not target.scheme:
        # Relative URL — treat as internal if the link_map didn't have it.
        return True
    try:
        base = urlsplit(base_url)
    except ValueError:
        return False
    if target.scheme.lower() != base.scheme.lower():
        return False
    return (target.netloc or "").lower() == (base.netloc or "").lower()


def _maybe_download_image(
    match: re.Match[str],
    *,
    from_md: Path,
    base_url: str | None,
    asset_dir: Path,
    http: HttpClient,
    assets: AssetRepository | None,
    tech: str | None,
    version: str | None,
    broken: list[BrokenLink],
    downloaded: list[DownloadedImage],
) -> str:
    """Image pass: download the asset if it's an ``![]()`` with an HTTP src."""
    is_image = match.group(1) == "!"
    if not is_image:
        return match.group(0)
    text = match.group(2)
    url = match.group(3)
    title = match.group(4) or ""
    if _is_non_http(url) or url.startswith("#"):
        return match.group(0)
    # Already rewritten local asset or relative file path
    if "_assets/" in url or url.startswith((".", "/_assets")):
        return match.group(0)
    # Relative URL — resolve against the current page's host.
    full_url = url
    if not url.startswith(("http://", "https://")):
        if base_url:
            from urllib.parse import urljoin

            full_url = urljoin(base_url, url)
        else:
            return match.group(0)
    # Idempotency: if the asset is already known, reuse it.
    if assets is not None and tech and version:
        existing = assets.find_by_url(tech, version, full_url)
        if existing is not None:
            new_src = _relative_asset_path(from_md, Path(existing.local_path))
            downloaded.append(
                DownloadedImage(
                    raw_url=full_url,
                    local_path=existing.local_path,
                    sha256=existing.sha256,
                    bytes=existing.bytes,
                )
            )
            return _rebuild_link(True, text, new_src, title)
    # Download the asset.
    try:
        resp = http.fetch_sync(full_url, headers=None)
    except Exception as exc:  # pragma: no cover - depends on http
        logger.warning("image download failed: %s: %s", full_url, exc)
        broken.append(BrokenLink(raw_url=full_url, reason="unresolvable"))
        return match.group(0)
    if resp.status != 200 or not resp.body:
        broken.append(BrokenLink(raw_url=full_url, reason="unresolvable"))
        return match.group(0)
    body = resp.body
    sha = hashlib.sha256(body).hexdigest()
    ext = _guess_extension(resp.content_type, full_url)
    target = asset_dir / f"{sha}{ext}"
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        target.write_bytes(body)
    # Record in the assets table for idempotency.
    if assets is not None and tech and version:
        asset = Asset(
            id=new_id(),
            tech=tech,
            version=version,
            source_url=full_url,  # type: ignore[arg-type]
            local_path=str(target),
            sha256=sha,
            bytes=len(body),
            content_type=resp.content_type,
            downloaded_at=datetime.now(UTC),
        )
        try:
            stored = assets.upsert(asset)
            target_path = Path(stored.local_path)
        except Exception:  # pragma: no cover - defensive
            target_path = target
    else:
        target_path = target
    new_src = _relative_asset_path(from_md, target_path)
    downloaded.append(
        DownloadedImage(
            raw_url=full_url,
            local_path=str(target_path),
            sha256=sha,
            bytes=len(body),
        )
    )
    return _rebuild_link(True, text, new_src, title)


def _guess_extension(content_type: str | None, url: str) -> str:
    if content_type:
        ct = content_type.split(";")[0].strip().lower()
        mapping = {
            "image/png": ".png",
            "image/jpeg": ".jpg",
            "image/jpg": ".jpg",
            "image/gif": ".gif",
            "image/webp": ".webp",
            "image/svg+xml": ".svg",
            "image/x-icon": ".ico",
        }
        if ct in mapping:
            return mapping[ct]
    # Fallback: use the URL's last segment.
    try:
        parts = urlsplit(url)
        path = parts.path
    except ValueError:
        return ""
    if "." in path.split("/")[-1]:
        return "." + path.rsplit(".", 1)[-1].lower()
    return ""


def _relative_asset_path(from_md: Path, asset_path: Path) -> str:
    """POSIX path from the MD file to the asset file.

    Both ``from_md`` and ``asset_path`` are absolute. The function
    computes the relative path using ``os.path.relpath`` (which knows
    how to walk up the tree) and returns it in POSIX form.
    """
    rel = os.path.relpath(str(asset_path), str(from_md.parent))
    return Path(rel).as_posix()


__all__ = [
    "BrokenLink",
    "DownloadedImage",
    "RewriteResult",
    "rewrite_markdown",
]
