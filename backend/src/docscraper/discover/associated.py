"""Associated documentation link discovery and crawler.

Given one or more seed documentation URLs (e.g. from url-list.txt),
this module identifies the documentation structure, resolves the
associated site adapter/configuration, and discovers all in-scope
documentation links via sitemaps, llms.txt, and navigation crawling.
"""

from __future__ import annotations

import logging
from collections.abc import Sequence
from typing import TypedDict
from urllib.parse import urljoin, urlsplit

from docscraper.core.config import load_settings
from docscraper.core.models import SiteConfig
from docscraper.discover.normalize import normalize_url
from docscraper.discover.pipeline import DiscovererPipeline
from docscraper.extract.generic import GenericAdapter
from docscraper.http.client import HttpClient
from docscraper.http.config import HttpConfig

logger = logging.getLogger("docscraper.discover.associated")


def _matches_seed(u: str, netloc: str, path: str, seed_url: str) -> bool:
    """Return True if url matches the documentation scope of seed_url."""
    if "actix.rs" in netloc:
        return "/docs" in u
    if "angular.dev" in netloc:
        doc_keywords = (
            "/overview",
            "/guide",
            "/api",
            "/tutorials",
            "/reference",
            "/tools",
            "/best-practices",
            "/extended-diagnostics",
            "/ecosystem",
            "/errors",
        )
        return any(k in u for k in doc_keywords)
    if "astral.sh" in netloc and ("uv" in path or "/uv" in seed_url):
        return "/uv/" in u
    if "astral.sh" in netloc and ("ruff" in path or "/ruff" in seed_url or "ruff.rs" in seed_url):
        return "/ruff/" in u
    if "ruff.rs" in netloc:
        return "/ruff/" in u or "ruff" in u
    if "react.dev" in netloc:
        if "/reference" in path:
            return "/reference" in u
        return "/learn" in u or "/reference" in u
    if "nextjs.org" in netloc:
        return "/docs" in u
    if "robyn.tech" in netloc:
        if "/documentation/en" in path:
            return "/documentation/en" in u
        return "/documentation" in u
    if "swift.org" in netloc:
        return "/documentation" in u
    if "biomejs.dev" in netloc:
        non_doc = ("/blog/rss.xml", "/chat", "/playground", "/enterprise")
        return not any(x in u for x in non_doc)
    if "prettier.io" in netloc:
        return "/docs" in u
    if "typescriptlang.org" in netloc:
        return "/docs" in u or "/tsconfig" in u
    if "notion.com" in netloc:
        if "/reference" in path:
            return "/reference" in u
        return True
    if "micronaut.io" in netloc:
        scope_prefix = path.rstrip("/")
        if not scope_prefix:
            return True
        return urlsplit(u).path.startswith(scope_prefix)
    if "openrouter.ai" in netloc:
        return "/docs" in u
    scope_prefix = path.rstrip("/")
    return urlsplit(u).path.startswith(scope_prefix)


def filter_urls_for_seed(seed_url: str, urls: Sequence[str]) -> list[str]:
    """Filter discovered URLs to only those associated with the seed documentation section."""
    normalized_seed = normalize_url(seed_url)
    parts = urlsplit(normalized_seed)
    netloc = parts.netloc.lower().removeprefix("www.")
    path = parts.path

    matched: list[str] = []
    seen: set[str] = set()

    for u in urls:
        norm = normalize_url(u)
        if norm in seen:
            continue
        if _matches_seed(norm, netloc, path, seed_url):
            seen.add(norm)
            matched.append(norm)

    # Ensure seed itself is in the list
    if normalized_seed not in seen and _matches_seed(normalized_seed, netloc, path, seed_url):
        matched.insert(0, normalized_seed)

    return matched


async def _extract_seed_page_links(seed_url: str, http: HttpClient) -> list[str]:
    """Extract in-scope navigation links directly from the seed page's HTML."""
    try:
        resp = await http.fetch(seed_url)
        if not resp.ok or not resp.body:
            return []
        from selectolax.lexbor import LexborHTMLParser

        html = resp.body.decode("utf-8", errors="replace")

        # Detect client-side meta-refresh or location.replace redirects
        import re

        redir_target: str | None = None
        m_refresh = re.search(
            r'<meta[^>]+http-equiv=["\']refresh["\'][^>]+content=["\'][^;]*;\s*url=([^"\']+)["\']',
            html,
            re.IGNORECASE,
        )
        if m_refresh:
            redir_target = urljoin(seed_url, m_refresh.group(1).strip())
        else:
            m_loc = re.search(
                r'(?:location\.replace|window\.location(?:\.href)?\s*=)\s*\(?["\']([^"\']+)["\']',
                html,
            )
            if m_loc:
                redir_target = urljoin(seed_url, m_loc.group(1).strip())

        effective_seed = seed_url
        if redir_target and redir_target != seed_url:
            resp_redir = await http.fetch(redir_target)
            if resp_redir.ok and resp_redir.body:
                html = resp_redir.body.decode("utf-8", errors="replace")
                effective_seed = redir_target

        tree = LexborHTMLParser(html)
        parsed = urlsplit(seed_url)
        netloc = parsed.netloc.lower().removeprefix("www.")
        path = parsed.path.rstrip("/")

        NON_DOC_EXTS = (
            ".xml",
            ".rss",
            ".atom",
            ".json",
            ".zip",
            ".tar",
            ".gz",
            ".tgz",
            ".png",
            ".jpg",
            ".jpeg",
            ".gif",
            ".svg",
            ".ico",
            ".webp",
            ".pdf",
            ".exe",
            ".dmg",
            ".pkg",
            ".deb",
            ".rpm",
            ".mp4",
            ".mp3",
        )
        NON_DOC_PATHS = ("/chat", "/discord", "/slack", "/rss", "/feed", "/atom.xml")

        discovered: list[str] = [normalize_url(seed_url)]
        seen: set[str] = {normalize_url(seed_url)}
        for a in tree.css("a[href]"):
            href = (a.attributes.get("href") or "").strip()
            if not href or href.startswith(("#", "javascript:", "mailto:")):
                continue
            abs_url = normalize_url(href, base=effective_seed)
            if abs_url in seen:
                continue
            u = urlsplit(abs_url)
            u_netloc = u.netloc.lower().removeprefix("www.")
            if any(u.path.lower().endswith(ext) for ext in NON_DOC_EXTS):
                continue
            if any(
                u.path.lower() == p or u.path.lower().startswith(p + "/") for p in NON_DOC_PATHS
            ):
                continue
            if u_netloc == netloc and (not path or u.path == path or u.path.startswith(path + "/")):
                seen.add(abs_url)
                discovered.append(abs_url)

        # If seed is a landing page or yielded few links, explore primary documentation entry points
        if not path or path == "/" or len(discovered) < 30:
            doc_keywords = (
                "/guides/getting-started",
                "/guides/",
                "/guide/",
                "/docs/",
                "/documentation/",
                "/learn/",
                "/overview",
                "/introduction/",
                "/reference/",
            )
            entry_candidates = [
                d
                for d in discovered
                if urlsplit(d).netloc.lower().removeprefix("www.") == netloc
                and any(k in urlsplit(d).path for k in doc_keywords)
            ]
            for entry_url in entry_candidates[:2]:
                try:
                    e_resp = await http.fetch(entry_url)
                    if e_resp.ok and e_resp.body:
                        e_tree = LexborHTMLParser(e_resp.body.decode("utf-8", errors="replace"))
                        for ea in e_tree.css("a[href]"):
                            e_href = (ea.attributes.get("href") or "").strip()
                            if not e_href or e_href.startswith(("#", "javascript:", "mailto:")):
                                continue
                            e_abs = normalize_url(e_href, base=entry_url)
                            if e_abs in seen:
                                continue
                            eu = urlsplit(e_abs)
                            eu_netloc = eu.netloc.lower().removeprefix("www.")
                            if eu_netloc != netloc:
                                continue
                            if any(eu.path.lower().endswith(ext) for ext in NON_DOC_EXTS):
                                continue
                            if any(
                                eu.path.lower() == p or eu.path.lower().startswith(p + "/")
                                for p in NON_DOC_PATHS
                            ):
                                continue
                            seen.add(e_abs)
                            discovered.append(e_abs)
                except Exception:
                    pass

        # If static HTML yields 1 or 0 links and site is an SPA, extract via DocC or RenderClient
        if len(discovered) <= 1 and http.needs_js(seed_url, resp.body):
            # 1. Try DocC JSON endpoints (Apple / Swift DocC SPAs)
            base_prefix = "/latest" if "/latest" in parsed.path else ""
            doc_subpath = parsed.path.replace("/latest", "").strip("/")
            candidates = [
                f"{base_prefix}/data/{doc_subpath}.json"
                if doc_subpath
                else f"{base_prefix}/data/documentation.json",
                f"{base_prefix}/data/documentation.json",
                f"/data/{doc_subpath}.json" if doc_subpath else "/data/documentation.json",
                "/data/documentation.json",
            ]
            for cand in candidates:
                try:
                    import json

                    cand_url = urljoin(seed_url, cand)
                    d_resp = await http.fetch(cand_url)
                    if d_resp.ok and d_resp.body:
                        data = json.loads(d_resp.body.decode("utf-8"))
                        refs = data.get("references", {})
                        for _ref_id, ref_val in refs.items():
                            ref_url = ref_val.get("url")
                            if ref_url and ref_url.startswith("/"):
                                full_rel = (
                                    f"{base_prefix}{ref_url}"
                                    if base_prefix and not ref_url.startswith(base_prefix)
                                    else ref_url
                                )
                                abs_url = normalize_url(urljoin(seed_url, full_rel))
                                u = urlsplit(abs_url)
                                ref_netloc = u.netloc.lower().removeprefix("www.")
                                if (
                                    ref_netloc == netloc
                                    and abs_url not in seen
                                    and (
                                        not path
                                        or u.path == path
                                        or u.path.startswith(path + "/")
                                        or path in u.path
                                    )
                                ):
                                    seen.add(abs_url)
                                    discovered.append(abs_url)
                        if len(discovered) > 1:
                            break
                except Exception:
                    pass

            # 2. Generic SPA fallback via Playwright RenderClient
            if len(discovered) <= 1:
                try:
                    from docscraper.render import RenderClient, RenderConfig

                    async with RenderClient(
                        RenderConfig(timeout_s=15.0, wait_until="networkidle")
                    ) as renderer:
                        r_res = await renderer.render(seed_url)
                        if r_res.ok and r_res.html:
                            r_tree = LexborHTMLParser(r_res.html)
                            for a in r_tree.css("a[href]"):
                                href = (a.attributes.get("href") or "").strip()
                                if not href or href.startswith(("#", "javascript:", "mailto:")):
                                    continue
                                abs_url = normalize_url(href, base=seed_url)
                                if abs_url in seen:
                                    continue
                                u = urlsplit(abs_url)
                                u_netloc = u.netloc.lower().removeprefix("www.")
                                if u_netloc == netloc and (
                                    not path or u.path == path or u.path.startswith(path + "/")
                                ):
                                    seen.add(abs_url)
                                    discovered.append(abs_url)
                except Exception as r_exc:
                    logger.debug("RenderClient link extraction failed for %s: %s", seed_url, r_exc)

        return discovered
    except Exception as exc:
        logger.debug("Failed to extract links from seed page %s: %s", seed_url, exc)
        return []


async def discover_associated_links_for_seed(
    seed_url: str,
    http: HttpClient,
    adapter: GenericAdapter | None = None,
) -> tuple[str, list[str]]:
    """Discover all associated links for a single seed doc URL.

    Returns a tuple of (tech_name, list_of_urls).
    """
    if adapter is None:
        adapter = GenericAdapter()

    cfg = adapter.find_matching_site_config(seed_url)
    tech = cfg.tech if cfg is not None else "adhoc"

    if cfg is not None:
        pipeline = DiscovererPipeline()
        res, _ = await pipeline.run(cfg, http)
        discovered = list(res.urls.keys())
        seed_links = await _extract_seed_page_links(seed_url, http)
        for sl in seed_links:
            if sl not in discovered:
                discovered.append(sl)
    else:
        # Fast ad-hoc discovery:
        # 1. Probe the seed page directly to extract navigation links in milliseconds
        discovered = await _extract_seed_page_links(seed_url, http)

        # 2. Scope ad-hoc config strictly to seed documentation path (NOT whole domain)
        parsed_seed = urlsplit(seed_url)
        ad_hoc_base = (
            seed_url
            if parsed_seed.path and parsed_seed.path != "/"
            else parsed_seed._replace(path="", query="", fragment="").geturl()
        )
        ad_hoc_cfg = SiteConfig(
            tech="adhoc",
            name="adhoc",
            base_url=ad_hoc_base,  # type: ignore[arg-type]
            start_urls=[seed_url],  # type: ignore[list-item]
            discoverers=["sitemap", "llms_txt"],
            max_pages=2000,
        )
        pipeline = DiscovererPipeline()
        res, _ = await pipeline.run(ad_hoc_cfg, http)
        for u in res.urls:
            if u not in discovered:
                discovered.append(u)

    filtered = filter_urls_for_seed(seed_url, discovered)
    if not filtered:
        filtered = [normalize_url(seed_url)]
    return tech, filtered


class AssociatedDiscoveryResult(TypedDict):
    """Structure returned by :func:`discover_all_associated`."""

    by_seed: dict[str, list[str]]
    by_tech: dict[str, list[str]]
    all_urls: list[str]


async def discover_all_associated(
    seed_urls: Sequence[str],
    http_config: HttpConfig | None = None,
) -> AssociatedDiscoveryResult:
    """Discover all associated links for multiple seed URLs.

    Returns:
        A dict with structure:
        {
            "by_seed": { seed_url: [associated_urls...] },
            "by_tech": { tech: [associated_urls...] },
            "all_urls": [all_unique_urls...]
        }
    """
    if http_config is None:
        http_config = HttpConfig.from_settings(load_settings())

    adapter = GenericAdapter()
    by_seed: dict[str, list[str]] = {}
    by_tech: dict[str, list[str]] = {}
    all_seen: set[str] = set()
    all_urls: list[str] = []

    async with HttpClient(http_config) as http:
        for seed in seed_urls:
            tech, urls = await discover_associated_links_for_seed(seed, http, adapter)
            by_seed[seed] = urls
            if tech not in by_tech:
                by_tech[tech] = []
            for u in urls:
                if u not in by_tech[tech]:
                    by_tech[tech].append(u)
                if u not in all_seen:
                    all_seen.add(u)
                    all_urls.append(u)

    return {
        "by_seed": by_seed,
        "by_tech": by_tech,
        "all_urls": all_urls,
    }


__all__ = [
    "filter_urls_for_seed",
    "discover_associated_links_for_seed",
    "discover_all_associated",
]
