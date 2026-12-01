"""File-based link discoverer and parsers for .txt, .md, and direct URLs.

Fase 62: Parser e ingesta de enlaces desde archivos (.txt, .md) y URLs directas.
Supports line-by-line .txt parsing with comments and inline parameters,
Markdown link extraction ([text](url), autolinks, reference links, raw URLs),
direct URLs, canonicalization, deduplication, and error diagnostics.
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from docscraper.core.models import SiteConfig
from docscraper.discover.normalize import normalize_url
from docscraper.discover.types import DiscoveredUrl, DiscovererResult
from docscraper.http.client import HttpClient

# Supported web schemes
VALID_SCHEMES = frozenset({"http", "https"})

# Regex for inline bracket parameters e.g. [tech=react] [priority=1.0]
_PARAM_PATTERN = re.compile(r"\[([a-zA-Z0-9_-]+)=([^\]]+)\]")

# Regex for Markdown inline links: [label](url "optional title")
_MD_INLINE_LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)(?:\s+[\"']([^\"']*)[\"'])?\)")

# Regex for Markdown autolinks: <http://...>
_MD_AUTOLINK = re.compile(r"<(https?://[^>]+)>")

# Regex for Markdown reference links: [ref_id]: http://... "optional title"
_MD_REF_LINK = re.compile(r"^\[([^\]]+)\]:\s*([^\s]+)(?:\s+[\"']([^\"']*)[\"'])?", re.MULTILINE)

# Regex for raw URLs in plain text: http(s)://...
_RAW_URL_PATTERN = re.compile(r"\bhttps?://[a-zA-Z0-9\-._~:/?#\[\]@!$&'()*+,;=%]+[a-zA-Z0-9/_~#]")


@dataclass(frozen=True)
class ParsedLink:
    """A validated, canonicalized URL extracted from an input source."""

    url: str
    raw_url: str
    label: str | None = None
    line_number: int | None = None
    source_file: str | None = None
    params: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class FileLinkParseError:
    """An error encountered while parsing a line or link."""

    raw_line: str
    line_number: int | None
    error: str
    source_file: str | None = None


@dataclass
class FileLinkParseResult:
    """Result of parsing links from a text, markdown, or URL source."""

    links: list[ParsedLink] = field(default_factory=list)
    errors: list[FileLinkParseError] = field(default_factory=list)
    total_lines_read: int = 0
    duplicates_dropped: int = 0

    @property
    def valid_count(self) -> int:
        return len(self.links)

    @property
    def error_count(self) -> int:
        return len(self.errors)


def _validate_and_canonicalize_url(
    url_candidate: str,
    base_url: str | None = None,
) -> tuple[str | None, str | None]:
    """Validate a URL candidate and return (canonical_url, error_message).

    Returns (canonical_url, None) if valid, or (None, reason) if invalid.
    """
    candidate = url_candidate.strip()
    if not candidate:
        return None, "Empty URL"

    # Reject non-web protocols immediately
    lower = candidate.lower()
    for forbidden in ("mailto:", "tel:", "javascript:", "data:", "ftp:"):
        if lower.startswith(forbidden):
            return None, f"Unsupported scheme in URL: {forbidden[:-1]}"

    # Reject pure fragments
    if candidate.startswith("#"):
        return None, "Local anchor link"

    # Normalize/resolve against base_url if given
    try:
        canonical = normalize_url(candidate, base=base_url)
    except Exception as exc:
        return None, f"Malformed URL syntax: {exc}"

    parts = urlsplit(canonical)
    if parts.scheme not in VALID_SCHEMES:
        return None, f"Invalid scheme '{parts.scheme}' (only http and https are supported)"
    if not parts.netloc:
        return None, "Missing host/network location"

    return canonical, None


def parse_txt_links(
    content: str,
    *,
    source_file: str | None = None,
    base_url: str | None = None,
) -> FileLinkParseResult:
    """Parse links line-by-line from plain text (.txt).

    Lines starting with '#' are ignored as comments. Blank lines are skipped.
    Inline comments after a space (e.g. `https://foo.com # comment`) are stripped.
    Inline parameters in bracket notation (e.g. `[tech=react]`) are extracted.
    Duplicates are dropped while preserving original appearance order.
    """
    result = FileLinkParseResult()
    seen: set[str] = set()
    lines = content.splitlines()
    result.total_lines_read = len(lines)

    for line_idx, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("#"):
            continue

        # Extract parameters like [tech=react] [priority=1.0]
        params: dict[str, str] = {}
        for m in _PARAM_PATTERN.finditer(line):
            params[m.group(1)] = m.group(2).strip()

        # Remove parameter brackets from line to get the URL part
        cleaned_line = _PARAM_PATTERN.sub("", line).strip()

        # Handle comments at the end of the line (must have whitespace before '#')
        # We do not strip '#' if it is part of the URL path/fragment directly attached.
        if " #" in cleaned_line:
            cleaned_line = cleaned_line.split(" #", 1)[0].strip()

        # Also support whitespace separation: take first token as URL, rest as optional label/comment
        tokens = cleaned_line.split(maxsplit=1)
        if not tokens:
            continue

        url_token = tokens[0]
        label = tokens[1].strip() if len(tokens) > 1 else None

        canonical, err = _validate_and_canonicalize_url(url_token, base_url=base_url)
        if err is not None:
            result.errors.append(
                FileLinkParseError(
                    raw_line=raw_line,
                    line_number=line_idx,
                    error=err,
                    source_file=source_file,
                )
            )
            continue

        assert canonical is not None
        if canonical in seen:
            result.duplicates_dropped += 1
            continue

        seen.add(canonical)
        result.links.append(
            ParsedLink(
                url=canonical,
                raw_url=url_token,
                label=label,
                line_number=line_idx,
                source_file=source_file,
                params=params,
            )
        )

    return result


def _find_line_number(source_text: str, match_start: int) -> int:
    """Calculate 1-indexed line number of a character offset in text."""
    return source_text.count("\n", 0, match_start) + 1


def parse_md_links(
    content: str,
    *,
    source_file: str | None = None,
    base_url: str | None = None,
    ignore_code_blocks: bool = True,
) -> FileLinkParseResult:
    """Parse links from Markdown text (.md).

    Extracts:
    - Standard inline links: `[label](url)`
    - Autolinks: `<url>`
    - Reference definition links: `[id]: url`
    - Raw URLs in plain text

    Excludes URLs inside code blocks (fenced ```...``` and inline code) when
    `ignore_code_blocks` is True. Excludes local anchors (#section) and non-web
    schemes (mailto:, etc.).
    """
    result = FileLinkParseResult()
    seen: set[str] = set()
    lines = content.splitlines()
    result.total_lines_read = len(lines)

    # Pre-mask fenced code blocks to avoid extracting URLs inside code samples
    masked_content = content
    if ignore_code_blocks:
        # Mask triple backtick fenced code blocks
        def _mask_block(m: re.Match[str]) -> str:
            # Replace non-newline chars with space to keep line numbers intact
            return re.sub(r"[^\n]", " ", m.group(0))

        masked_content = re.sub(r"```[\s\S]*?```", _mask_block, content)
        masked_content = re.sub(r"`[^`\n]+`", _mask_block, masked_content)

    # 1. Inline links: [label](url)
    for m in _MD_INLINE_LINK.finditer(masked_content):
        label = m.group(1).strip() or None
        raw_url = m.group(2).strip()
        line_num = _find_line_number(content, m.start())

        canonical, err = _validate_and_canonicalize_url(raw_url, base_url=base_url)
        if err is not None:
            # If it's a local anchor or non-web scheme, skip anchor or record error
            if err != "Local anchor link":
                result.errors.append(
                    FileLinkParseError(
                        raw_line=m.group(0),
                        line_number=line_num,
                        error=err,
                        source_file=source_file,
                    )
                )
            continue

        assert canonical is not None
        if canonical in seen:
            result.duplicates_dropped += 1
            continue

        seen.add(canonical)
        result.links.append(
            ParsedLink(
                url=canonical,
                raw_url=raw_url,
                label=label,
                line_number=line_num,
                source_file=source_file,
            )
        )

    # 2. Reference definitions: [ref]: url
    for m in _MD_REF_LINK.finditer(masked_content):
        label = m.group(1).strip()
        raw_url = m.group(2).strip()
        line_num = _find_line_number(content, m.start())

        canonical, err = _validate_and_canonicalize_url(raw_url, base_url=base_url)
        if err is not None:
            if err != "Local anchor link":
                result.errors.append(
                    FileLinkParseError(
                        raw_line=m.group(0),
                        line_number=line_num,
                        error=err,
                        source_file=source_file,
                    )
                )
            continue

        assert canonical is not None
        if canonical in seen:
            result.duplicates_dropped += 1
            continue

        seen.add(canonical)
        result.links.append(
            ParsedLink(
                url=canonical,
                raw_url=raw_url,
                label=label,
                line_number=line_num,
                source_file=source_file,
            )
        )

    # 3. Autolinks: <https://...>
    for m in _MD_AUTOLINK.finditer(masked_content):
        raw_url = m.group(1).strip()
        line_num = _find_line_number(content, m.start())

        canonical, err = _validate_and_canonicalize_url(raw_url, base_url=base_url)
        if err is not None:
            result.errors.append(
                FileLinkParseError(
                    raw_line=m.group(0),
                    line_number=line_num,
                    error=err,
                    source_file=source_file,
                )
            )
            continue

        assert canonical is not None
        if canonical in seen:
            result.duplicates_dropped += 1
            continue

        seen.add(canonical)
        result.links.append(
            ParsedLink(
                url=canonical,
                raw_url=raw_url,
                label=None,
                line_number=line_num,
                source_file=source_file,
            )
        )

    # 4. Raw URLs in remaining text
    for m in _RAW_URL_PATTERN.finditer(masked_content):
        raw_url = m.group(0).strip()
        line_num = _find_line_number(content, m.start())

        canonical, err = _validate_and_canonicalize_url(raw_url, base_url=base_url)
        if err is not None:
            continue

        assert canonical is not None
        if canonical in seen:
            continue

        seen.add(canonical)
        result.links.append(
            ParsedLink(
                url=canonical,
                raw_url=raw_url,
                label=None,
                line_number=line_num,
                source_file=source_file,
            )
        )

    return result


def parse_direct_urls(
    urls: Sequence[str],
    *,
    base_url: str | None = None,
) -> FileLinkParseResult:
    """Parse and validate a sequence of direct URL strings."""
    result = FileLinkParseResult()
    seen: set[str] = set()
    result.total_lines_read = len(urls)

    for idx, raw_url in enumerate(urls, start=1):
        clean = raw_url.strip()
        if not clean:
            continue
        canonical, err = _validate_and_canonicalize_url(clean, base_url=base_url)
        if err is not None:
            result.errors.append(
                FileLinkParseError(
                    raw_line=raw_url,
                    line_number=idx,
                    error=err,
                )
            )
            continue

        assert canonical is not None
        if canonical in seen:
            result.duplicates_dropped += 1
            continue

        seen.add(canonical)
        result.links.append(
            ParsedLink(
                url=canonical,
                raw_url=clean,
                line_number=idx,
            )
        )

    return result


def parse_links_source(
    source: str | Path,
    content: str | None = None,
    *,
    base_url: str | None = None,
) -> FileLinkParseResult:
    """Unified entry point to parse links from a file path, markdown document, or URL.

    - If ``source`` is an HTTP/HTTPS URL, it parses it as a direct URL.
    - If ``source`` is a file path:
      - Ends with ``.md`` or ``.markdown``: uses :func:`parse_md_links`.
      - Otherwise: uses :func:`parse_txt_links`.
    """
    source_str = str(source).strip()

    # Direct URL
    if source_str.startswith("http://") or source_str.startswith("https://"):
        return parse_direct_urls([source_str], base_url=base_url)

    # Path or content provided
    path = Path(source_str) if source_str != "-" else None
    if content is None:
        if path is None:
            import sys

            content = sys.stdin.read()
        else:
            if not path.exists():
                res = FileLinkParseResult()
                res.errors.append(
                    FileLinkParseError(
                        raw_line=str(path),
                        line_number=None,
                        error=f"File not found: {path}",
                        source_file=str(path),
                    )
                )
                return res
            content = path.read_text(encoding="utf-8")

    source_name = str(path) if path is not None else "stdin"
    if not content.strip():
        res = FileLinkParseResult()
        res.errors.append(
            FileLinkParseError(
                raw_line="",
                line_number=None,
                error=f"File is empty: {source_name}" if path is not None else "Input is empty",
                source_file=source_name,
            )
        )
        return res

    lower_name = (path.name.lower() if path else "").strip()
    if lower_name.endswith(".md") or lower_name.endswith(".markdown"):
        parsed = parse_md_links(content, source_file=source_name, base_url=base_url)
    else:
        parsed = parse_txt_links(content, source_file=source_name, base_url=base_url)

    if parsed.valid_count == 0 and not parsed.errors:
        parsed.errors.append(
            FileLinkParseError(
                raw_line="",
                line_number=None,
                error=f"No valid links found in source: {source_name}",
                source_file=source_name,
            )
        )
    return parsed


class FileLinkDiscoverer:
    """Discoverer implementation that reads seeds from .txt, .md, or direct URLs.

    Satisfies the :class:`docscraper.discover.base.Discoverer` protocol.
    """

    name = "file_links"

    def __init__(
        self,
        sources: Sequence[str | Path] = (),
        urls: Sequence[str] = (),
        *,
        base_url: str | None = None,
    ) -> None:
        self.sources = list(sources)
        self.urls = list(urls)
        self.base_url = base_url

    async def discover(self, site: SiteConfig, http: HttpClient) -> DiscovererResult:
        """Discover URLs from configured files, direct URLs, or site.start_urls."""
        result = DiscovererResult()

        # 1. Parse configured sources (files)
        for src in self.sources:
            parse_res = parse_links_source(src, base_url=self.base_url or str(site.base_url))
            for pl in parse_res.links:
                result.add(DiscoveredUrl(url=pl.url, sources=(self.name,)))
            for err in parse_res.errors:
                result.warnings.append(
                    f"[{self.name}] Error in {err.source_file or src}:{err.line_number}: {err.error}"
                )

        # 2. Parse direct URLs
        if self.urls:
            parse_res = parse_direct_urls(self.urls, base_url=self.base_url or str(site.base_url))
            for pl in parse_res.links:
                result.add(DiscoveredUrl(url=pl.url, sources=(self.name,)))
            for err in parse_res.errors:
                result.warnings.append(
                    f"[{self.name}] Error in URL list:{err.line_number}: {err.error}"
                )

        # 3. If no custom sources configured, check site.extra["link_files"]
        extra_files: Any = site.extra.get("link_files") if hasattr(site, "extra") else None
        if isinstance(extra_files, (list, tuple)):
            for ef in extra_files:
                parse_res = parse_links_source(
                    str(ef), base_url=self.base_url or str(site.base_url)
                )
                for pl in parse_res.links:
                    result.add(DiscoveredUrl(url=pl.url, sources=(self.name,)))
                for err in parse_res.errors:
                    result.warnings.append(
                        f"[{self.name}] Error in {ef}:{err.line_number}: {err.error}"
                    )

        if not result.urls and not self.sources and not self.urls and not extra_files:
            # Fall back to site.start_urls if any
            for su in site.start_urls:
                norm = normalize_url(str(su))
                result.add(DiscoveredUrl(url=norm, sources=(self.name,)))

        return result


def combine_link_sources(
    sources: Sequence[str],
    *,
    base_url: str | None = None,
) -> FileLinkParseResult:
    """Parse several sources and merge them with URL-level deduplication."""
    combined = FileLinkParseResult()
    seen_urls: set[str] = set()
    for src in sources:
        res = parse_links_source(src, base_url=base_url)
        combined.total_lines_read += res.total_lines_read
        combined.errors.extend(res.errors)
        for link in res.links:
            if link.url in seen_urls:
                combined.duplicates_dropped += 1
                continue
            seen_urls.add(link.url)
            combined.links.append(link)
        combined.duplicates_dropped += res.duplicates_dropped
    return combined


__all__ = [
    "VALID_SCHEMES",
    "FileLinkDiscoverer",
    "FileLinkParseError",
    "FileLinkParseResult",
    "ParsedLink",
    "combine_link_sources",
    "parse_direct_urls",
    "parse_links_source",
    "parse_md_links",
    "parse_txt_links",
]
