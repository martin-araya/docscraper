"""Concurrent crawling execution runner.

Enforces global concurrency across all tasks and sections, fetches each page,
extracts content with the designated tech adapter, converts to Markdown with
Mermaid table diagrams, writes directly to the assigned plan paths, and generates
exhaustive real-time logs (crawl.log, crawl.ndjson) and post-run summary artifacts
(summary.md, summary.json).
"""

from __future__ import annotations

import asyncio
import contextlib
import json
import logging
import time
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING

from docscraper.convert import ConvertContext
from docscraper.convert import convert as md_convert
from docscraper.convert.mermaid_table import parse_and_convert_markdown_tables
from docscraper.core.config import Settings, load_settings
from docscraper.core.models import SiteConfig
from docscraper.core.run_logger import (
    RunLogger,
    classify_failure,
    get_or_create_run_logger,
)
from docscraper.core.sites import site_config_path
from docscraper.crawl.plan import CrawlPlan, PlannedPage, generate_summary_markdown
from docscraper.crawl.recorder import PageOutcome
from docscraper.extract.generic import GenericAdapter
from docscraper.extract.registry import get_adapter_for
from docscraper.http.client import HttpClient
from docscraper.quality.duplicates import find_file_duplicates

if TYPE_CHECKING:
    from docscraper.render.client import RenderClient

_module_logger = logging.getLogger("docscraper.crawl.runner")


@dataclass
class CrawlExecutionResult:
    """Summary result of a crawl plan execution."""

    total_planned: int
    successful_count: int
    failed_count: int
    duplicate_count: int = 0
    successful_files: list[str] = field(default_factory=list)
    failed_urls: list[tuple[str, str]] = field(default_factory=list)
    duplicate_urls: list[tuple[str, str]] = field(default_factory=list)
    plan_path: Path | None = None
    root_dir: Path | None = None
    log_path: Path | None = None
    summary_md_path: Path | None = None
    summary_json_path: Path | None = None
    bundle_path: Path | None = None
    duration_seconds: float = 0.0

    @property
    def ok(self) -> bool:
        return self.failed_count == 0 and self.successful_count > 0


def load_site_config(tech: str | None) -> SiteConfig | None:
    """Load SiteConfig from configs/sites/<tech>.yaml, supporting aliases like next -> nextjs."""
    if not tech:
        return None
    import yaml

    norm_tech = tech.lower().strip()
    if norm_tech in ("next", "nextjs"):
        candidates = ["nextjs.yaml", "next.yaml"]
    elif norm_tech in ("actix", "actix-web", "actix_web"):
        candidates = ["actix.yaml", "actix-web.yaml"]
    else:
        candidates = [f"{norm_tech}.yaml"]

    for cand in candidates:
        cfg_file = site_config_path(cand.removesuffix(".yaml"))
        if cfg_file.is_file():
            try:
                raw = yaml.safe_load(cfg_file.read_text(encoding="utf-8")) or {}
                sc = SiteConfig(**raw)
                if not sc.tech:
                    sc.tech = norm_tech
                return sc
            except Exception:
                continue
    return None


_load_site_config = load_site_config


async def _scrape_one_page(
    page: PlannedPage,
    root_dir: Path,
    client: HttpClient,
    site: SiteConfig | None,
    semaphore: asyncio.Semaphore,
    mermaid_tables: bool,
    logger: RunLogger | None = None,
    link_index: int | None = None,
    total_links: int | None = None,
    render_getter: Callable[[], Awaitable[RenderClient | None]] | None = None,
    titles: dict[str, str] | None = None,
) -> tuple[bool, str, str | None]:
    """Scrape, convert, and persist a single page within the global semaphore limit.

    Returns:
    - (True, target_file, None) on success
    - (False, url, error_message) on failure
    """
    async with semaphore:
        target_path = root_dir / page.target_file
        try:
            # 1. Fetch raw HTML
            t_fetch_start = time.perf_counter()
            resp = await client.fetch(page.url)
            fetch_elapsed_ms = (time.perf_counter() - t_fetch_start) * 1000.0

            if not resp.ok:
                err_msg = f"HTTP {resp.status}"
                if logger:
                    diag = classify_failure(page.url, "FETCH", err_msg, http_status=resp.status)
                    logger.log_failure(
                        page.url, "FETCH", diag, link_index=link_index, total_links=total_links
                    )
                return False, page.url, err_msg

            body_bytes = resp.body or b""
            if logger:
                content_type = (
                    resp.headers.get("content-type", "") if hasattr(resp, "headers") else ""
                )
                headers_summary = {"content-type": content_type} if content_type else {}
                logger.log_fetch(
                    page.url,
                    status_code=resp.status,
                    elapsed_ms=fetch_elapsed_ms,
                    bytes_count=len(body_bytes),
                    headers=headers_summary,
                    link_index=link_index,
                    total_links=total_links,
                )

            html_text = body_bytes.decode("utf-8", errors="replace") if body_bytes else ""
            if not html_text.strip():
                err_msg = "Empty response body"
                if logger:
                    diag = classify_failure(page.url, "FETCH", err_msg)
                    logger.log_failure(
                        page.url, "FETCH", diag, link_index=link_index, total_links=total_links
                    )
                return False, page.url, err_msg

            # Follow internal client-side meta-refresh or location.replace redirects
            import re
            from urllib.parse import urljoin, urlsplit

            m_redir = re.search(
                r'<meta[^>]+http-equiv=["\']refresh["\'][^>]+content=["\'][^;]*;\s*url=([^"\']+)["\']',
                html_text,
                re.IGNORECASE,
            )
            if not m_redir:
                m_redir = re.search(
                    r'(?:location\.replace|window\.location(?:\.href)?\s*=)\s*\(?["\']([^"\']+)["\']',
                    html_text,
                )
            if m_redir:
                redir_url = urljoin(page.url, m_redir.group(1).strip())
                if (
                    urlsplit(redir_url).netloc == urlsplit(page.url).netloc
                    and redir_url != page.url
                ):
                    r_resp = await client.fetch(redir_url)
                    if r_resp.ok and r_resp.body:
                        body_bytes = r_resp.body
                        html_text = body_bytes.decode("utf-8", errors="replace")

            # Escalation to JS rendering if site or page requires it
            needs_js = (site is not None and getattr(site, "needs_js", False)) or (
                callable(getattr(client, "needs_js", None))
                and client.needs_js(page.url, body_bytes)
            )
            if needs_js and render_getter is not None:
                try:
                    renderer = await render_getter()
                    if renderer is not None:
                        t_render_start = time.perf_counter()
                        render_res = await renderer.render(page.url)
                        render_elapsed_ms = (time.perf_counter() - t_render_start) * 1000.0
                        if render_res.ok and render_res.html:
                            html_text = render_res.html
                            if logger:
                                logger.log_fetch(
                                    page.url,
                                    status_code=render_res.status,
                                    elapsed_ms=render_elapsed_ms,
                                    bytes_count=len(render_res.html.encode("utf-8")),
                                    headers={"rendered": "playwright"},
                                    link_index=link_index,
                                    total_links=total_links,
                                )
                except Exception as r_exc:
                    _module_logger.debug("Render fallback failed for %s: %s", page.url, r_exc)

            # 2. Extract content using tech adapter or generic fallback
            adapter = get_adapter_for(site) if site is not None else GenericAdapter()
            extracted = await adapter.extract(html_text, page.url)
            if titles is not None and extracted.title:
                titles[page.url] = extracted.title
            effective_html = (
                extracted.content
                if extracted.content and len(extracted.content.strip()) > 50
                else html_text
            )
            adapter_name = getattr(site, "tech", None) or getattr(site, "name", None) or "generic"

            # 3. Convert to Markdown with Mermaid tables
            ctx = ConvertContext(
                source_url=page.url,
                tables_as_mermaid=mermaid_tables,
            )
            convert_res = md_convert(effective_html, ctx=ctx)
            body = convert_res.markdown
            if not body.strip() and extracted.content and len(extracted.content.strip()) > 20:
                body = extracted.content

            mermaid_count = 0
            if mermaid_tables:
                body = parse_and_convert_markdown_tables(body)
                mermaid_count = body.count("```mermaid")

            if site is not None and site.tech == "openrouter":
                from docscraper.convert.mintlify import postprocess_mintlify_markdown

                body = postprocess_mintlify_markdown(body)

            # 4. Save to planned target path
            target_path.parent.mkdir(parents=True, exist_ok=True)
            target_path.write_text(body, encoding="utf-8")

            if logger:
                headings_cnt = body.count("\n# ") + body.count("\n## ") + body.count("\n### ")
                code_cnt = body.count("```") // 2
                logger.log_extract(
                    page.url,
                    adapter_name=adapter_name,
                    title=extracted.title,
                    headings_count=headings_cnt,
                    code_blocks_count=code_cnt,
                    link_index=link_index,
                    total_links=total_links,
                )
                logger.log_convert(
                    page.url,
                    backend="python",
                    bytes_count=len(body.encode("utf-8")),
                    out_path=str(page.target_file),
                    markdown_chars=len(body),
                    mermaid_tables=mermaid_count,
                    link_index=link_index,
                    total_links=total_links,
                )

            return (True, str(page.target_file), None)

        except Exception as exc:
            err_msg = str(exc)
            if logger:
                diag = classify_failure(page.url, "GENERIC", exc, clean_trace=err_msg)
                logger.log_failure(
                    page.url, "GENERIC", diag, link_index=link_index, total_links=total_links
                )
            return (False, page.url, err_msg)


def _apply_crawl_dedupe(
    root_dir: Path,
    pages: list[PlannedPage],
    logger: RunLogger,
) -> list[tuple[str, str]]:
    """Delete duplicate files (first plan entry wins) and log the aliases."""
    pairs = find_file_duplicates(root_dir, ((p.url, p.target_file) for p in pages))
    duplicates: list[tuple[str, str]] = []
    for pair in pairs:
        path = root_dir / pair.duplicate_target
        try:
            path.unlink()
        except OSError as exc:
            _module_logger.warning("dedupe: cannot delete %s: %s", path, exc)
            continue
        logger.log_duplicate(pair.duplicate_url, pair.canonical_url)
        duplicates.append((pair.duplicate_url, pair.canonical_url))
    return duplicates


def crawl_root_dir(output_base_dir: Path, root_folder_name: str) -> Path:
    """Directory a crawl writes to: the base itself when the names match."""
    if output_base_dir.name == root_folder_name:
        return output_base_dir
    return output_base_dir / root_folder_name


async def execute_crawl_plan(
    plan: CrawlPlan,
    output_base_dir: Path,
    tech: str | None = None,
    *,
    limit: int | None = None,
    mermaid_tables: bool = True,
    client: HttpClient | None = None,
    settings: Settings | None = None,
    progress_callback: object | None = None,
    log_path: Path | str | None = None,
    bundle: bool = False,
    dedupe: bool = True,
    on_page: Callable[[PageOutcome], None] | None = None,
) -> CrawlExecutionResult:
    """Execute the crawl plan with strict global concurrency enforcement and exhaustive logging."""
    start_time = time.perf_counter()
    base_settings = settings or load_settings()

    root_dir = crawl_root_dir(output_base_dir, plan.root_folder_name)
    root_dir.mkdir(parents=True, exist_ok=True)

    # Resolve pages to execute (honoring limit if specified)
    pages_to_scrape = plan.pages[:limit] if limit and limit > 0 else plan.pages
    total_to_scrape = len(pages_to_scrape)

    # Initialize atomic execution logger for crawl.log and crawl.ndjson
    effective_log_path = (root_dir / "crawl.log") if log_path is None else Path(log_path)
    effective_log_path.parent.mkdir(parents=True, exist_ok=True)

    logger = get_or_create_run_logger(f"crawl-{plan.root_folder_name}", log_path=effective_log_path)
    logger.set_total_links(total_to_scrape)

    for idx, p in enumerate(pages_to_scrape, start=1):
        logger.log_discover(
            p.url, origin=plan.seed_url, link_index=idx, total_links=total_to_scrape
        )

    # Enforce strict global concurrency limit
    concurrency_limit = max(1, plan.concurrency)
    semaphore = asyncio.Semaphore(concurrency_limit)

    site_config = load_site_config(tech)

    close_client = False
    if client is None:
        effective_settings = base_settings.model_copy(
            update={
                "crawl_delay_default_seconds": 0.0,
                "http_concurrent_per_host": max(
                    concurrency_limit, base_settings.http_concurrent_per_host
                ),
            }
        )
        client = HttpClient.from_settings(effective_settings)
        close_client = True

    render_client: RenderClient | None = None
    render_lock = asyncio.Lock()

    async def _get_render_client() -> RenderClient | None:
        nonlocal render_client
        async with render_lock:
            if render_client is None:
                from docscraper.render.client import RenderClient
                from docscraper.render.config import RenderConfig

                render_config = RenderConfig(
                    timeout_s=20.0,
                    wait_until="networkidle",
                    max_pages=max(2, concurrency_limit),
                    queue_priority=False,
                )
                render_client = RenderClient(render_config)
                await render_client.__aenter__()
            return render_client

    try:
        completed_count = 0
        titles: dict[str, str] = {}

        async def _scrape_and_track(idx: int, p: PlannedPage) -> tuple[bool, str, str | None]:
            nonlocal completed_count
            res = await _scrape_one_page(
                page=p,
                root_dir=root_dir,
                client=client,
                site=site_config,
                semaphore=semaphore,
                mermaid_tables=mermaid_tables,
                logger=logger,
                link_index=idx,
                total_links=total_to_scrape,
                render_getter=_get_render_client,
                titles=titles,
            )
            completed_count += 1
            if on_page is not None:
                ok, target, error = res
                on_page(
                    PageOutcome(
                        url=p.url,
                        ok=ok,
                        target_file=target if ok else None,
                        title=titles.get(p.url),
                        error=error,
                    )
                )
            if progress_callback and callable(progress_callback):
                with contextlib.suppress(Exception):
                    progress_callback(completed_count, total_to_scrape, str(p.target_file), res[0])
            return res

        tasks = [_scrape_and_track(idx, p) for idx, p in enumerate(pages_to_scrape, start=1)]
        results = await asyncio.gather(*tasks)

        successful_files: list[str] = []
        failed_urls: list[tuple[str, str]] = []

        for ok, val, err in results:
            if ok:
                successful_files.append(val)
            else:
                failed_urls.append((val, err or "Unknown error"))

        duplicate_urls: list[tuple[str, str]] = []
        if dedupe:
            duplicate_urls = _apply_crawl_dedupe(root_dir, pages_to_scrape, logger)
            duplicate_targets = {target for _, target in duplicate_urls}
            successful_files = [
                target for target in successful_files if target not in duplicate_targets
            ]

        total_duration = max(0.001, time.perf_counter() - start_time)
        diag = logger.log_summary()

        # Generate summary.md
        summary_md_path = root_dir / "summary.md"
        summary_md_content = generate_summary_markdown(
            plan=plan,
            total_planned=total_to_scrape,
            successful_count=len(successful_files),
            failed_count=len(failed_urls),
            duration_seconds=total_duration,
            failures=diag.failures if diag else [],
            duplicate_count=len(duplicate_urls),
        )
        summary_md_path.write_text(summary_md_content, encoding="utf-8")

        # Optionally generate consolidated documentation bundle
        bundle_path: Path | None = None
        if bundle and successful_files:
            from docscraper.crawl.bundle import generate_documentation_bundle

            bundle_path = generate_documentation_bundle(root_dir=root_dir, plan=plan)

        # Generate summary.json
        summary_json_path = root_dir / "summary.json"
        summary_data = {
            "root_folder": plan.root_folder_name,
            "seed_url": plan.seed_url,
            "total_planned": total_to_scrape,
            "successful_count": len(successful_files),
            "duplicate_count": len(duplicate_urls),
            "duplicates": [
                {"url": url, "duplicate_of": canonical} for url, canonical in duplicate_urls
            ],
            "failed_count": len(failed_urls),
            "duration_seconds": round(total_duration, 2),
            "speed_pages_per_sec": round(len(successful_files) / total_duration, 2),
            "sections": plan.sections_count,
            "failures": [f.to_dict() for f in (diag.failures if diag else [])],
            "log_path": str(effective_log_path),
            "plan_path": str(root_dir / "plan.md"),
            "bundle_path": str(bundle_path) if bundle_path else None,
        }
        summary_json_path.write_text(
            json.dumps(summary_data, indent=2, default=str), encoding="utf-8"
        )

        return CrawlExecutionResult(
            total_planned=total_to_scrape,
            successful_count=len(successful_files),
            failed_count=len(failed_urls),
            duplicate_count=len(duplicate_urls),
            successful_files=successful_files,
            failed_urls=failed_urls,
            duplicate_urls=duplicate_urls,
            plan_path=root_dir / "plan.md",
            root_dir=root_dir,
            log_path=effective_log_path,
            summary_md_path=summary_md_path,
            summary_json_path=summary_json_path,
            bundle_path=bundle_path,
            duration_seconds=round(total_duration, 2),
        )

    finally:
        if render_client is not None:
            with contextlib.suppress(Exception):
                await render_client.__aexit__(None, None, None)
        if close_client:
            await client.aclose()


__all__ = ["CrawlExecutionResult", "crawl_root_dir", "execute_crawl_plan"]
