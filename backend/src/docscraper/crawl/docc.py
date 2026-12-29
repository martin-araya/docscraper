"""DocC crawler: recursive JSON traversal of a DocC archive.

The crawler walks the topic hierarchy exposed by the DocC JSON payloads.
Every page is fetched exactly once: the same payload provides the article
content and the list of child pages, so a full archive costs one HTTP
request per page and never needs a browser.

Artifacts written under the crawl root:

* ``<section>/<page>.md`` — one Markdown file per documentation page.
* ``docc-index.ndjson`` — resume index (url, target, title, children).
* ``crawl.log`` / ``crawl.ndjson`` — run log (same format as the HTML crawl).
* ``plan.md`` — final URL-to-file plan.
* ``summary.md`` / ``summary.json`` — execution summary.
* ``combined.md`` — optional consolidated bundle.
"""

from __future__ import annotations

import asyncio
import contextlib
import json
import logging
import time
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from docscraper.convert import ConvertContext
from docscraper.convert import convert as md_convert
from docscraper.convert.mermaid_table import parse_and_convert_markdown_tables
from docscraper.core.config import Settings, load_settings
from docscraper.core.models import SiteConfig
from docscraper.core.run_logger import (
    classify_failure,
    get_or_create_run_logger,
)
from docscraper.crawl.bundle import generate_documentation_bundle
from docscraper.crawl.plan import CrawlPlan, PlannedPage, persist_crawl_plan
from docscraper.crawl.recorder import PageOutcome
from docscraper.extract.docc import (
    docc_child_urls,
    docc_json_to_html,
    docc_json_url_for,
    docc_relative_path,
    docc_title,
)
from docscraper.extract.registry import get_adapter_for
from docscraper.http.client import HttpClient
from docscraper.layout.strategy import compute_page_target
from docscraper.quality.duplicates import find_file_duplicates

_module_logger = logging.getLogger("docscraper.crawl.docc")

INDEX_FILENAME = "docc-index.ndjson"

CONVERTER_VERSION = "2"
"""Version of the DocC rendering pipeline.

Bump it whenever :mod:`docscraper.extract.docc` changes in a way that
alters the Markdown output: a resumed crawl then discards the stale
index and re-renders every page instead of mixing two formats.
"""


@dataclass
class DocCPage:
    """A single documentation page produced by the DocC crawler."""

    url: str
    target_file: str
    title: str
    markdown_chars: int
    children: list[str] = field(default_factory=list)


@dataclass
class DocCCrawlResult:
    """Summary of a DocC crawl execution."""

    total_planned: int
    successful_count: int
    failed_count: int
    duplicate_count: int
    duration_seconds: float
    root_dir: Path
    log_path: Path
    summary_md_path: Path
    summary_json_path: Path
    bundle_path: Path | None = None
    failed_urls: list[tuple[str, str]] = field(default_factory=list)
    duplicate_urls: list[tuple[str, str]] = field(default_factory=list)
    pages: list[DocCPage] = field(default_factory=list)
    sections: dict[str, int] = field(default_factory=dict)

    @property
    def ok(self) -> bool:
        return self.failed_count == 0 and self.successful_count > 0


def _section_for(relative_path: str) -> str:
    if not relative_path:
        return "(root)"
    return relative_path.split("/", 1)[0]


def _target_for(relative_path: str, layout_mode: str, *, has_children: bool) -> str:
    return compute_page_target(
        relative_path,
        layout_mode,
        has_descendants=has_children,
    )


def _unique_target(target: str, used: dict[str, str], url: str) -> str:
    """Return ``target`` or a suffixed variant when two URLs map to one file."""
    owner = used.get(target)
    if owner is None or owner == url:
        used[target] = url
        return target
    stem = target[:-3] if target.endswith(".md") else target
    index = 2
    while True:
        candidate = f"{stem}-{index}.md"
        owner = used.get(candidate)
        if owner is None or owner == url:
            used[candidate] = url
            return candidate
        index += 1


def _load_index(path: Path) -> dict[str, dict[str, Any]]:
    """Read the resume index written by a previous run.

    An index written by another converter version is ignored so the
    corpus is rebuilt with a single, consistent format.
    """
    index: dict[str, dict[str, Any]] = {}
    if not path.is_file():
        return index
    try:
        with path.open(encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                try:
                    record = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if record.get("version") != CONVERTER_VERSION:
                    _module_logger.warning(
                        "resume index %s was written by another converter version; starting over",
                        path,
                    )
                    with contextlib.suppress(OSError):
                        path.unlink()
                    return {}
                url = record.get("url")
                if url:
                    index[str(url)] = record
    except OSError as exc:
        _module_logger.warning("cannot read resume index %s: %s", path, exc)
    return index


def _summary_markdown(
    *,
    root_folder: str,
    seed_url: str,
    total: int,
    successful: int,
    failed: int,
    duplicates: int,
    duration: float,
    sections: dict[str, int],
    failures: list[dict[str, Any]],
) -> str:
    lines = [
        f"# Resumen de Ejecución de Scraping ({root_folder})",
        "",
        f"- **Estado Global:** {'ÉXITO' if failed == 0 and successful > 0 else 'CON FALLOS'}",
        f"- **URL Semilla:** `{seed_url}`",
        "- **Estrategia:** DocC JSON (recursivo, 1 request por página)",
        f"- **Total Planificado:** {total}",
        f"- **Exitosos:** {successful}",
        f"- **Duplicados:** {duplicates}",
        f"- **Fallidos:** {failed}",
        f"- **Duración:** {duration:.2f}s",
        "",
        "## Secciones",
        "",
        "| Sección | Páginas |",
        "|---|---:|",
    ]
    for name, count in sections.items():
        lines.append(f"| `{name}` | {count} |")
    if failures:
        lines += ["", "## Fallos", "", "| URL | Error |", "|---|---|"]
        for failure in failures[:200]:
            lines.append(f"| `{failure.get('url', '')}` | {failure.get('error', '')} |")
    return "\n".join(lines) + "\n"


def _apply_dedupe(
    root_dir: Path,
    pages: list[PlannedPage],
    logger: Any,
) -> list[tuple[str, str]]:
    """Delete files whose body is identical to an earlier page."""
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
        duplicates.append((pair.duplicate_url, pair.canonical_target))
    return duplicates


async def execute_docc_crawl(
    seed_url: str,
    output_base_dir: Path,
    *,
    tech: str | None = None,
    root_folder_name: str | None = None,
    concurrency: int = 4,
    limit: int | None = None,
    mermaid_tables: bool = True,
    layout_mode: str = "hierarchical",
    settings: Settings | None = None,
    site_config: SiteConfig | None = None,
    progress_callback: Callable[..., None] | None = None,
    bundle: bool = False,
    dedupe: bool = True,
    resume: bool = True,
    on_page: Callable[[PageOutcome], None] | None = None,
) -> DocCCrawlResult:
    """Crawl a DocC archive starting at ``seed_url``.

    The traversal is breadth-first over the topic hierarchy published by the
    DocC JSON payloads. Each payload is fetched once and provides both the
    page content and its children.
    """
    started = time.perf_counter()
    base_settings = settings or load_settings()
    root_name = root_folder_name or tech or "docc"
    root_dir = output_base_dir if output_base_dir.name == root_name else output_base_dir / root_name
    root_dir.mkdir(parents=True, exist_ok=True)

    log_path = root_dir / "crawl.log"
    logger = get_or_create_run_logger(f"crawl-{root_name}", log_path=log_path)
    index_path = root_dir / INDEX_FILENAME

    adapter = get_adapter_for(site_config) if site_config is not None else None

    index: dict[str, dict[str, Any]] = _load_index(index_path) if resume else {}
    done_urls: set[str] = set(index)
    resumed_count = len(done_urls)
    used_targets: dict[str, str] = {
        str(record.get("target_file")): url
        for url, record in index.items()
        if record.get("target_file")
    }

    if on_page is not None:
        for url, record in index.items():
            target_file = str(record.get("target_file") or "")
            if target_file and (root_dir / target_file).is_file():
                on_page(
                    PageOutcome(
                        url=url, ok=True, target_file=target_file, title=record.get("title")
                    )
                )

    pages: list[DocCPage] = []
    failed_urls: list[tuple[str, str]] = []
    sections: dict[str, int] = {}
    processed = 0

    def _append_index(record: dict[str, Any]) -> None:
        try:
            with index_path.open("a", encoding="utf-8") as handle:
                handle.write(json.dumps(record, ensure_ascii=False) + "\n")
        except OSError as exc:
            _module_logger.warning("cannot write resume index %s: %s", index_path, exc)

    async def _process(client: HttpClient, url: str) -> tuple[DocCPage | None, str | None, float]:
        json_url = docc_json_url_for(url)
        if json_url is None:
            return None, f"no DocC JSON mapping for {url}", 0.0
        fetch_started = time.perf_counter()
        try:
            response = await client.fetch(json_url)
        except Exception as exc:
            return None, f"{type(exc).__name__}: {exc}", 0.0
        elapsed_ms = (time.perf_counter() - fetch_started) * 1000.0
        if not response.ok or not response.body:
            return None, f"HTTP {response.status}", elapsed_ms
        try:
            data = json.loads(response.body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            return None, f"invalid JSON: {exc}", elapsed_ms
        if not isinstance(data, dict):
            return None, "unexpected JSON payload", elapsed_ms

        try:
            html_text = docc_json_to_html(data, page_url=url)
            content_html = html_text
            title = docc_title(data)
            if adapter is not None:
                extracted = await adapter.extract(html_text, url)
                if extracted.content and len(extracted.content.strip()) > 50:
                    content_html = extracted.content
                if extracted.title:
                    title = extracted.title

            context = ConvertContext(source_url=url, tables_as_mermaid=mermaid_tables)
            converted = md_convert(content_html, ctx=context)
            body = converted.markdown
            if mermaid_tables:
                body = parse_and_convert_markdown_tables(body)
        except Exception as exc:
            return None, f"{type(exc).__name__}: {exc}", elapsed_ms
        if not body.strip():
            return None, "empty markdown", elapsed_ms

        children = docc_child_urls(data, url)
        relative_path = docc_relative_path(url)
        target = _unique_target(
            _target_for(relative_path, layout_mode, has_children=bool(children)),
            used_targets,
            url,
        )
        page = DocCPage(
            url=url,
            target_file=target,
            title=title,
            markdown_chars=len(body),
            children=children,
        )
        return page, body, elapsed_ms

    client = HttpClient.from_settings(base_settings)
    try:
        frontier: list[str] = []
        if seed_url not in done_urls:
            frontier.append(seed_url)
        for record in index.values():
            for child in record.get("children") or []:
                child_url = str(child)
                if child_url not in done_urls and child_url not in frontier:
                    frontier.append(child_url)
        seen: set[str] = set(done_urls)
        chunk_size = max(16, concurrency * 4)
        while frontier:
            if limit is not None and processed >= limit:
                break
            batch: list[str] = []
            for url in frontier:
                if url in seen:
                    continue
                seen.add(url)
                batch.append(url)
                if limit is not None and processed + len(batch) >= limit:
                    break
            if not batch:
                break

            next_frontier: list[str] = []
            for offset in range(0, len(batch), chunk_size):
                chunk = batch[offset : offset + chunk_size]
                results = await asyncio.gather(
                    *(_process(client, url) for url in chunk),
                    return_exceptions=True,
                )
                for url, outcome in zip(chunk, results, strict=True):
                    page: DocCPage | None
                    body: str | None
                    elapsed_ms: float
                    if isinstance(outcome, BaseException):
                        page, body, elapsed_ms = None, f"{type(outcome).__name__}: {outcome}", 0.0
                    else:
                        page, body, elapsed_ms = outcome
                    if page is None or body is None:
                        error = body or "unknown error"
                        failed_urls.append((url, error))
                        logger.log_failure(url, "FETCH", classify_failure(url, "FETCH", error))
                        if on_page is not None:
                            on_page(PageOutcome(url=url, ok=False, error=error))
                        continue
                    target_path = root_dir / page.target_file
                    target_path.parent.mkdir(parents=True, exist_ok=True)
                    target_path.write_text(body, encoding="utf-8")
                    pages.append(page)
                    processed += 1
                    section = _section_for(docc_relative_path(url))
                    sections[section] = sections.get(section, 0) + 1
                    logger.log_fetch(
                        url,
                        status_code=200,
                        elapsed_ms=elapsed_ms,
                        bytes_count=len(body.encode("utf-8")),
                        headers={"docc": "json"},
                        link_index=processed,
                        total_links=processed,
                    )
                    logger.log_extract(
                        url,
                        adapter_name=getattr(site_config, "tech", None) or "docc",
                        title=page.title,
                        headings_count=body.count("\n#"),
                        code_blocks_count=body.count("```") // 2,
                        link_index=processed,
                        total_links=processed,
                    )
                    logger.log_convert(
                        url,
                        backend="python",
                        bytes_count=len(body.encode("utf-8")),
                        out_path=page.target_file,
                        markdown_chars=page.markdown_chars,
                        mermaid_tables=body.count("```mermaid"),
                        link_index=processed,
                        total_links=processed,
                    )
                    _append_index(
                        {
                            "version": CONVERTER_VERSION,
                            "url": url,
                            "target_file": page.target_file,
                            "title": page.title,
                            "children": page.children,
                        }
                    )
                    if on_page is not None:
                        on_page(
                            PageOutcome(
                                url=url, ok=True, target_file=page.target_file, title=page.title
                            )
                        )
                    next_frontier.extend(page.children)
                    if progress_callback is not None:
                        with contextlib.suppress(Exception):
                            progress_callback(processed, len(pages), page.target_file, True)
            frontier = next_frontier
    finally:
        await client.aclose()

    duration = max(0.001, time.perf_counter() - started)
    diagnostics = logger.log_summary()

    planned_pages = [
        PlannedPage(
            url=page.url,
            relative_path=docc_relative_path(page.url),
            target_file=page.target_file,
            section=_section_for(docc_relative_path(page.url)),
            has_descendants=bool(page.children),
        )
        for page in pages
    ]
    plan = CrawlPlan(
        seed_url=seed_url,
        root_folder_name=root_name,
        discovery_strategy="DocC JSON (recursive)",
        concurrency=concurrency,
        pages=planned_pages,
        sections_count=dict(sorted(sections.items(), key=lambda kv: (kv[0] != "(root)", kv[0]))),
        layout_mode=layout_mode,
    )
    with contextlib.suppress(OSError):
        persist_crawl_plan(plan, output_base_dir)

    duplicate_urls: list[tuple[str, str]] = []
    if dedupe and planned_pages:
        duplicate_urls = _apply_dedupe(root_dir, planned_pages, logger)
        duplicate_targets = {target for _url, target in duplicate_urls}
        pages = [page for page in pages if page.target_file not in duplicate_targets]

    bundle_path: Path | None = None
    if bundle and planned_pages:
        with contextlib.suppress(Exception):
            bundle_path = generate_documentation_bundle(root_dir=root_dir, plan=plan)

    total_pages = len(planned_pages) + resumed_count
    summary_md_path = root_dir / "summary.md"
    summary_md_path.write_text(
        _summary_markdown(
            root_folder=root_name,
            seed_url=seed_url,
            total=total_pages,
            successful=total_pages,
            failed=len(failed_urls),
            duplicates=len(duplicate_urls),
            duration=duration,
            sections=plan.sections_count,
            failures=[f.to_dict() for f in (diagnostics.failures if diagnostics else [])],
        ),
        encoding="utf-8",
    )

    summary_json_path = root_dir / "summary.json"
    summary_json_path.write_text(
        json.dumps(
            {
                "root_folder": root_name,
                "seed_url": seed_url,
                "strategy": "docc-json",
                "total_planned": total_pages,
                "successful_count": total_pages,
                "duplicate_count": len(duplicate_urls),
                "duplicates": [
                    {"url": url, "duplicate_of": canonical} for url, canonical in duplicate_urls
                ],
                "failed_count": len(failed_urls),
                "duration_seconds": round(duration, 2),
                "speed_pages_per_sec": round(len(planned_pages) / duration, 2),
                "sections": plan.sections_count,
                "failures": [f.to_dict() for f in (diagnostics.failures if diagnostics else [])],
                "log_path": str(log_path),
                "plan_path": str(root_dir / "plan.md"),
                "bundle_path": str(bundle_path) if bundle_path else None,
                "resumed_pages": resumed_count,
            },
            indent=2,
            default=str,
        ),
        encoding="utf-8",
    )

    return DocCCrawlResult(
        total_planned=total_pages,
        successful_count=total_pages,
        failed_count=len(failed_urls),
        duplicate_count=len(duplicate_urls),
        duration_seconds=round(duration, 2),
        root_dir=root_dir,
        log_path=log_path,
        summary_md_path=summary_md_path,
        summary_json_path=summary_json_path,
        bundle_path=bundle_path,
        failed_urls=failed_urls,
        duplicate_urls=duplicate_urls,
        pages=pages,
        sections=plan.sections_count,
    )


__all__ = [
    "DocCCrawlResult",
    "DocCPage",
    "execute_docc_crawl",
]
