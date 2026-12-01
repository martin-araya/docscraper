"""llms.txt discoverer: GET ``/llms.txt`` and ``/llms-full.txt``, extract URLs.

The body of an ``llms.txt`` is plain text or markdown listing all
LLM-relevant URLs on a site. We extract any ``http(s)://...`` string
from the body and add it to the result.
"""

from __future__ import annotations

import re

from docscraper.core.models import SiteConfig
from docscraper.discover.normalize import normalize_url
from docscraper.discover.types import DiscoveredUrl, DiscovererResult
from docscraper.http.client import HttpClient

_URL_RE = re.compile(r"https?://\S+")


class LlmsTxtDiscoverer:
    """Fetch and parse the ``llms.txt`` and ``llms-full.txt`` files."""

    name = "llms_txt"

    PATHS: tuple[str, ...] = ("/llms.txt", "/llms-full.txt")

    async def discover(self, site: SiteConfig, http: HttpClient) -> DiscovererResult:
        result = DiscovererResult()
        base = str(site.base_url).rstrip("/")
        for path in self.PATHS:
            url = base + path
            try:
                resp = await http.fetch(url)
            except Exception as exc:
                result.warnings.append(f"llms_txt: GET {url} failed: {exc}")
                continue
            if resp.status == 404 or resp.body is None:
                result.warnings.append(f"llms_txt: {url} missing or empty")
                continue
            if resp.status != 200:
                result.warnings.append(f"llms_txt: {url} returned status {resp.status}")
                continue
            for raw in _URL_RE.findall(resp.body.decode("utf-8", errors="replace")):
                # Strip common trailing punctuation that isn't part of the URL
                # (markdown links like ``[Home](http://x/)`` leave a trailing
                # ``)`` after the URL).
                cleaned = _strip_trailing_punct(raw)
                norm = normalize_url(cleaned)
                if not norm.startswith(("http://", "https://")):
                    continue
                result.add(DiscoveredUrl(url=norm, sources=(self.name,)))
        return result


def _strip_trailing_punct(url: str) -> str:
    """Strip trailing punctuation that isn't a valid URL char.

    Mirrors a small subset of WHATWG URL parser behaviour: ``.``, ``,``,
    ``;``, ``:``, ``!``, ``?`` are always removed. Parentheses are
    balanced — a trailing ``)`` without a matching ``(`` is removed; a
    balanced pair is kept. The whole loop runs until no more chars are
    removed, so a ``?)`` or ``.,`` at the end is fully stripped.
    """
    end = len(url)
    changed = True
    while changed and end > 0:
        changed = False
        if url[end - 1] in ".,;:!?":
            end -= 1
            changed = True
        if end > 0 and url[end - 1] == ")":
            opens = url[:end].count("(")
            closes = url[:end].count(")")
            if closes > opens:
                end -= 1
                changed = True
    return url[:end]


__all__ = ["LlmsTxtDiscoverer"]
