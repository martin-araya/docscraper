"""Command-line entry point for docscraper.

Fase 2 ships the full command surface with ``--help`` working on every
subcommand. The bodies are intentional stubs that print a "not
implemented" message and exit 0. Each command owns the option surface
that the corresponding later phase will implement.

Fase 3 wires up ``run`` and ``worker`` against the persistent store
(SQLite + job queue) so the rest of the pipeline can be built on top
of a real, durable backbone.
"""

import contextlib
import json as _json
import os
import signal
import time
import uuid
from collections.abc import Callable, Iterable
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Annotated, Any, Literal

import typer
import yaml

from docscraper import __version__
from docscraper.core import (
    DocscraperError,
    JobStatus,
    Run,
    RunStage,
    RunStatus,
    configure_logging,
    get_logger,
    get_settings,
    load_settings,
    new_id,
    utcnow,
)
from docscraper.core.errors import ConflictError
from docscraper.core.sites import site_config_path
from docscraper.crawl.recorder import announce_run, crawl_info
from docscraper.store import (
    Store,
    execute_job,
    finalize_run_if_done,
    reconcile_running_runs,
    record_job_outcome,
)


def _version_callback(value: bool) -> None:
    if value:
        typer.echo(f"docscraper {__version__}")
        raise typer.Exit()


def _format_versions(versions: list[str]) -> str:
    if not versions:
        return ""
    return f" (available versions: {', '.join(versions)})"


def _dedupe_run_markdowns(
    store: Store,
    output_dir: Path,
    run_id: str,
    rlog: Any,
) -> list[dict[str, str]]:
    """Remove duplicate Markdown files for a finished ad-hoc run.

    The canonical page is the first by ``(order, id)``. The alias is
    marked ``DUPLICATE`` in SQLite, its quality rows are removed, and
    only files inside ``output_dir`` are ever deleted.
    """
    from docscraper.quality.duplicates import find_markdown_duplicates

    pages = store.pages.list_for_run(run_id)
    pairs = find_markdown_duplicates(pages)
    output_root = output_dir.resolve()
    removed: list[dict[str, str]] = []
    for pair in pairs:
        markdown_path = pair.duplicate.markdown_path
        if not markdown_path:
            continue
        try:
            path = Path(markdown_path).resolve()
            canonical_path = Path(pair.canonical.markdown_path or "").resolve()
        except OSError:
            continue
        if not path.is_relative_to(output_root) or not canonical_path.is_relative_to(output_root):
            logger.warning("dedupe: refusing to delete outside output dir: %s", path)
            continue
        try:
            path.unlink()
        except OSError as exc:
            logger.warning("dedupe: cannot delete %s: %s", path, exc)
            continue
        store.pages.mark_duplicate(pair.duplicate.id, pair.canonical.id)
        store.quality.delete_for_page(pair.duplicate.id)
        rlog.log_duplicate(str(pair.duplicate.source_url), str(pair.canonical.source_url))
        removed.append(
            {
                "url": str(pair.duplicate.source_url),
                "duplicate_of": str(pair.canonical.source_url),
                "path": str(path),
            }
        )
    return removed


app = typer.Typer(
    no_args_is_help=False,
    invoke_without_command=True,
    help="docscraper CLI: documentation to Markdown to Notion.",
    pretty_exceptions_enable=False,
    context_settings={"help_option_names": ["-h", "--help"]},
    rich_markup_mode="rich",
)

logger = get_logger("cli")


def _maybe_configure_logging() -> None:
    """Configure logging once per process unless the env flag disables it.

    Tests that exercise ``--help`` set ``DOCSCRAPER_SKIP_LOG_CONFIG=1`` to
    avoid side effects on the root logger.
    """
    if os.environ.get("DOCSCRAPER_SKIP_LOG_CONFIG") == "1":
        return
    with contextlib.suppress(Exception):
        configure_logging(get_settings())


def _maybe_inject_truststore() -> None:
    """Inject native OS certificate store (macOS Keychain, Windows CryptoAPI) into standard ssl."""
    if os.environ.get("DOCSCRAPER_SKIP_TRUSTSTORE") == "1":
        return
    with contextlib.suppress(Exception):
        import truststore

        truststore.inject_into_ssl()


@app.callback(invoke_without_command=True)
def _root(
    ctx: typer.Context,
    version: Annotated[
        bool,
        typer.Option(
            "--version",
            "-v",
            "-V",
            help="Print docscraper version and exit.",
            callback=_version_callback,
            is_eager=True,
        ),
    ] = False,
) -> None:
    """docscraper: documentation to Markdown to Notion."""
    _maybe_configure_logging()
    _maybe_inject_truststore()
    if ctx.invoked_subcommand is None:
        import sys

        if sys.stdin.isatty() and sys.stdout.isatty():
            from docscraper.tui import run_tui

            run_tui()
            raise typer.Exit()
        else:
            typer.echo(ctx.get_help())
            raise typer.Exit()


def _stub(label: str, planned_phase: int) -> None:
    """Print a "not implemented" message for a stubbed subcommand."""
    typer.echo(f"docscraper {label}: not implemented yet (planned for Fase {planned_phase})")
    logger.info(
        "cli_stub_invoked", extra={"context": {"label": label, "planned_phase": planned_phase}}
    )


@app.command("init", rich_help_panel="💻 Interactivo & Utilidades")
@app.command("menu", rich_help_panel="💻 Interactivo & Utilidades")
def menu_cmd() -> None:
    """Open the terminal app (same as running ``docscraper`` without arguments)."""
    from docscraper.tui import run_tui

    run_tui()


@app.command(rich_help_panel="🌐 API & Infraestructura")
def version() -> None:
    """Print the docscraper version."""
    typer.echo(__version__)


@app.command(rich_help_panel="⚙️ Pipeline & Conversión")
def discover(
    tech: Annotated[str, typer.Argument(help="Tech key, e.g. ``react`` or ``actix``.")],
    version: Annotated[
        str | None,
        typer.Option("--version", "-V", help="Concrete version to discover (e.g. ``19.0``)."),
    ] = None,
    limit: Annotated[
        int | None,
        typer.Option("--limit", "-n", min=1, help="Maximum number of URLs to discover."),
    ] = None,
    config_path: Annotated[
        Path | None,
        typer.Option(
            "--config",
            "-c",
            help="Path to a SiteConfig YAML. Defaults to ``configs/sites/<tech>.yaml``.",
        ),
    ] = None,
    full: Annotated[
        bool,
        typer.Option(
            "--full/--summary",
            help="Print all discovered URLs (default: just a per-stage summary).",
        ),
    ] = False,
) -> None:
    """Discover URLs for a technology from its cascaded discoverers (Phase 7)."""
    import asyncio
    import dataclasses

    from docscraper.core.models import SiteConfig
    from docscraper.discover import DiscovererPipeline
    from docscraper.http import HttpClient
    from docscraper.http.config import HttpConfig

    config_file = Path(config_path) if config_path is not None else site_config_path(tech)
    if not config_file.exists():
        typer.echo(
            _json.dumps(
                {
                    "ok": False,
                    "error": f"site config not found: {config_file}",
                }
            )
        )
        raise typer.Exit(code=1)
    try:
        raw = yaml.safe_load(config_file.read_text(encoding="utf-8")) or {}
        site: SiteConfig = SiteConfig(**raw)
    except Exception as exc:
        typer.echo(
            _json.dumps(
                {
                    "tech": tech,
                    "version": version,
                    "ok": False,
                    "urls": 0,
                    "errors": [f"Failed to load site config: {exc}"],
                    "warnings": [],
                    "per_stage": {},
                }
            )
        )
        raise typer.Exit(code=1) from exc
    site.tech = tech
    if version is not None:
        site.version = version
    http_config = HttpConfig.from_settings(load_settings())
    http_config = dataclasses.replace(
        http_config, bypass_robots_hosts=(*http_config.bypass_robots_hosts, "127.0.0.1")
    )
    pipeline = DiscovererPipeline()

    async def _run() -> tuple[Any, dict[str, Any]]:
        async with HttpClient(http_config) as http:
            return await pipeline.run(site, http)

    final, per_stage = asyncio.run(_run())
    summary: dict[str, object] = {
        "tech": tech,
        "version": site.version,
        "ok": not any("failed" in e.lower() for e in final.errors),
        "urls": len(final.urls),
        "errors": list(final.errors),
        "warnings": list(final.warnings),
        "per_stage": {
            name: {"urls": len(stage.urls), "errors": len(stage.errors)}
            for name, stage in per_stage.items()
        },
    }
    if full:
        summary["all_urls"] = [
            {"url": du.url, "sources": list(du.sources)} for du in final.urls.values()
        ]
    typer.echo(_json.dumps(summary))


@app.command("parse-links", rich_help_panel="💻 Interactivo & Utilidades")
def parse_links(
    sources: Annotated[
        list[str],
        typer.Argument(
            help="Path(s) to .txt or .md file, direct URL(s) (http/https), or '-' for stdin.",
        ),
    ],
    json_output: Annotated[
        bool,
        typer.Option(
            "--json",
            help="Output results as JSON.",
        ),
    ] = False,
    validate: Annotated[
        bool,
        typer.Option(
            "--validate",
            help="Perform HTTP HEAD check to validate accessibility of discovered URLs.",
        ),
    ] = False,
    base_url: Annotated[
        str | None,
        typer.Option(
            "--base-url",
            "-b",
            help="Base URL to resolve relative links if any.",
        ),
    ] = None,
    crawl_associated: Annotated[
        bool,
        typer.Option(
            "--crawl-associated",
            "-a",
            help="Discover and expand all associated documentation links for each source URL.",
        ),
    ] = False,
) -> None:
    """Parse, validate and inspect links from .txt, .md, or direct URLs (Fase 62)."""
    from docscraper.discover.file_links import combine_link_sources

    combined_res = combine_link_sources(sources, base_url=base_url)

    if crawl_associated and combined_res.links:
        import asyncio

        from docscraper.discover.associated import discover_all_associated
        from docscraper.discover.file_links import ParsedLink

        seed_urls = [lnk.url for lnk in combined_res.links]
        discovered = asyncio.run(discover_all_associated(seed_urls))
        expanded_links = []
        seen_exp: set[str] = set()
        for idx, u in enumerate(discovered["all_urls"], start=1):
            if u not in seen_exp:
                seen_exp.add(u)
                expanded_links.append(ParsedLink(url=u, line_number=idx, raw_url=u))
        combined_res.links = expanded_links

    validation_results: dict[str, dict[str, Any]] | None = None
    if validate and combined_res.links:
        import asyncio

        from docscraper.http.client import HttpClient
        from docscraper.http.config import HttpConfig

        http_config = HttpConfig.from_settings(load_settings())

        async def _check_urls() -> dict[str, dict[str, Any]]:
            checks: dict[str, dict[str, Any]] = {}
            async with HttpClient(http_config) as http:
                for pl in combined_res.links:
                    try:
                        resp = await http.head(pl.url)
                        checks[pl.url] = {"status": resp.status, "ok": resp.ok}
                    except Exception as exc:
                        checks[pl.url] = {"status": None, "ok": False, "error": str(exc)}
            return checks

        validation_results = asyncio.run(_check_urls())

    source_label = sources[0] if len(sources) == 1 else ", ".join(sources)

    if json_output:
        payload: dict[str, Any] = {
            "source": source_label,
            "sources": sources,
            "ok": combined_res.valid_count > 0 and len(combined_res.errors) == 0,
            "total_found": combined_res.valid_count,
            "duplicates_dropped": combined_res.duplicates_dropped,
            "errors_count": combined_res.error_count,
            "errors": [
                {
                    "line": e.line_number,
                    "raw_line": e.raw_line,
                    "error": e.error,
                    "source_file": e.source_file,
                }
                for e in combined_res.errors
            ],
            "links": [
                {
                    "url": link.url,
                    "raw_url": link.raw_url,
                    "label": link.label,
                    "line": link.line_number,
                    "params": link.params,
                    **(
                        {"validation": validation_results.get(link.url)}
                        if validation_results is not None
                        else {}
                    ),
                }
                for link in combined_res.links
            ],
        }
        typer.echo(_json.dumps(payload, indent=2))
    else:
        typer.echo(f"=== parse-links: {source_label} ===")
        typer.echo(
            f"Found: {combined_res.valid_count} valid URLs | Duplicates dropped: {combined_res.duplicates_dropped} | Errors: {combined_res.error_count}"
        )
        if combined_res.errors:
            typer.echo("\nErrors:")
            for e in combined_res.errors:
                loc = f"line {e.line_number}" if e.line_number else "input"
                typer.echo(f"  [{loc}] {e.error} -> {e.raw_line}")
        if combined_res.links:
            typer.echo("\nLinks:")
            for link in combined_res.links:
                line_str = f"[L{link.line_number}] " if link.line_number else ""
                label_str = f" ({link.label})" if link.label else ""
                val_str = ""
                if validation_results and link.url in validation_results:
                    v = validation_results[link.url]
                    val_str = f" [{'OK' if v.get('ok') else 'FAIL: ' + str(v.get('status') or v.get('error'))}]"
                params_str = f" {link.params}" if link.params else ""
                typer.echo(f"  * {line_str}{link.url}{label_str}{val_str}{params_str}")

    if combined_res.valid_count == 0:
        raise typer.Exit(code=1)


@app.command("run-links", rich_help_panel="🚀 Scraping & Rastreo Principal")
def run_links(
    sources: Annotated[
        list[str],
        typer.Argument(
            help="Path(s) to .txt/.md files, direct URL(s) (http/https), or '-' for stdin.",
        ),
    ],
    tech: Annotated[
        str,
        typer.Option(
            "--tech",
            "-t",
            help=(
                "Technology slug for the run (default: 'adhoc'). 'adhoc' writes "
                "<output>/adhoc/<run_id>/; a concrete tech writes "
                "<output>/<tech>/adhoc/."
            ),
        ),
    ] = "adhoc",
    concurrency: Annotated[
        int,
        typer.Option(
            "--concurrency",
            "-c",
            min=1,
            help="Worker concurrency (threads).",
        ),
    ] = 2,
    output_dir: Annotated[
        Path | None,
        typer.Option(
            "--output-dir",
            "-o",
            help=(
                "Base output directory. tech='adhoc' writes <dir>/adhoc/<run_id>/; "
                "a concrete tech writes <dir>/<tech>/adhoc/."
            ),
        ),
    ] = None,
    render_js: Annotated[
        bool,
        typer.Option(
            "--render-js",
            help="Force Playwright rendering for SPAs.",
        ),
    ] = False,
    limit: Annotated[
        int | None,
        typer.Option(
            "--limit",
            "-n",
            min=1,
            help="Maximum number of links to process.",
        ),
    ] = None,
    wait: Annotated[
        bool,
        typer.Option(
            "--wait/--no-wait",
            help="Wait for workers to finish processing and generate markdown.",
        ),
    ] = True,
    db_path: Annotated[
        Path | None,
        typer.Option(
            "--db-path",
            help="SQLite database path.",
        ),
    ] = None,
    json_output: Annotated[
        bool,
        typer.Option(
            "--json",
            help="Output summary as JSON.",
        ),
    ] = False,
    log_file: Annotated[
        Path | None,
        typer.Option(
            "--log-file",
            help="Path to write execution log.txt (default: <output_dir>/runs/<run_id>/log.txt).",
        ),
    ] = None,
    tail: Annotated[
        bool,
        typer.Option(
            "--tail",
            "-f",
            help="Stream log.txt in real time to console.",
        ),
    ] = False,
    crawl_associated: Annotated[
        bool,
        typer.Option(
            "--crawl-associated",
            "-a",
            help="Discover and scrape all associated documentation links for each URL.",
        ),
    ] = False,
    mermaid_tables: Annotated[
        bool,
        typer.Option(
            "--mermaid-tables/--no-mermaid-tables",
            help="Convert HTML/Markdown tables to Mermaid diagrams in output files.",
        ),
    ] = True,
    dedupe: Annotated[
        bool,
        typer.Option(
            "--dedupe/--no-dedupe",
            help="Remove Markdown files whose body is identical to an earlier page.",
        ),
    ] = True,
    insecure: Annotated[
        bool,
        typer.Option(
            "--insecure",
            "-k",
            help="Disable SSL/TLS certificate verification.",
        ),
    ] = False,
    ca_bundle: Annotated[
        Path | None,
        typer.Option(
            "--ca-bundle",
            help="Path to custom CA certificate bundle for SSL verification.",
        ),
    ] = None,
) -> None:
    """Orchestrate an end-to-end ad-hoc scraping run from files (.txt/.md) or URLs (Fase 63/64)."""
    import sys
    from concurrent.futures import FIRST_COMPLETED
    from concurrent.futures import wait as wait_futures

    from docscraper.core.config import reset_settings_cache
    from docscraper.core.models import PageStatus
    from docscraper.core.run_logger import get_or_create_run_logger
    from docscraper.discover.file_links import combine_link_sources
    from docscraper.pipeline import enqueue_adhoc_run

    if mermaid_tables:
        os.environ["DOCSCRAPER_MERMAID_TABLES"] = "1"
    else:
        os.environ["DOCSCRAPER_MERMAID_TABLES"] = "0"

    if db_path is not None:
        os.environ["DOCSCRAPER_DB_PATH"] = str(db_path)
        reset_settings_cache()

    if output_dir is not None:
        os.environ["DOCSCRAPER_OUTPUT_DIR"] = str(output_dir)
        reset_settings_cache()

    settings = load_settings()
    if insecure:
        settings.http_verify_ssl = False
    if ca_bundle:
        settings.http_ca_bundle = str(ca_bundle)
    settings.ensure_paths()

    source_label = sources[0] if len(sources) == 1 else ", ".join(sources)
    res = combine_link_sources(sources)
    if not res.links:
        typer.echo(f"Error: no valid links found in source {source_label}", err=True)
        if json_output:
            typer.echo(
                _json.dumps(
                    {
                        "ok": False,
                        "error": "no_valid_links",
                        "errors": [e.error for e in res.errors],
                    }
                )
            )
        raise typer.Exit(code=1)

    if crawl_associated and res.links:
        import asyncio

        from docscraper.discover.associated import discover_all_associated
        from docscraper.discover.file_links import ParsedLink

        seed_urls = [lnk.url for lnk in res.links]
        discovered = asyncio.run(discover_all_associated(seed_urls))
        all_expanded = []
        seen_exp: set[str] = set()
        for idx, u in enumerate(discovered["all_urls"], start=1):
            if u not in seen_exp:
                seen_exp.add(u)
                all_expanded.append(ParsedLink(url=u, line_number=idx, raw_url=u))
        res.links = all_expanded

    all_direct = all(s.startswith("http://") or s.startswith("https://") for s in sources)
    all_files = all(
        not (s.startswith("http://") or s.startswith("https://")) and s != "-" for s in sources
    )
    if all_direct:
        source_type = "direct"
    elif all_files:
        source_type = "file"
    else:
        source_type = "mixed"
    source_errors = [
        {"line": err.line_number, "error": err.error, "source": err.source_file}
        for err in res.errors
    ]
    store = Store.open(settings.db_path)
    try:
        run_obj, pages, jobs = enqueue_adhoc_run(
            store,
            res.links,
            tech=tech,
            name=source_label,
            render_js=render_js,
            limit=limit,
            source_type=source_type,
        )

        announce_run(run_obj.id)
        rlog = get_or_create_run_logger(run_obj.id, log_path=log_file)
        rlog.set_total_links(len(pages))
        for idx, page in enumerate(pages, start=1):
            rlog.log_discover(
                str(page.source_url),
                origin=source_label,
                link_index=idx,
                total_links=len(pages),
            )

        if not wait:
            payload = {
                "ok": True,
                "run_id": run_obj.id,
                "tech": run_obj.tech,
                "total_links": len(res.links),
                "enqueued_jobs": len(jobs),
                "source_errors": source_errors,
                "log_file": str(rlog.log_path),
            }
            if json_output:
                typer.echo(_json.dumps(payload))
            else:
                typer.echo(
                    f"Ad-hoc run {run_obj.id} enqueued ({len(pages)} pages, {len(jobs)} jobs)."
                )
            return

        tail_pos = 0

        def _flush_tail() -> None:
            nonlocal tail_pos
            if not tail or not rlog.log_path.exists():
                return
            with open(rlog.log_path, encoding="utf-8") as f:
                f.seek(tail_pos)
                chunk = f.read()
                tail_pos = f.tell()
                if chunk:
                    sys.stdout.write(chunk)
                    sys.stdout.flush()

        _flush_tail()

        worker_id = f"cli-adhoc-{uuid.uuid4().hex[:6]}"
        with ThreadPoolExecutor(max_workers=concurrency, thread_name_prefix=worker_id) as executor:
            active_futs: set[Any] = set()
            while True:
                store.queue.reap_expired()
                current_run = store.runs.find_by_id(run_obj.id)
                if current_run and current_run.status.value == "cancelled":
                    break
                pending = store.fetchone(
                    "SELECT COUNT(*) AS c FROM jobs WHERE run_id = ? AND status IN ('queued', 'running')",
                    (run_obj.id,),
                )
                count = int(pending["c"]) if pending else 0
                if count == 0 and not active_futs:
                    break

                claimed_any = False
                while len(active_futs) < concurrency:
                    job = store.queue.claim_next(worker_id, lease_seconds=60)
                    if job is None:
                        break
                    claimed_any = True
                    fut = executor.submit(
                        _execute_one_job, str(settings.db_path), job.id, worker_id, 60
                    )
                    active_futs.add(fut)

                if active_futs:
                    _done, active_futs = wait_futures(
                        active_futs, timeout=0.1, return_when=FIRST_COMPLETED
                    )
                elif not claimed_any:
                    time.sleep(0.1)

                _flush_tail()

        if dedupe:
            _dedupe_run_markdowns(store, settings.output_dir, run_obj.id, rlog)

        diag = rlog.log_summary()
        _flush_tail()

        run_pages = store.pages.list_for_run(run_obj.id)
        converted = [p for p in run_pages if p.markdown_path]
        failed = [p for p in run_pages if p.status == PageStatus.FAILED]
        duplicates = [p for p in run_pages if p.status == PageStatus.DUPLICATE]

        payload = {
            "ok": len(failed) == 0,
            "run_id": run_obj.id,
            "tech": run_obj.tech,
            "total_links": len(pages),
            "converted_count": len(converted),
            "duplicate_count": len(duplicates),
            "duplicate_urls": [str(p.source_url) for p in duplicates],
            "failed_count": len(failed),
            "markdown_paths": [p.markdown_path for p in converted],
            "source_errors": source_errors,
            "log_file": str(rlog.log_path),
            "diagnostics": diag.to_dict(),
        }

        if json_output:
            typer.echo(_json.dumps(payload))
        else:
            if not tail:
                typer.echo(
                    f"Run {run_obj.id} completed: {len(converted)}/{len(pages)} converted, "
                    f"{len(duplicates)} duplicate(s), {len(failed)} failed."
                )
                for p in converted:
                    typer.echo(f"  * {p.source_url} -> {p.markdown_path}")
                typer.echo(f"  * Log: {rlog.log_path}")
    finally:
        store.close()


def _run_crawl(recorder: Any, crawl: Any) -> Any:
    """Run a crawl coroutine; exit 130 if its run was cancelled elsewhere."""
    from docscraper.crawl.recorder import CrawlCancelled, run_recorded

    try:
        return run_recorded(recorder, crawl)
    except CrawlCancelled as exc:
        typer.echo(f"Crawl cancelled (run {exc}).", err=True)
        raise typer.Exit(code=130) from exc


def _run_docc_crawl(
    *,
    seed_urls: list[str],
    output_dir: Path | None,
    base_out: Path,
    tech: str | None,
    site_config: Any,
    concurrency: int,
    limit: int | None,
    mermaid_tables: bool,
    layout_mode: str,
    bundle: bool,
    dedupe: bool,
    settings: Any,
    json_output: bool,
) -> None:
    """Crawl a DocC archive through its JSON payloads (no browser involved)."""
    from docscraper.crawl.docc import execute_docc_crawl
    from docscraper.crawl.recorder import CrawlRecorder
    from docscraper.crawl.runner import crawl_root_dir

    root_name = output_dir.name if output_dir else (tech or "docc")
    executions: list[Any] = []

    for seed in seed_urls:
        typer.echo(f"Crawling DocC archive from [{seed}] using JSON payloads...")
        recorder = CrawlRecorder.start(
            settings.db_path,
            tech=tech or root_name,
            seed_url=seed,
            root_dir=crawl_root_dir(base_out, root_name),
            urls=[],
            limit=limit,
        )
        result = _run_crawl(
            recorder,
            execute_docc_crawl(
                seed_url=seed,
                output_base_dir=base_out,
                tech=tech,
                root_folder_name=root_name,
                concurrency=concurrency,
                limit=limit,
                mermaid_tables=mermaid_tables,
                layout_mode=layout_mode,
                settings=settings,
                site_config=site_config,
                bundle=bundle,
                dedupe=dedupe,
                on_page=recorder.page_done if recorder else None,
            ),
        )
        if recorder is not None:
            recorder.finish(duplicates=result.duplicate_urls)
        executions.append(result)
        typer.echo(f"  * Pages written:  {result.successful_count}")
        typer.echo(f"  * Failed:         {result.failed_count}")
        typer.echo(f"  * Duration:       {result.duration_seconds:.1f}s")
        typer.echo(f"  * Output dir:     {result.root_dir}")
        typer.echo(f"  * Summary (MD):   {result.summary_md_path}")
        typer.echo(f"  * Summary (JSON): {result.summary_json_path}")
        typer.echo(f"  * Log file:       {result.log_path}")
        if result.bundle_path:
            typer.echo(f"  * Bundle (MD):    {result.bundle_path}")
        if result.failed_urls:
            typer.echo("\n  [Failed URLs]:")
            for failed_url, failed_error in result.failed_urls[:10]:
                typer.echo(f"    - {failed_url} -> {failed_error}")
            if len(result.failed_urls) > 10:
                typer.echo(f"    ... and {len(result.failed_urls) - 10} more failed URLs")

    if json_output:
        payload = {
            "ok": all(r.ok for r in executions) if executions else True,
            "seed_count": len(seed_urls),
            "executions": [
                {
                    "root_dir": str(r.root_dir),
                    "planned": r.total_planned,
                    "succeeded": r.successful_count,
                    "failed": r.failed_count,
                    "duration_seconds": r.duration_seconds,
                    "summary_md_path": str(r.summary_md_path),
                    "summary_json_path": str(r.summary_json_path),
                    "bundle_path": str(r.bundle_path) if r.bundle_path else None,
                    "log_path": str(r.log_path),
                    "failed_urls": r.failed_urls,
                    "sections": r.sections,
                }
                for r in executions
            ],
        }
        typer.echo(_json.dumps(payload, indent=2))


@app.command("web", rich_help_panel="🚀 Scraping & Rastreo Principal")
def web(
    url: Annotated[str, typer.Argument(help="Address of any website, or of one page.")],
    output: Annotated[
        Path | None,
        typer.Option(
            "--output",
            "-o",
            help="Markdown file to write (default: out/web/<site>.md).",
        ),
    ] = None,
    only_page: Annotated[
        bool,
        typer.Option("--only-page", help="Convert this page without following its links."),
    ] = False,
    limit: Annotated[
        int | None,
        typer.Option("--limit", "-n", min=1, help="Max pages to include (never above 2000)."),
    ] = None,
    concurrency: Annotated[
        int,
        typer.Option("--concurrency", "-c", min=1, help="Pages to download at the same time."),
    ] = 4,
    insecure: Annotated[
        bool,
        typer.Option("--insecure", help="Accept invalid TLS certificates."),
    ] = False,
    ca_bundle: Annotated[
        Path | None,
        typer.Option("--ca-bundle", help="Custom CA certificate bundle (PEM)."),
    ] = None,
    json_output: Annotated[
        bool, typer.Option("--json", help="End with a JSON line describing the result.")
    ] = False,
) -> None:
    """Scan a website and leave everything in ONE Markdown file.

    It takes the pages under the address you give, from the sitemap or by
    following links, and joins them with an index. Internal links point to
    the page inside the file.
    """
    import asyncio

    from docscraper.crawl.recorder import CrawlRecorder, PageOutcome
    from docscraper.crawl.single_file import single_file_name
    from docscraper.crawl.web import WEB_FOLDER, WebScanError, find_pages, scan_to_file
    from docscraper.tui.commands import FormError, normalize_doc_url

    def fail(message: str) -> typer.Exit:
        typer.echo(f"Error: {message}", err=True)
        if json_output:
            typer.echo(_json.dumps({"ok": False, "error": message}, ensure_ascii=False))
        return typer.Exit(code=1)

    try:
        seed_url = normalize_doc_url(url)
    except FormError as exc:
        raise fail(str(exc)) from exc

    settings = load_settings()
    if insecure:
        settings.http_verify_ssl = False
    if ca_bundle:
        settings.http_ca_bundle = str(ca_bundle)
    settings.ensure_paths()
    # Tables stay as tables: the point is one file that reads anywhere.
    os.environ["DOCSCRAPER_MERMAID_TABLES"] = "0"

    name = single_file_name(seed_url, only_page=only_page)
    if output is None:
        target = settings.output_dir / WEB_FOLDER / f"{name}.md"
    elif output.is_dir():
        target = output / f"{name}.md"
    elif output.suffix.lower() in {".md", ".markdown"}:
        target = output
    else:
        target = output.with_name(f"{output.name}.md")
    target = target.absolute()

    typer.echo(f"Looking for pages in {seed_url}...")
    try:
        site = asyncio.run(
            find_pages(
                seed_url,
                settings,
                only_page=only_page,
                limit=limit,
                concurrency=concurrency,
                on_progress=lambda found: typer.echo(f"  {found} page(s) found"),
            )
        )
    except WebScanError as exc:
        raise fail(str(exc)) from exc
    total = len(site.urls)
    typer.echo(f"{total} page(s) to convert.")
    if site.truncated:
        typer.echo("  There are more pages: the limit was reached.")
    if site.robots_skipped:
        typer.echo(f"  {site.robots_skipped} link(s) skipped because of robots.txt.")

    log_dir = settings.data_dir / WEB_FOLDER / name
    recorder = CrawlRecorder.start(
        settings.db_path,
        tech=WEB_FOLDER,
        seed_url=seed_url,
        root_dir=log_dir,
        urls=site.urls,
        limit=limit,
    )
    done = 0

    def page_done(outcome: PageOutcome) -> None:
        nonlocal done
        done += 1
        if recorder is not None:
            recorder.page_done(outcome)
        detail = "" if outcome.ok else f" -> {outcome.error}"
        typer.echo(f"  [{done}/{total}] {'✓' if outcome.ok else '✗'} {outcome.url}{detail}")

    try:
        result = _run_crawl(
            recorder,
            scan_to_file(
                site,
                target,
                settings,
                concurrency=concurrency,
                log_path=log_dir / "crawl.log",
                on_page=page_done,
            ),
        )
    except OSError as exc:
        raise fail(f"No se pudo escribir {target}: {exc}") from exc
    if recorder is not None:
        recorder.finish(duplicates=result.duplicates)
    if result.path is None:
        raise fail(f"No se pudo leer ninguna página de {seed_url}.")

    typer.echo(f"\n{result.pages} page(s) in {result.path}")
    if result.duplicates:
        typer.echo(f"  {len(result.duplicates)} repeated page(s) left out.")
    if result.failed:
        typer.echo(f"  {len(result.failed)} page(s) could not be read; see the end of the file.")
    without_browser = site.needs_js and result.thin
    if without_browser:
        typer.echo(
            "  This site is drawn by JavaScript and hardly any text came out. "
            "Install the browser: playwright install chromium"
        )
    if json_output:
        payload = {
            "ok": True,
            "file": str(result.path),
            "bytes": result.path.stat().st_size,
            "pages": result.pages,
            "duplicates": len(result.duplicates),
            "failed": len(result.failed),
            "truncated": site.truncated,
            "robots_skipped": site.robots_skipped,
            "needs_browser": without_browser,
            "seconds": round(result.seconds, 2),
        }
        typer.echo(_json.dumps(payload, ensure_ascii=False))


@app.command("crawl-links", rich_help_panel="🚀 Scraping & Rastreo Principal")
def crawl_links(
    sources: Annotated[
        list[str],
        typer.Argument(
            help="Path(s) to .txt/.md file or direct documentation URLs, optionally followed by [output_dir] and [tech].",
        ),
    ],
    scrape: Annotated[
        bool | None,
        typer.Option(
            "--scrape/--no-scrape",
            help="Immediately scrape all discovered associated links.",
        ),
    ] = None,
    concurrency: Annotated[
        int,
        typer.Option(
            "--concurrency",
            "-c",
            min=1,
            help="Worker concurrency for scraping.",
        ),
    ] = 2,
    output_dir: Annotated[
        Path | None,
        typer.Option(
            "--output-dir",
            "-o",
            help="Output directory for scraped markdown files.",
        ),
    ] = None,
    tech: Annotated[
        str | None,
        typer.Option(
            "--tech",
            "-t",
            help="Technology slug filter (e.g. 'next', 'react', 'uv').",
        ),
    ] = None,
    limit: Annotated[
        int | None,
        typer.Option(
            "--limit",
            "-n",
            min=1,
            help="Max links to process per technology.",
        ),
    ] = None,
    save_lists: Annotated[
        bool,
        typer.Option(
            "--save-lists",
            help="Save discovered link lists to disk in out/discovered/.",
        ),
    ] = True,
    mermaid_tables: Annotated[
        bool,
        typer.Option(
            "--mermaid-tables/--no-mermaid-tables",
            help="Convert HTML/Markdown tables to Mermaid diagrams in output files.",
        ),
    ] = True,
    json_output: Annotated[
        bool,
        typer.Option(
            "--json",
            help="Output JSON summary.",
        ),
    ] = False,
    layout: Annotated[
        str,
        typer.Option(
            "--layout",
            "-l",
            help="File layout mode: hierarchical, flat, by-section, numbered, nested.",
        ),
    ] = "hierarchical",
    flat: Annotated[
        bool,
        typer.Option(
            "--flat",
            help="Shortcut for --layout flat (all files in one single folder without subfolders).",
        ),
    ] = False,
    bundle: Annotated[
        bool,
        typer.Option(
            "--bundle/--no-bundle",
            help="Generate a consolidated single Markdown file (combined.md) with Table of Contents.",
        ),
    ] = False,
    dedupe: Annotated[
        bool,
        typer.Option(
            "--dedupe/--no-dedupe",
            help="Remove Markdown files whose body is identical to an earlier plan entry.",
        ),
    ] = True,
    insecure: Annotated[
        bool,
        typer.Option(
            "--insecure",
            "-k",
            help="Disable SSL/TLS certificate verification.",
        ),
    ] = False,
    ca_bundle: Annotated[
        Path | None,
        typer.Option(
            "--ca-bundle",
            help="Path to custom CA certificate bundle for SSL verification.",
        ),
    ] = None,
    discovered_list: Annotated[
        Path | None,
        typer.Option(
            "--discovered-list",
            help="Reuse a saved link list (see --save-lists) instead of discovering again.",
        ),
    ] = None,
) -> None:
    """Discover all associated links for documentation URLs, save inventories and optionally scrape all (Fase Crawl)."""
    import asyncio

    from docscraper.crawl.plan import build_crawl_plan, persist_crawl_plan
    from docscraper.crawl.recorder import CrawlRecorder
    from docscraper.crawl.runner import crawl_root_dir, execute_crawl_plan
    from docscraper.discover.associated import discover_all_associated
    from docscraper.discover.file_links import parse_links_source

    effective_layout = "flat" if flat else layout

    def _looks_like_domain_url(val: str) -> bool:
        v = val.strip()
        if v.startswith(("http://", "https://")):
            return True
        if v.startswith(("/", "./", "../", "~")) or Path(v).is_file() or Path(v).is_dir():
            return False
        parts = v.split("/", 1)
        domain = parts[0]
        return "." in domain and not domain.endswith((".txt", ".md", ".yaml", ".yml", ".json"))

    actual_sources: list[str] = []
    pos_output_dir: Path | None = None
    pos_tech: str | None = None

    for idx, item in enumerate(sources):
        item_str = str(item).strip()
        if _looks_like_domain_url(item_str) and not item_str.startswith(("http://", "https://")):
            item_str = "https://" + item_str

        is_url = item_str.startswith("http://") or item_str.startswith("https://")
        is_file = (
            Path(item_str).is_file()
            or item_str.endswith(".txt")
            or item_str.endswith(".md")
            or item_str.endswith(".yaml")
            or item_str.endswith(".yml")
        )

        if idx == 0 or is_url or is_file:
            actual_sources.append(item_str)
        elif pos_output_dir is None and (
            "/" in item_str
            or "\\" in item_str
            or item_str.startswith(".")
            or item_str.startswith("~")
            or Path(item_str).is_dir()
            or (idx == 1 and len(sources) >= 3)
            or (idx == 1 and not site_config_path(item_str).is_file())
        ):
            pos_output_dir = Path(item_str)
        elif pos_tech is None:
            pos_tech = item_str
        else:
            actual_sources.append(item_str)

    if output_dir is None and pos_output_dir is not None:
        output_dir = pos_output_dir

    if tech is None and pos_tech is not None:
        tech = pos_tech

    effective_scrape = (scrape is True) or (scrape is None and output_dir is not None)

    if mermaid_tables:
        os.environ["DOCSCRAPER_MERMAID_TABLES"] = "1"
    else:
        os.environ["DOCSCRAPER_MERMAID_TABLES"] = "0"

    seed_urls: list[str] = []
    for src in actual_sources:
        if _looks_like_domain_url(src) and not src.startswith(("http://", "https://")):
            src = "https://" + src
        parsed = parse_links_source(src)
        for link in parsed.links:
            if link.url not in seed_urls:
                seed_urls.append(link.url)
        if not parsed.links and src.startswith(("http://", "https://")):
            seed_urls.append(src)

    if not seed_urls:
        typer.echo("Error: no valid seed URLs found in sources.", err=True)
        raise typer.Exit(code=1)

    settings = load_settings()
    if insecure:
        settings.http_verify_ssl = False
    if ca_bundle:
        settings.http_ca_bundle = str(ca_bundle)
    settings.ensure_paths()
    base_out = output_dir or settings.output_dir

    docc_site = None
    if tech:
        from docscraper.crawl.runner import load_site_config

        docc_site = load_site_config(tech)
    if (
        docc_site is not None
        and not flat
        and layout == "hierarchical"
        and docc_site.adapter_config.get("crawl_layout")
    ):
        effective_layout = str(docc_site.adapter_config["crawl_layout"])
    if docc_site is not None and docc_site.adapter == "docc":
        _run_docc_crawl(
            seed_urls=seed_urls,
            output_dir=output_dir,
            base_out=base_out,
            tech=tech,
            site_config=docc_site,
            concurrency=concurrency,
            limit=limit,
            mermaid_tables=mermaid_tables,
            layout_mode=effective_layout,
            bundle=bundle,
            dedupe=dedupe,
            settings=settings,
            json_output=json_output,
        )
        return

    if discovered_list is not None:
        known = [link.url for link in parse_links_source(str(discovered_list)).links]
        typer.echo(f"Using {len(known)} previously discovered link(s) from {discovered_list}.")
        results: Any = {
            "by_seed": {},
            "by_tech": {(tech or "adhoc").lower(): known},
            "all_urls": known,
        }
    else:
        typer.echo(
            f"Discovering associated documentation links for {len(seed_urls)} seed URL(s)..."
        )
        results = asyncio.run(discover_all_associated(seed_urls))
    by_tech = results["by_tech"]
    by_seed = results.get("by_seed", {})
    all_discovered = results["all_urls"]

    for seed, u_list in by_seed.items():
        typer.echo(f"  * Seed [{seed}]: {len(u_list)} documentation link(s) discovered.")

    # Filter by tech if explicitly requested
    if tech:
        norm_tech = tech.lower()
        if norm_tech in by_tech:
            by_tech = {norm_tech: by_tech[norm_tech]}
        elif norm_tech == "next" and "nextjs" in by_tech:
            by_tech = {"nextjs": by_tech["nextjs"]}
        elif norm_tech == "nextjs" and "next" in by_tech:
            by_tech = {"next": by_tech["next"]}
        elif norm_tech in {"actix-web", "actix_web"} and "actix" in by_tech:
            by_tech = {"actix": by_tech["actix"]}
        else:
            matched = {k: v for k, v in by_tech.items() if norm_tech in k.lower()}
            if matched:
                by_tech = matched
        all_discovered = [u for u_list in by_tech.values() for u in u_list]
    elif len(by_tech) == 1:
        tech = next(iter(by_tech.keys()))

    if save_lists:
        disc_dir = base_out / "discovered"
        disc_dir.mkdir(parents=True, exist_ok=True)
        all_txt = disc_dir / "all_associated_links.txt"
        all_txt.write_text("\n".join(all_discovered) + "\n", encoding="utf-8")
        for t_key, u_list in by_tech.items():
            tech_txt = disc_dir / f"{t_key}.txt"
            tech_txt.write_text("\n".join(u_list) + "\n", encoding="utf-8")

    # Build and persist CrawlPlan for each seed URL
    seed_plans = []
    for seed in seed_urls:
        plan = build_crawl_plan(
            seed_url=seed,
            discovered_urls=all_discovered,
            discovery_strategy="Sitemap XML / Cascade",
            concurrency=concurrency,
            root_folder_name=output_dir.name if output_dir else tech,
            layout_mode=effective_layout,
        )
        plan_path = persist_crawl_plan(plan, base_out)
        seed_plans.append((seed, plan, plan_path))

    for seed, plan, plan_path in seed_plans:
        typer.echo(f"\n=== Crawl Plan Computed for Seed [{seed}] ===")
        typer.echo(f"  * Root folder name: {plan.root_folder_name}")
        typer.echo(f"  * Layout mode:      {plan.layout_mode}")
        typer.echo(f"  * Plan file saved:  {plan_path}")
        typer.echo(f"  * Total URLs in scope: {plan.total_urls}")
        typer.echo("  * Sections detected:")
        for sec, cnt in plan.sections_count.items():
            typer.echo(f"      - {sec}: {cnt} URL(s)")
        typer.echo(f"  * Global concurrency: {plan.concurrency}")

    execution_summaries = []
    if effective_scrape:
        for seed, plan, _plan_path in seed_plans:
            recorder = CrawlRecorder.start(
                settings.db_path,
                tech=tech if tech and tech != "adhoc" else plan.root_folder_name,
                seed_url=seed,
                root_dir=crawl_root_dir(base_out, plan.root_folder_name),
                urls=[page.url for page in plan.pages[:limit]],
                limit=limit,
            )
            typer.echo(
                f"\nInitiating concurrent scraping for {plan.root_folder_name} ({plan.total_urls} URLs, max concurrency {concurrency})..."
            )

            import sys

            is_interactive = sys.stdout.isatty()
            if is_interactive:
                from rich.progress import (
                    BarColumn,
                    MofNCompleteColumn,
                    Progress,
                    SpinnerColumn,
                    TaskProgressColumn,
                    TextColumn,
                    TimeElapsedColumn,
                    TimeRemainingColumn,
                )

                with Progress(
                    SpinnerColumn(),
                    TextColumn("[bold cyan]{task.description}"),
                    BarColumn(),
                    TaskProgressColumn(),
                    MofNCompleteColumn(),
                    TimeElapsedColumn(),
                    TimeRemainingColumn(),
                ) as progress_bar:
                    task_id = progress_bar.add_task(
                        f"Scraping {plan.root_folder_name}", total=plan.total_urls
                    )

                    def _progress_reporter_interactive(
                        done: int, total: int, target: str, ok: bool, t_id: Any = task_id
                    ) -> None:
                        status_symbol = "✓" if ok else "✗"
                        short_target = (
                            target if len(target) <= 50 else f"{target[:25]}...{target[-20:]}"
                        )
                        progress_bar.update(
                            t_id,
                            completed=done,
                            total=total,
                            description=f"[{status_symbol}] {short_target}",
                        )

                    exec_res = _run_crawl(
                        recorder,
                        execute_crawl_plan(
                            plan=plan,
                            output_base_dir=base_out,
                            tech=tech,
                            limit=limit,
                            mermaid_tables=mermaid_tables,
                            settings=settings,
                            progress_callback=_progress_reporter_interactive,
                            bundle=bundle,
                            dedupe=dedupe,
                            on_page=recorder.page_done if recorder else None,
                        ),
                    )
            else:

                def _progress_reporter_batch(done: int, total: int, target: str, ok: bool) -> None:
                    if done <= 5 or done % 10 == 0 or done == total:
                        status_symbol = "✓" if ok else "✗"
                        percent = (done / total * 100.0) if total > 0 else 0.0
                        typer.echo(f"  [{done}/{total}] ({percent:.1f}%) {status_symbol} {target}")

                exec_res = _run_crawl(
                    recorder,
                    execute_crawl_plan(
                        plan=plan,
                        output_base_dir=base_out,
                        tech=tech,
                        limit=limit,
                        mermaid_tables=mermaid_tables,
                        settings=settings,
                        progress_callback=_progress_reporter_batch,
                        bundle=bundle,
                        dedupe=dedupe,
                        on_page=recorder.page_done if recorder else None,
                    ),
                )

            if recorder is not None:
                recorder.finish(duplicates=exec_res.duplicate_urls)
            execution_summaries.append(exec_res)

            typer.echo(f"\n--- Scraping Summary [{plan.root_folder_name}] ---")
            typer.echo(f"  * Planned:       {exec_res.total_planned}")
            typer.echo(f"  * Succeeded:     {exec_res.successful_count}")
            typer.echo(f"  * Duplicates:    {exec_res.duplicate_count}")
            typer.echo(f"  * Failed:        {exec_res.failed_count}")
            typer.echo(f"  * Duration:      {exec_res.duration_seconds:.2f}s")
            typer.echo(f"  * Plan file:     {exec_res.plan_path}")
            if exec_res.summary_md_path:
                typer.echo(f"  * Summary (MD):  {exec_res.summary_md_path}")
            if exec_res.summary_json_path:
                typer.echo(f"  * Summary (JSON):{exec_res.summary_json_path}")
            if exec_res.bundle_path:
                typer.echo(f"  * Bundle (MD):   {exec_res.bundle_path}")
            if exec_res.log_path:
                typer.echo(f"  * Log file:      {exec_res.log_path}")
            typer.echo(f"  * Output dir:    {exec_res.root_dir}")

            if exec_res.failed_urls:
                typer.echo("\n  [Failed URLs]:")
                for f_url, f_err in exec_res.failed_urls[:10]:
                    typer.echo(f"    - {f_url} -> {f_err}")
                if len(exec_res.failed_urls) > 10:
                    typer.echo(f"    ... and {len(exec_res.failed_urls) - 10} more failed URLs")

    if json_output:
        payload = {
            "ok": all(r.ok for r in execution_summaries) if execution_summaries else True,
            "seed_count": len(seed_urls),
            "tech": tech,
            "plans": [
                {
                    "seed_url": p.seed_url,
                    "root_folder": p.root_folder_name,
                    "layout": p.layout_mode,
                    "total_urls": p.total_urls,
                    "sections": p.sections_count,
                    "plan_path": str(pp),
                }
                for _, p, pp in seed_plans
            ],
            "executions": [
                {
                    "root_dir": str(r.root_dir),
                    "planned": r.total_planned,
                    "succeeded": r.successful_count,
                    "failed": r.failed_count,
                    "duration_seconds": r.duration_seconds,
                    "plan_path": str(r.plan_path),
                    "summary_md_path": str(r.summary_md_path) if r.summary_md_path else None,
                    "summary_json_path": str(r.summary_json_path) if r.summary_json_path else None,
                    "bundle_path": str(r.bundle_path) if r.bundle_path else None,
                    "log_path": str(r.log_path) if r.log_path else None,
                    "failed_urls": r.failed_urls,
                }
                for r in execution_summaries
            ],
        }
        typer.echo(_json.dumps(payload, indent=2))


@app.command("crawl-link", rich_help_panel="🚀 Scraping & Rastreo Principal")
def crawl_link(
    sources: Annotated[
        list[str],
        typer.Argument(
            help="Documentation URL or file path, optionally followed by [output_dir] and [tech].",
        ),
    ],
    scrape: Annotated[
        bool | None,
        typer.Option(
            "--scrape/--no-scrape",
            help="Immediately scrape all discovered associated links.",
        ),
    ] = None,
    concurrency: Annotated[
        int,
        typer.Option(
            "--concurrency",
            "-c",
            min=1,
            help="Worker concurrency for scraping.",
        ),
    ] = 2,
    output_dir: Annotated[
        Path | None,
        typer.Option(
            "--output-dir",
            "-o",
            help="Output directory for scraped markdown files.",
        ),
    ] = None,
    tech: Annotated[
        str | None,
        typer.Option(
            "--tech",
            "-t",
            help="Technology slug filter (e.g. 'next', 'react', 'uv').",
        ),
    ] = None,
    limit: Annotated[
        int | None,
        typer.Option(
            "--limit",
            "-n",
            min=1,
            help="Max links to process per technology.",
        ),
    ] = None,
    save_lists: Annotated[
        bool,
        typer.Option(
            "--save-lists",
            help="Save discovered link lists to disk in out/discovered/.",
        ),
    ] = True,
    mermaid_tables: Annotated[
        bool,
        typer.Option(
            "--mermaid-tables/--no-mermaid-tables",
            help="Convert HTML/Markdown tables to Mermaid diagrams in output files.",
        ),
    ] = True,
    json_output: Annotated[
        bool,
        typer.Option(
            "--json",
            help="Output JSON summary.",
        ),
    ] = False,
    layout: Annotated[
        str,
        typer.Option(
            "--layout",
            "-l",
            help="File layout mode: hierarchical, flat, by-section, numbered, nested.",
        ),
    ] = "hierarchical",
    flat: Annotated[
        bool,
        typer.Option(
            "--flat",
            help="Shortcut for --layout flat (all files in one single folder without subfolders).",
        ),
    ] = False,
    bundle: Annotated[
        bool,
        typer.Option(
            "--bundle/--no-bundle",
            help="Generate a consolidated single Markdown file (combined.md) with Table of Contents.",
        ),
    ] = False,
) -> None:
    """Discover all associated links for a single documentation URL and scrape to markdown with Mermaid tables."""
    return crawl_links(
        sources=sources,
        scrape=scrape,
        concurrency=concurrency,
        output_dir=output_dir,
        tech=tech,
        limit=limit,
        save_lists=save_lists,
        mermaid_tables=mermaid_tables,
        json_output=json_output,
        layout=layout,
        flat=flat,
        bundle=bundle,
    )


@app.command("paths", rich_help_panel="💻 Interactivo & Utilidades")
def paths(
    json_output: Annotated[
        bool,
        typer.Option("--json", help="Emit the resolved paths and latest runs as JSON."),
    ] = False,
) -> None:
    """Show the resolved DB, output, logs and config paths (plus latest runs)."""
    settings = load_settings()
    db_path = settings.db_path.resolve()
    output_dir = settings.output_dir.resolve()
    payload: dict[str, Any] = {
        "cwd": str(Path.cwd()),
        "config_dir": str(settings.config_dir.resolve()),
        "config_dir_exists": settings.config_dir.resolve().is_dir(),
        "data_dir": str(settings.data_dir.resolve()),
        "db_path": str(db_path),
        "db_exists": db_path.is_file(),
        "db_size_bytes": db_path.stat().st_size if db_path.is_file() else 0,
        "output_dir": str(output_dir),
        "logs_dir": str((output_dir / "runs").resolve()),
        "discovered_dir": str((output_dir / "discovered").resolve()),
        "error_samples_dir": str(settings.error_samples_dir.resolve()),
        "latest_runs": [],
    }

    if db_path.is_file():
        store = Store.open(db_path)
        try:
            for run in store.runs.list(limit=5):
                log_path = output_dir / "runs" / run.id / "log.txt"
                payload["latest_runs"].append(
                    {
                        "run_id": run.id,
                        "tech": run.tech,
                        "version": run.version,
                        "status": run.status.value,
                        "created_at": run.created_at.isoformat(),
                        "log_path": str(log_path),
                        "log_exists": log_path.is_file(),
                    }
                )
        finally:
            store.close()

    if json_output:
        typer.echo(_json.dumps(payload))
        return

    for key in (
        "cwd",
        "config_dir",
        "data_dir",
        "db_path",
        "db_exists",
        "db_size_bytes",
        "output_dir",
        "logs_dir",
        "discovered_dir",
        "error_samples_dir",
    ):
        typer.echo(f"{key}: {payload[key]}")
    runs = payload["latest_runs"]
    if isinstance(runs, list):
        for run in runs:
            typer.echo(
                f"run: {run['run_id']} tech={run['tech']} version={run['version']} "
                f"status={run['status']} log_exists={run['log_exists']} "
                f"log={run['log_path']}"
            )


@app.command("new-adapter", rich_help_panel="💻 Interactivo & Utilidades")
def new_adapter_cmd(
    tech: Annotated[str, typer.Argument(help="Technology slug, e.g. 'robyn'.")],
    name: Annotated[
        str | None,
        typer.Option("--name", help="Human-readable name (default: capitalized tech)."),
    ] = None,
    base_url: Annotated[
        str | None,
        typer.Option("--base-url", help="Documentation base URL."),
    ] = None,
    output_dir: Annotated[
        Path,
        typer.Option("--output-dir", help="Directory for configs/sites/<tech>.yaml."),
    ] = Path("configs/sites"),
    fixtures_dir: Annotated[
        Path,
        typer.Option("--fixtures-dir", help="Directory for test fixtures."),
    ] = Path("tests/fixtures"),
    tests_dir: Annotated[
        Path,
        typer.Option("--tests-dir", help="Directory for generated tests."),
    ] = Path("tests"),
    force: Annotated[
        bool,
        typer.Option("--force", help="Overwrite existing files."),
    ] = False,
) -> None:
    """Create the YAML config, fixture and test scaffold for a new adapter."""
    from docscraper.new_adapter import new_adapter

    try:
        result = new_adapter(
            tech,
            name=name,
            base_url=base_url,
            output_dir=output_dir,
            fixtures_dir=fixtures_dir,
            tests_dir=tests_dir,
            force=force,
        )
    except Exception as exc:
        typer.echo(_json.dumps({"ok": False, "error": str(exc)}))
        raise typer.Exit(code=1) from exc
    typer.echo(
        _json.dumps(
            {
                "ok": True,
                "tech": tech,
                "config_path": str(result.config_path),
                "fixture_path": str(result.fixture_path),
                "unit_test_path": str(result.unit_test_path),
                "integration_test_path": str(result.integration_test_path),
                "skipped_existing": [str(p) for p in result.skipped_existing],
            }
        )
    )


@app.command("logs", rich_help_panel="💻 Interactivo & Utilidades")
def logs(
    target: Annotated[
        str,
        typer.Argument(
            help="Run ID, tech name, or folder path (e.g. 'nextjs', 'actix', or a run UUID).",
        ),
    ],
    follow: Annotated[
        bool,
        typer.Option(
            "--follow",
            "-f",
            help="Follow log output in real time as new lines are appended.",
        ),
    ] = False,
    lines: Annotated[
        int,
        typer.Option(
            "--lines",
            "-n",
            min=1,
            help="Number of lines to show (default: 50).",
        ),
    ] = 50,
    json_mode: Annotated[
        bool,
        typer.Option(
            "--json",
            help="Output structured JSON records from .ndjson if available.",
        ),
    ] = False,
    output_dir: Annotated[
        Path | None,
        typer.Option(
            "--output-dir",
            "-o",
            help="Base output directory (default: settings.output_dir, normally ./out).",
        ),
    ] = None,
) -> None:
    """View and tail execution logs for a run or technology crawl."""
    import time
    from pathlib import Path

    settings = load_settings()
    base_dir = output_dir or settings.output_dir

    candidate_files: list[Path] = []
    direct = Path(target)
    if direct.is_file():
        candidate_files.append(direct)

    # Search common layout patterns
    if json_mode:
        candidate_files.extend(
            [
                base_dir / target / "crawl.ndjson",
                Path("out") / target / "crawl.ndjson",
                base_dir / "runs" / target / "events.ndjson",
                base_dir / "runs" / target / "crawl.ndjson",
                base_dir / target / "crawl.log",
                Path("out") / target / "crawl.log",
                base_dir / "runs" / target / "log.txt",
            ]
        )
    else:
        candidate_files.extend(
            [
                base_dir / target / "crawl.log",
                Path("out") / target / "crawl.log",
                base_dir / "runs" / target / "log.txt",
                base_dir / target / "crawl.ndjson",
                Path("out") / target / "crawl.ndjson",
                base_dir / "runs" / target / "events.ndjson",
            ]
        )

    # Check store by run_id
    with contextlib.suppress(Exception):
        store = Store.open(settings.db_path)
        try:
            run_obj = store.runs.get(target)
            if run_obj:
                candidate_files.insert(0, base_dir / "runs" / run_obj.id / "log.txt")
                crawl = crawl_info(run_obj)
                if crawl is not None:
                    suffix = ".ndjson" if json_mode else ".log"
                    candidate_files.insert(0, crawl.log_path.with_suffix(suffix))
        finally:
            store.close()

    log_file: Path | None = None
    for cand in candidate_files:
        if cand.is_file():
            log_file = cand
            break

    if not log_file:
        typer.echo(
            f"Error: No log file found for target '{target}'. Checked in {base_dir} and out/.",
            err=True,
        )
        raise typer.Exit(code=1)

    # Output existing lines
    raw_lines = log_file.read_text(encoding="utf-8", errors="replace").splitlines()
    tail_lines = raw_lines[-lines:] if lines and len(raw_lines) > lines else raw_lines

    if json_mode and log_file.suffix == ".ndjson":
        for line_item in tail_lines:
            typer.echo(line_item)
    elif json_mode:
        for line_item in tail_lines:
            typer.echo(_json.dumps({"line": line_item}))
    else:
        for line_item in tail_lines:
            typer.echo(line_item)

    if follow:
        try:
            with log_file.open("r", encoding="utf-8", errors="replace") as f:
                f.seek(0, 2)
                while True:
                    line = f.readline()
                    if line:
                        if json_mode and log_file.suffix != ".ndjson":
                            typer.echo(_json.dumps({"line": line.rstrip("\r\n")}))
                        else:
                            typer.echo(line.rstrip("\r\n"))
                    else:
                        time.sleep(0.25)
        except KeyboardInterrupt:
            pass


@app.command(rich_help_panel="⚙️ Pipeline & Conversión")
def fetch(
    tech: Annotated[str, typer.Argument(help="Tech key.")],
    url: Annotated[str, typer.Argument(help="URL to fetch.")],
    version: Annotated[
        str | None,
        typer.Option("--version", "-V", help="Concrete version to fetch."),
    ] = None,
    force: Annotated[
        bool,
        typer.Option(
            "--force",
            "-f",
            help="Bypass conditional GET (always re-download).",
        ),
    ] = False,
    no_robots: Annotated[
        bool,
        typer.Option(
            "--no-robots",
            help="Skip the robots.txt check (use only for trusted hosts).",
        ),
    ] = False,
) -> None:
    """Fetch the raw HTML for a technology's URLs (Phase 5: real fetch)."""
    from datetime import UTC, datetime

    from docscraper.core.models import Page, PageStatus, utcnow
    from docscraper.http import (
        HttpClient,
        conditional_headers_for_page,
        content_hash,
    )
    from docscraper.store import Store

    settings = load_settings()
    settings.ensure_paths()
    if version is None:
        typer.echo(_json.dumps({"ok": False, "error": "--version is required"}))
        raise typer.Exit(code=1)
    payload: dict[str, object] = {
        "tech": tech,
        "version": version,
        "url": url,
        "force": force,
        "no_robots": no_robots,
    }
    store = Store.open(settings.db_path)
    try:
        client = HttpClient.from_settings(settings)
        existing = store.pages.find_by_natural_key(tech, version, url)
        headers: dict[str, str] | None = None
        if not force:
            headers = conditional_headers_for_page(existing)
        try:
            result = client.fetch_sync(url, headers=headers)
        except Exception as exc:
            payload["ok"] = False
            payload["error"] = str(exc)
            typer.echo(_json.dumps(payload))
            raise typer.Exit(code=1) from exc
        body = result.body or b""
        last_modified_dt: datetime | None = None
        if result.last_modified:
            try:
                last_modified_dt = datetime.strptime(
                    result.last_modified, "%a, %d %b %Y %H:%M:%S GMT"
                ).replace(tzinfo=UTC)
            except ValueError:
                last_modified_dt = None
        if existing is not None:
            # Update in place: keeps the page's id stable so future references
            # (events, exports) keep working.
            existing = existing.model_copy(
                update={
                    "final_url": result.final_url,
                    "status": (PageStatus.SCRAPED if result.status == 200 else PageStatus.FAILED),
                    "etag": result.etag,
                    "last_modified": last_modified_dt,
                    "content_hash": content_hash(body) or None,
                    "scraped_at": utcnow(),
                    "updated_at": utcnow(),
                }
            )
            # Direct UPDATE avoids the upsert's PRIMARY KEY conflict (the
            # inserted row's id matches the existing row's id).
            from docscraper.store.row_mapping import dumps_json

            store.conn.execute(
                "UPDATE pages SET final_url=?, status=?, etag=?, last_modified=?, "
                "content_hash=?, scraped_at=?, updated_at=?, breadcrumbs=?, "
                "http_status=?, error=? WHERE id=?",
                (
                    existing.final_url,
                    existing.status.value,
                    existing.etag,
                    existing.last_modified.isoformat() if existing.last_modified else None,
                    existing.content_hash,
                    existing.scraped_at.isoformat() if existing.scraped_at else None,
                    existing.updated_at.isoformat(),
                    dumps_json(existing.breadcrumbs),
                    getattr(existing, "http_status", None),
                    existing.error,
                    existing.id,
                ),
            )
            page = existing
        else:
            page = Page(
                id=new_id(),
                tech=tech,
                version=version,
                source_url=url,  # type: ignore[arg-type]
                final_url=result.final_url,  # type: ignore[arg-type]
                status=(PageStatus.SCRAPED if result.status == 200 else PageStatus.FAILED),
                etag=result.etag,
                last_modified=last_modified_dt,
                content_hash=content_hash(body) or None,
                scraped_at=utcnow(),
                run_id=None,
                created_at=utcnow(),
                updated_at=utcnow(),
            )
            store.pages.upsert(page)
        store.append_event(
            run_id=page.run_id,
            type="page_scraped" if result.ok else "page_failed",
            message=(f"fetched {url} status={result.status} attempts={result.attempts}"),
            url=url,
            status=result.status,
            content_encoding=result.content_encoding or "identity",
            from_cache=result.from_cache,
        )
        payload.update(
            {
                "ok": result.ok,
                "status": result.status,
                "from_cache": result.from_cache,
                "attempts": result.attempts,
                "content_hash": page.content_hash,
                "etag": result.etag,
                "content_encoding": result.content_encoding or "identity",
                "bytes": len(body),
                "duration_ms": round(result.duration_ms, 2),
                "page_id": page.id,
            }
        )
    finally:
        store.close()
    typer.echo(_json.dumps(payload))


@app.command(rich_help_panel="⚙️ Pipeline & Conversión")
def convert(
    tech: Annotated[str, typer.Argument(help="Tech key, e.g. ``react`` or ``actix``.")],
    version: Annotated[
        str | None,
        typer.Option("--version", "-V", help="Concrete version to convert."),
    ] = None,
    limit: Annotated[
        int | None,
        typer.Option("--limit", "-n", min=1, help="Maximum number of pages to convert."),
    ] = None,
    source: Annotated[
        Path | None,
        typer.Option(
            "--source",
            "-s",
            help=(
                "Override the HTML source root. Defaults to the on-disk "
                "``out/<tech>/<version>/`` tree (one .html per page). "
                "Used as a fallback when there is no row in the ``pages`` "
                "table for the page (ad-hoc convert runs)."
            ),
        ),
    ] = None,
    out: Annotated[
        Path | None,
        typer.Option(
            "--out",
            "-o",
            help="Override the Markdown output root. Defaults to ``out/<tech>/<version>/``.",
        ),
    ] = None,
    config_path: Annotated[
        Path | None,
        typer.Option(
            "--config",
            "-c",
            help=(
                "Path to the SiteConfig YAML. Defaults to "
                "``configs/sites/<tech>.yaml``. Used to populate the "
                "``license`` field of the frontmatter."
            ),
        ),
    ] = None,
    no_frontmatter: Annotated[
        bool,
        typer.Option(
            "--no-frontmatter",
            help="Skip the YAML frontmatter (Markdown body only).",
        ),
    ] = False,
) -> None:
    """Convert fetched HTML pages to Markdown (Phase 10/11)."""
    from docscraper.convert import ConvertContext
    from docscraper.convert import convert as md_convert
    from docscraper.core.models import SiteConfig
    from docscraper.frontmatter import build_frontmatter, prepend
    from docscraper.layout import page_outpath
    from docscraper.store import Store

    load_settings()
    if version is None:
        typer.echo(_json.dumps({"ok": False, "error": "--version is required"}))
        raise typer.Exit(code=1)
    base_out = Path(out) if out is not None else Path("./out")
    src_root = Path(source) if source is not None else base_out
    if not src_root.exists():
        typer.echo(_json.dumps({"ok": False, "error": f"source directory not found: {src_root}"}))
        raise typer.Exit(code=1)

    # Resolve the SiteConfig for the tech (optional — only needed for
    # the ``license`` field in the frontmatter).
    site: SiteConfig | None = None
    config_file = Path(config_path) if config_path is not None else site_config_path(tech)
    if config_file.exists():
        try:
            raw = yaml.safe_load(config_file.read_text(encoding="utf-8")) or {}
            site = SiteConfig(**raw)
            site.tech = tech
        except Exception as exc:
            typer.echo(
                f"convert: failed to load site config {config_file}: {exc}",
                err=True,
            )
            site = None

    ctx = ConvertContext(source_url=None)
    converted = 0
    skipped = 0
    failed = 0
    collisions = 0

    # Preferred path: read the pages table to get source_url and frontmatter.
    db_path = Path("./.data/docscraper.sqlite")
    store: Store | None = None
    queued_pages: list[tuple[Path, str]] = []  # (file_path, source_url)
    if db_path.exists():
        try:
            store = Store.open(db_path)
        except Exception as exc:
            typer.echo(
                f"convert: cannot open store at {db_path}: {exc}; falling back to disk walk",
                err=True,
            )
            store = None
    if store is not None:
        for page in store.pages.list_for_convert(tech, version, limit=limit):
            if not page.file_path:
                continue
            queued_pages.append((Path(page.file_path), str(page.source_url)))
    if not queued_pages:
        # Fallback: walk the on-disk HTML tree. We use the relative path
        # under src_root as a synthetic source_url so the layout still
        # produces a deterministic output.
        if version and version not in src_root.parts and src_root.name != version:
            # If the version segment isn't already in the path, we
            # can't recover the source_url from the layout alone. Warn
            # and skip.
            typer.echo(
                "convert: --version not in source path and no DB rows; "
                "use the full out/<tech>/<version>/ tree or run fetch first",
                err=True,
            )
        for html_path in sorted(src_root.rglob("*.html")):
            if version and version not in html_path.parts:
                continue
            if tech and tech not in html_path.parts:
                continue
            rel = html_path.relative_to(src_root)
            synthetic = f"https://{tech}.local/{rel.as_posix()}"
            queued_pages.append((html_path, synthetic))

    if limit is not None:
        queued_pages = queued_pages[:limit]

    seen_paths: set[Path] = set()
    for html_path, source_url in queued_pages:
        if not html_path.exists():
            failed += 1
            typer.echo(f"convert: HTML missing on disk: {html_path}", err=True)
            continue
        md_path = page_outpath(
            source_url,
            tech=tech,
            version=version,
            out_root=base_out,
            base_url=str(site.base_url) if site is not None else None,
        )
        # In disk-walk fallback mode, the URL→path mapping is
        # deterministic per HTML file, so any existing ``md_path`` was
        # written by a previous convert run. We only treat it as a
        # collision when the same target path was claimed by a
        # different source URL in this run (``md_path in seen_paths``)
        # OR when the page row in the store proves the existing file
        # belongs to a different URL.
        is_collision = md_path in seen_paths
        if not is_collision and md_path.exists() and store is not None:
            try:
                existing_page = store.pages.find_by_natural_key(tech, version, source_url)
            except Exception:
                existing_page = None
            if existing_page is None or (
                existing_page.markdown_path and Path(existing_page.markdown_path) != md_path
            ):
                is_collision = True
        if is_collision:
            collisions += 1
            md_path = _disambiguate(md_path)
            typer.echo(
                f"convert: path collision, using {md_path} for {source_url}",
                err=True,
            )
        seen_paths.add(md_path)
        md_path.parent.mkdir(parents=True, exist_ok=True)
        if md_path.exists() and md_path.stat().st_mtime >= html_path.stat().st_mtime:
            skipped += 1
            continue
        try:
            result = md_convert(html_path.read_text(encoding="utf-8"), ctx=ctx)
        except Exception as exc:
            failed += 1
            typer.echo(f"convert: failed on {html_path}: {exc}", err=True)
            continue
        body = result.markdown
        if not no_frontmatter and store is not None:
            try:
                page_row = store.pages.find_by_natural_key(tech, version, source_url)
                if page_row is not None:
                    fm = build_frontmatter(page_row, site=site)
                    body = prepend(body, fm)
            except Exception as exc:
                typer.echo(
                    f"convert: frontmatter skipped for {source_url}: {exc}",
                    err=True,
                )
        md_path.write_text(body, encoding="utf-8")
        if store is not None:
            with contextlib.suppress(Exception):
                store.conn.execute(
                    "UPDATE pages SET markdown_path = ? WHERE file_path = ?",
                    (str(md_path), str(html_path)),
                )
        converted += 1

    if store is not None:
        store.close()
    payload: dict[str, object] = {
        "ok": True,
        "tech": tech,
        "version": version,
        "out_root": str(base_out),
        "converted": converted,
        "skipped": skipped,
        "failed": failed,
        "collisions": collisions,
        "frontmatter": not no_frontmatter,
    }
    typer.echo(_json.dumps(payload))


def _disambiguate(md_path: Path) -> Path:  # pragma: no cover
    """Return a new path with a numeric suffix on the leaf directory."""
    parent = md_path.parent
    suffix = 2
    while True:
        candidate = parent.parent / f"{parent.name}-{suffix}" / md_path.name
        if not candidate.exists():
            return candidate
        suffix += 1


@app.command("rewrite-links", rich_help_panel="⚙️ Pipeline & Conversión")
def rewrite_links(
    tech: Annotated[str, typer.Argument(help="Tech key, e.g. ``react`` or ``actix``.")],
    version: Annotated[
        str | None,
        typer.Option("--version", "-V", help="Concrete version to convert."),
    ] = None,
    limit: Annotated[
        int | None,
        typer.Option("--limit", "-n", min=1, help="Maximum number of pages to rewrite."),
    ] = None,
    config_path: Annotated[
        Path | None,
        typer.Option(
            "--config",
            "-c",
            help="Path to the SiteConfig YAML. Defaults to ``configs/sites/<tech>.yaml``.",
        ),
    ] = None,
    download_images: Annotated[
        bool,
        typer.Option(
            "--download-images",
            help="Download remote images into ``_assets/`` (default: leave URLs absolute).",
        ),
    ] = False,
    dry_run: Annotated[
        bool,
        typer.Option(
            "--dry-run",
            help="Report what would change without writing to disk.",
        ),
    ] = False,
) -> None:
    """Rewrite internal links (and optionally download images) in place (Phase 12)."""
    from docscraper.core.models import SiteConfig
    from docscraper.http import HttpClient
    from docscraper.links import build_link_map, rewrite_markdown
    from docscraper.store import Store

    settings = load_settings()
    base_out = Path(settings.output_dir)
    db_path = Path(settings.db_path)
    if not db_path.exists():
        typer.echo(_json.dumps({"ok": False, "error": f"store not found: {db_path}"}))
        raise typer.Exit(code=1)
    if version is None:
        typer.echo(_json.dumps({"ok": False, "error": "--version is required"}))
        raise typer.Exit(code=1)

    site: SiteConfig | None = None
    config_file = Path(config_path) if config_path is not None else site_config_path(tech)
    base_url: str | None = None
    if config_file.exists():
        try:
            raw = yaml.safe_load(config_file.read_text(encoding="utf-8")) or {}
            site = SiteConfig(**raw)
            site.tech = tech
            base_url = str(site.base_url)
        except Exception as exc:
            typer.echo(
                f"rewrite-links: failed to load site config {config_file}: {exc}",
                err=True,
            )

    store = Store.open(db_path)
    try:
        pages = store.pages.list_for_tech_version(tech, version)
        if limit is not None:
            pages = pages[:limit]
        # Build the link map from the persisted markdown_path.
        link_map = build_link_map(pages, base_url=base_url)
        if not link_map.pages:
            typer.echo(
                _json.dumps(
                    {
                        "ok": True,
                        "rewritten": 0,
                        "skipped": 0,
                        "broken": 0,
                        "downloaded": 0,
                        "message": "no pages to rewrite",
                    }
                )
            )
            return
        http: HttpClient | None = None
        if download_images:
            http = HttpClient.from_settings(settings)
        asset_dir = base_out / tech / version / "_assets"
        rewritten = 0
        skipped = 0
        broken = 0
        downloaded_count = 0
        for page in pages:
            if not page.markdown_path:
                skipped += 1
                continue
            md_path = Path(page.markdown_path)
            if not md_path.exists():
                skipped += 1
                continue
            text = md_path.read_text(encoding="utf-8")
            image_mode: Literal["absolute", "download"] = (
                "download" if download_images else "absolute"
            )
            result = rewrite_markdown(
                text,
                source_url=str(page.source_url),
                base_url=base_url,
                link_map=link_map,
                image_mode=image_mode,
                asset_dir=asset_dir,
                http=http,
                assets=store.assets,
                tech=tech,
                version=version,
                from_md=md_path,
            )
            rewritten += result.internal_rewritten
            broken += len(result.broken_internal)
            downloaded_count += len(result.downloaded_images)
            if dry_run:
                continue
            if result.markdown != text:
                md_path.write_text(result.markdown, encoding="utf-8")
            for br in result.broken_internal:
                store.append_event(
                    run_id=page.run_id,
                    type="link_broken",
                    message=f"broken link: {br.raw_url} on {md_path}",
                    url=br.raw_url,
                )
        typer.echo(
            _json.dumps(
                {
                    "ok": True,
                    "tech": tech,
                    "version": version,
                    "rewritten": rewritten,
                    "skipped": skipped,
                    "broken": broken,
                    "downloaded": downloaded_count,
                    "dry_run": dry_run,
                }
            )
        )
    finally:
        store.close()


@app.command("check-links", rich_help_panel="⚙️ Pipeline & Conversión")
def check_links(
    tech: Annotated[str, typer.Argument(help="Tech key, e.g. ``react`` or ``actix``.")],
    version: Annotated[
        str | None,
        typer.Option("--version", "-V", help="Concrete version to check."),
    ] = None,
    config_path: Annotated[
        Path | None,
        typer.Option(
            "--config",
            "-c",
            help="Path to the SiteConfig YAML. Defaults to ``configs/sites/<tech>.yaml``.",
        ),
    ] = None,
    json_output: Annotated[
        bool,
        typer.Option(
            "--json/--no-json",
            help="Emit JSON (default) or a human-readable table.",
        ),
    ] = True,
) -> None:
    """Report broken internal links and missing anchors (Phase 12)."""
    from docscraper.core.models import SiteConfig
    from docscraper.links import check_links as _check_links

    settings = load_settings()
    base_out = Path(settings.output_dir)
    if version is None:
        typer.echo(_json.dumps({"ok": False, "error": "--version is required"}))
        raise typer.Exit(code=1)
    base_url: str | None = None
    config_file = Path(config_path) if config_path is not None else site_config_path(tech)
    if config_file.exists():
        try:
            raw = yaml.safe_load(config_file.read_text(encoding="utf-8")) or {}
            site = SiteConfig(**raw)
            site.tech = tech
            base_url = str(site.base_url)
        except Exception as exc:
            typer.echo(
                f"check-links: failed to load site config {config_file}: {exc}",
                err=True,
            )
    report = _check_links(base_out, tech=tech, version=version, base_url=base_url)
    if json_output:
        typer.echo(_json.dumps(report.to_dict()))
    else:
        typer.echo(
            f"files_scanned={report.files_scanned} "
            f"pages_indexed={report.pages_indexed} "
            f"internal={report.internal_total} "
            f"external={report.external_total} "
            f"broken={len(report.internal_broken)} "
            f"anchors={len(report.anchor_broken)}"
        )
    if not report.ok:
        raise typer.Exit(code=1)


@app.command("validate", rich_help_panel="⚙️ Pipeline & Conversión")
def validate(
    tech: Annotated[str, typer.Argument(help="Tech key, e.g. ``react`` or ``actix``.")],
    version: Annotated[
        str | None,
        typer.Option("--version", "-V", help="Concrete version to validate."),
    ] = None,
    limit: Annotated[
        int | None,
        typer.Option("--limit", "-n", min=1, help="Maximum number of pages to validate."),
    ] = None,
    db: Annotated[
        Path | None,
        typer.Option(
            "--db",
            "--db-path",
            help="Override the SQLite path (default: ``./.data/docscraper.sqlite``).",
        ),
    ] = None,
    json_output: Annotated[
        bool,
        typer.Option("--json/--no-json", help="Emit JSON (default) or human-readable text."),
    ] = True,
) -> None:
    """Run the quality validators on each MD of the corpus (Phase 19)."""
    from docscraper.core.models import PageStatus
    from docscraper.quality import DEFAULT_VALIDATORS, ValidatorStatus, validate_page
    from docscraper.quality.duplicates import count_duplicates
    from docscraper.store import Store

    settings = load_settings()
    db_path = db or settings.db_path
    store = Store.open(db_path)
    try:
        available_versions = store.pages.list_versions(tech)
        if version is None:
            payload = {
                "ok": False,
                "error": "--version is required",
                "tech": tech,
                "available_versions": available_versions,
            }
            if json_output:
                typer.echo(_json.dumps(payload))
            else:
                typer.echo("--version is required" + _format_versions(available_versions))
            raise typer.Exit(code=1)
        all_pages = store.pages.list_for_tech_version(tech, version)
        if not all_pages:
            payload = {
                "ok": False,
                "error": "no_pages",
                "tech": tech,
                "version": version,
                "available_versions": available_versions,
            }
            if json_output:
                typer.echo(_json.dumps(payload))
            else:
                typer.echo(
                    f"no_pages tech={tech} version={version}" + _format_versions(available_versions)
                )
            raise typer.Exit(code=1)
        duplicates = count_duplicates(all_pages)
        pages = [p for p in all_pages if p.status is not PageStatus.DUPLICATE]
        if limit is not None:
            pages = pages[:limit]
        aggregate: dict[str, int] = {
            ValidatorStatus.OK.value: 0,
            ValidatorStatus.SUSPICIOUS.value: 0,
            ValidatorStatus.FAILED.value: 0,
        }
        skipped_no_markdown = 0
        for page in pages:
            if not page.markdown_path or not Path(page.markdown_path).exists():
                skipped_no_markdown += 1
                continue
            content = Path(page.markdown_path).read_text(encoding="utf-8")
            result = validate_page(page, content, validators=DEFAULT_VALIDATORS)
            aggregate[result.status.value] += 1
        total = sum(aggregate.values())
        if json_output:
            payload = {
                "tech": tech,
                "version": version,
                "total": total,
                "ok": aggregate[ValidatorStatus.OK.value],
                "suspicious": aggregate[ValidatorStatus.SUSPICIOUS.value],
                "failed": aggregate[ValidatorStatus.FAILED.value],
                "duplicates": duplicates,
                "skipped_no_markdown": skipped_no_markdown,
            }
            typer.echo(_json.dumps(payload))
        else:
            typer.echo(
                f"tech={tech} version={version} total={total} "
                f"ok={aggregate[ValidatorStatus.OK.value]} "
                f"suspicious={aggregate[ValidatorStatus.SUSPICIOUS.value]} "
                f"failed={aggregate[ValidatorStatus.FAILED.value]} "
                f"duplicates={duplicates} "
                f"skipped_no_markdown={skipped_no_markdown}"
            )
        if aggregate[ValidatorStatus.FAILED.value] > 0:
            raise typer.Exit(code=1)
    finally:
        store.close()


@app.command("diff", rich_help_panel="📊 Gestión de Corridas")
def diff(
    run_a: Annotated[str, typer.Argument(help="First run id (e.g. ``run-2025-01-01``).")],
    run_b: Annotated[str, typer.Argument(help="Second run id to compare against ``run_a``.")],
    json_output: Annotated[
        bool,
        typer.Option("--json/--no-json", help="Emit JSON (default) or human-readable text."),
    ] = True,
    db: Annotated[
        Path | None,
        typer.Option(
            "--db",
            help="Override the SQLite path (default: ``./.data/docscraper.sqlite``).",
        ),
    ] = None,
) -> None:
    """Compare two runs and report added/removed/changed pages (Phase 18)."""
    from docscraper.store import Store

    settings = load_settings()
    db_path = db or settings.db_path
    store = Store.open(db_path)
    try:
        diff_result = store.diff_runs(run_a, run_b)
        if json_output:
            payload = {
                "run_a": run_a,
                "run_b": run_b,
                "added": [
                    {
                        "page_id": p.id,
                        "source_url": str(p.source_url),
                        "tech": p.tech,
                        "version": p.version,
                    }
                    for p in diff_result.added
                ],
                "removed": [
                    {
                        "page_id": p.id,
                        "source_url": str(p.source_url),
                        "tech": p.tech,
                        "version": p.version,
                    }
                    for p in diff_result.removed
                ],
                "modified": [
                    {
                        "page_id": a.id,
                        "source_url": str(a.source_url),
                        "tech": a.tech,
                        "version": a.version,
                        "before_hash": a.content_hash,
                        "after_hash": b.content_hash,
                    }
                    for a, b in diff_result.modified
                ],
                "unchanged": diff_result.unchanged_count,
            }
            typer.echo(_json.dumps(payload))
        else:
            typer.echo(
                f"run_a={run_a} run_b={run_b} "
                f"added={len(diff_result.added)} "
                f"removed={len(diff_result.removed)} "
                f"modified={len(diff_result.modified)} "
                f"unchanged={diff_result.unchanged_count}"
            )
        if diff_result.changed_count > 0:
            raise typer.Exit(code=1)
    finally:
        store.close()


@app.command("resolve-version", rich_help_panel="🌐 API & Infraestructura")
def resolve_version(
    tech: Annotated[str, typer.Argument(help="Tech key, e.g. ``react`` or ``actix``.")],
    config_path: Annotated[
        Path | None,
        typer.Option(
            "--config",
            "-c",
            help="Path to a SiteConfig YAML. Defaults to ``configs/sites/<tech>.yaml``.",
        ),
    ] = None,
) -> None:
    """Resolve the latest version of a technology (Phase 8: real)."""
    import asyncio

    from docscraper.core.models import SiteConfig
    from docscraper.http import HttpClient
    from docscraper.http.config import HttpConfig
    from docscraper.versions import resolve_version

    config_file = Path(config_path) if config_path is not None else site_config_path(tech)
    if not config_file.exists():
        typer.echo(_json.dumps({"ok": False, "error": f"site config not found: {config_file}"}))
        raise typer.Exit(code=1)
    raw = yaml.safe_load(config_file.read_text(encoding="utf-8")) or {}
    site = SiteConfig(**raw)
    site.tech = tech

    http_config = HttpConfig.from_settings(load_settings())

    async def _run() -> Any:
        async with HttpClient(http_config) as http:
            return await resolve_version(site, http)

    result = asyncio.run(_run())
    payload: dict[str, object] = {
        "ok": result.ok,
        "tech": tech,
        "version": result.version,
        "source": result.source.value,
        "candidates": list(result.candidates),
        "final_url": result.final_url,
        "duration_ms": round(result.duration_ms, 2),
        "error": result.error,
    }
    typer.echo(_json.dumps(payload))
    if not result.ok:
        raise typer.Exit(code=1)


@app.command("extract", rich_help_panel="⚙️ Pipeline & Conversión")
def extract(
    tech: Annotated[str, typer.Argument(help="Tech key, e.g. ``react`` or ``actix``.")],
    url: Annotated[str, typer.Argument(help="URL to extract.")],
    config_path: Annotated[
        Path | None,
        typer.Option(
            "--config",
            "-c",
            help="Path to a SiteConfig YAML. Defaults to ``configs/sites/<tech>.yaml``.",
        ),
    ] = None,
) -> None:
    """Fetch a URL and extract its main content with the site adapter (Phase 9)."""
    import asyncio

    from docscraper.core.models import SiteConfig
    from docscraper.extract import extract_url, get_adapter_for
    from docscraper.http import HttpClient
    from docscraper.http.config import HttpConfig

    config_file = Path(config_path) if config_path is not None else site_config_path(tech)
    if not config_file.exists():
        typer.echo(_json.dumps({"ok": False, "error": f"site config not found: {config_file}"}))
        raise typer.Exit(code=1)
    raw = yaml.safe_load(config_file.read_text(encoding="utf-8")) or {}
    site = SiteConfig(**raw)
    site.tech = tech
    adapter = get_adapter_for(site)
    http_config = HttpConfig.from_settings(load_settings())

    async def _run() -> Any:
        async with HttpClient(http_config) as http:
            return await extract_url(adapter, url, http)

    try:
        page = asyncio.run(_run())
    except Exception as exc:
        typer.echo(_json.dumps({"ok": False, "error": str(exc), "url": url}))
        raise typer.Exit(code=1) from exc
    payload: dict[str, object] = {
        "ok": True,
        "tech": tech,
        "url": url,
        "title": page.title,
        "content_length": page.content_length,
        "breadcrumbs": page.breadcrumbs,
        "adapter": adapter.name,
    }
    typer.echo(_json.dumps(payload))


@app.command("render", rich_help_panel="⚙️ Pipeline & Conversión")
def render(
    url: Annotated[str, typer.Argument(help="URL to render with Playwright.")],
    selector: Annotated[
        str | None,
        typer.Option(
            "--selector",
            "-s",
            help="CSS selector to wait for before capturing the HTML.",
        ),
    ] = None,
    wait_until: Annotated[
        str,
        typer.Option(
            "--wait-until",
            "-w",
            help="Playwright wait_until (load|domcontentloaded|networkidle|commit).",
        ),
    ] = "domcontentloaded",
    timeout: Annotated[
        int,
        typer.Option(
            "--timeout",
            "-t",
            min=1,
            max=120,
            help="Navigation + selector timeout in seconds.",
        ),
    ] = 30,
    headless: Annotated[
        bool,
        typer.Option(
            "--headless/--no-headless",
            help="Run the browser headlessly (default: headless).",
        ),
    ] = True,
) -> None:
    """Render a URL with Playwright and print the resulting HTML metadata."""
    from dataclasses import replace

    from docscraper.core.config import Settings
    from docscraper.render import RenderClient, RenderConfig

    settings = Settings()
    base = RenderConfig.from_settings(settings)
    config = replace(
        base,
        headless=headless,
        timeout_s=float(timeout),
        wait_until=wait_until,
    )
    client = RenderClient(config)
    result = client.render_sync(url, selector=selector, timeout_s=float(timeout))
    payload = {
        "ok": result.ok,
        "url": result.url,
        "final_url": result.final_url,
        "status": result.status,
        "title": result.title,
        "selector_found": result.selector_found,
        "html_length": len(result.html) if result.html is not None else 0,
        "from_browser": result.from_browser,
        "duration_ms": round(result.duration_ms, 2),
    }
    if result.error is not None:
        payload["error"] = result.error
    typer.echo(_json.dumps(payload))
    if not result.ok:
        raise typer.Exit(code=1)


@app.command("export", rich_help_panel="⚙️ Pipeline & Conversión")
def export(
    tech: Annotated[str, typer.Argument(help="Tech key.")],
    version: Annotated[
        str | None,
        typer.Option("--version", "-V", help="Concrete version to export."),
    ] = None,
    target: Annotated[
        str,
        typer.Option(
            "--target",
            "-t",
            help=(
                "Export target. ``notion-zip`` builds a Notion-native "
                "ZIP for offline 'Convert ZIP to pages' imports. "
                "``notion`` enqueues an API export through the persistent "
                "queue (requires a running worker). ``obsidian`` writes "
                "notes into a local vault (``--vault`` or "
                "DOCSCRAPER_OBSIDIAN_VAULT_PATH, or a ZIP with ``--out``). "
                "``appflowy`` builds a Markdown tree for its importer "
                "(ZIP, or a folder with ``--out-dir``)."
            ),
        ),
    ] = "notion-zip",
    out: Annotated[
        Path | None,
        typer.Option(
            "--out",
            "-o",
            help=(
                "Output file for the ZIP target. Defaults to ``./out/{tech}-{version}.notion.zip``."
            ),
        ),
    ] = None,
    vault: Annotated[
        Path | None,
        typer.Option(
            "--vault",
            help="Obsidian vault directory (overrides DOCSCRAPER_OBSIDIAN_VAULT_PATH).",
        ),
    ] = None,
    out_dir: Annotated[
        Path | None,
        typer.Option(
            "--out-dir",
            help="AppFlowy: write the Markdown tree to a directory instead of a ZIP.",
        ),
    ] = None,
    wikilinks: Annotated[
        bool,
        typer.Option(
            "--wikilinks",
            help="Obsidian: convert internal links to [[wikilinks]] instead of relative Markdown.",
        ),
    ] = False,
    download_images: Annotated[
        bool,
        typer.Option(
            "--download-images",
            help="Download images into the export (instead of keeping absolute URLs).",
        ),
    ] = False,
    prune: Annotated[
        bool,
        typer.Option(
            "--prune",
            help="Obsidian: delete notes from the previous export that no longer exist.",
        ),
    ] = False,
) -> None:
    """Export the converted Markdown corpus to a target (Fase 32/33/34)."""
    if target == "notion-zip":
        from docscraper.notion.zip_export import build_notion_zip
        from docscraper.store import Store

        settings = load_settings()
        settings.ensure_paths()
        resolved_version = version or "latest"
        out_path = out or (settings.output_dir / f"{tech}-{resolved_version}.notion.zip")
        store = Store.open(settings.db_path)
        try:
            pages = store.pages.list_for_tech_version(tech, resolved_version)
            assets = store.assets.list_for_tech_version(tech, resolved_version)
        finally:
            store.close()
        if not pages:
            typer.echo(
                _json.dumps(
                    {
                        "ok": False,
                        "error": f"no pages for tech={tech!r} version={version!r}",
                    }
                )
            )
            raise typer.Exit(code=1)
        import asyncio

        from docscraper.notion.zip_export import _drain_async

        async def _collect() -> bytes:
            buf = bytearray()
            async for chunk in _drain_async(
                build_notion_zip(settings, tech, resolved_version, pages, assets)
            ):
                buf.extend(chunk)
            return bytes(buf)

        body = asyncio.run(_collect())
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(body)
        typer.echo(
            _json.dumps(
                {
                    "ok": True,
                    "target": "notion-zip",
                    "tech": tech,
                    "version": resolved_version,
                    "out": str(out_path),
                    "bytes": len(body),
                    "pages": len(pages),
                    "assets": len(assets),
                }
            )
        )
        return
    if target == "notion":
        # Defer to the persistent queue + worker (Fase 33/34).
        from docscraper.notion.client import NotionClientWrapper
        from docscraper.store import Store

        settings = load_settings()
        settings.ensure_paths()
        if not settings.notion_token:
            typer.echo(
                _json.dumps(
                    {
                        "ok": False,
                        "error": "DOCSCRAPER_NOTION_TOKEN is not set",
                    }
                )
            )
            raise typer.Exit(code=1)
        version = version or "latest"
        store = Store.open(settings.db_path)
        try:
            pages = [p for p in store.pages.list_for_tech_version(tech, version) if p.markdown_path]
            if not pages:
                typer.echo(
                    _json.dumps(
                        {
                            "ok": False,
                            "error": (f"no converted pages for tech={tech!r} version={version!r}"),
                        }
                    )
                )
                raise typer.Exit(code=1)
            from docscraper.notion.exporter import PageExporter

            client = NotionClientWrapper(settings)
            try:
                exporter = PageExporter(store, client, settings=settings)
                succeeded = 0
                skipped = 0
                failed = 0
                for page in pages:
                    try:
                        outcome = exporter.export(page)
                    except Exception as exc:
                        failed += 1
                        typer.echo(
                            f"export: {page.source_url}: {exc}",
                            err=True,
                        )
                        continue
                    if outcome.status.value == "succeeded":
                        succeeded += 1
                    elif outcome.status.value == "skipped":
                        skipped += 1
                    else:
                        failed += 1
            finally:
                client.close()
        finally:
            store.close()
        typer.echo(
            _json.dumps(
                {
                    "ok": failed == 0,
                    "target": "notion",
                    "tech": tech,
                    "version": version,
                    "succeeded": succeeded,
                    "skipped": skipped,
                    "failed": failed,
                }
            )
        )
        return
    if target in {"obsidian", "appflowy"}:
        from docscraper.export.appflowy import export_appflowy
        from docscraper.export.obsidian import export_obsidian_zip, export_to_vault
        from docscraper.export.options import ExportOptions
        from docscraper.http.client import HttpClient
        from docscraper.store import Store

        settings = load_settings()
        settings.ensure_paths()
        resolved_version = version or "latest"
        store = Store.open(settings.db_path)
        try:
            pages = [
                p
                for p in store.pages.list_for_tech_version(tech, resolved_version)
                if p.markdown_path
            ]
            if not pages:
                typer.echo(
                    _json.dumps(
                        {
                            "ok": False,
                            "error": (
                                f"no converted pages for tech={tech!r} version={resolved_version!r}"
                            ),
                        }
                    )
                )
                raise typer.Exit(code=1)
            http = HttpClient.from_settings(settings) if download_images else None
            payload: dict[str, object] = {
                "ok": True,
                "target": target,
                "tech": tech,
                "version": resolved_version,
            }
            if target == "obsidian":
                options = ExportOptions(
                    target="obsidian",
                    tech=tech,
                    version=resolved_version,
                    keep_frontmatter=True,
                    attachment_dir="_attachments",
                    wikilinks=wikilinks,
                    download_images=download_images,
                    include_moc=True,
                    prune=prune,
                )
                if out is not None:
                    out_path = Path(out).expanduser().resolve()
                    report, size = export_obsidian_zip(
                        settings,
                        tech,
                        resolved_version,
                        pages,
                        options=options,
                        out_path=out_path,
                        http=http,
                        assets=store.assets,
                    )
                    payload["out"] = str(out_path)
                    payload["bytes"] = size
                else:
                    report = export_to_vault(
                        settings,
                        tech,
                        resolved_version,
                        pages,
                        options=options,
                        vault=vault,
                        subdir=settings.obsidian_subdir,
                        http=http,
                        assets=store.assets,
                    )
                    payload["root"] = str(report.root)
            else:
                report, zip_path, size = export_appflowy(
                    settings,
                    tech,
                    resolved_version,
                    pages,
                    out_dir=Path(out_dir).expanduser().resolve() if out_dir is not None else None,
                    out_path=Path(out).expanduser().resolve() if out is not None else None,
                    download_images=download_images,
                    prune=prune,
                    http=http,
                    assets=store.assets,
                )
                if zip_path is not None:
                    payload["out"] = str(zip_path)
                    payload["bytes"] = size
                else:
                    payload["root"] = str(report.root)
            payload.update(
                {
                    "pages": report.notes,
                    "written": report.written,
                    "skipped": report.skipped,
                    "pruned": report.pruned,
                }
            )
        finally:
            store.close()
        typer.echo(_json.dumps(payload))
        return
    typer.echo(
        _json.dumps(
            {
                "ok": False,
                "error": (
                    f"unknown target {target!r}; valid: notion-zip, notion, obsidian, appflowy"
                ),
            }
        )
    )
    raise typer.Exit(code=1)


def _parse_stages(raw: list[str] | None) -> list[RunStage]:
    if not raw:
        return list(RunStage)
    result: list[RunStage] = []
    for item in raw:
        for piece in item.split(","):
            piece = piece.strip()
            if not piece:
                continue
            try:
                result.append(RunStage(piece))
            except ValueError as exc:
                raise typer.BadParameter(
                    f"unknown stage {piece!r}; valid: {[s.value for s in RunStage]}"
                ) from exc
    return result or list(RunStage)


@app.command("run", rich_help_panel="📊 Gestión de Corridas")
def run(
    tech: Annotated[str, typer.Argument(help="Tech key.")],
    version: Annotated[
        str | None,
        typer.Option("--version", "-V", help="Concrete version to run."),
    ] = None,
    stages: Annotated[
        list[str] | None,
        typer.Option(
            "--stages",
            "-s",
            help="Pipeline stages to execute (comma-separated, e.g. ``discover,fetch``).",
        ),
    ] = None,
    force: Annotated[
        bool,
        typer.Option("--force", "-f", help="Re-process pages even if their content_hash matches."),
    ] = False,
    limit: Annotated[
        int | None,
        typer.Option("--limit", "-n", min=1, help="Maximum number of pages to process."),
    ] = None,
    idempotency_key: Annotated[
        str | None,
        typer.Option(
            "--idempotency-key",
            "-k",
            help="Idempotency key to deduplicate runs.",
        ),
    ] = None,
    recover: Annotated[
        bool,
        typer.Option(
            "--recover",
            help=(
                "If a run with the same idempotency_key already exists, "
                "re-enqueue its unfinished stages instead of returning the "
                "cached result (Fase 35)."
            ),
        ),
    ] = False,
) -> None:
    """Enqueue an end-to-end pipeline run for a technology.

    The pipeline runs ``discover → fetch → convert → validate → link_check → export``,
    with each stage enqueued by the previous one. Both this CLI and
    ``POST /v1/runs`` call into :mod:`docscraper.pipeline` so the two
    surfaces are always in sync.
    """
    from docscraper.pipeline import enqueue_run, recover_run

    settings = load_settings()
    settings.ensure_paths()
    if version is None:
        typer.echo(_json.dumps({"ok": False, "error": "--version is required"}))
        raise typer.Exit(code=1)
    parsed_stages = _parse_stages(stages)
    store = Store.open(settings.db_path)
    try:
        if idempotency_key is not None:
            existing = store.runs.find_by_idempotency_key(idempotency_key)
            if existing is not None:
                if recover:
                    summary = recover_run(store, existing.id)
                    typer.echo(
                        _json.dumps(
                            {
                                "run_id": existing.id,
                                "status": existing.status.value,
                                "recovered": True,
                                "enqueued_jobs": summary.enqueued_jobs,
                            }
                        )
                    )
                    return
                typer.echo(
                    _json.dumps(
                        {
                            "run_id": existing.id,
                            "status": existing.status.value,
                            "idempotent_replay": True,
                        }
                    )
                )
                return
        now = utcnow()
        run_obj = Run(
            id=new_id(),
            tech=tech,
            version=version,
            stages=parsed_stages,
            force=force,
            limit=limit,
            status=RunStatus.QUEUED,
            counters={},
            idempotency_key=idempotency_key,
            created_at=now,
            updated_at=now,
        )
        with store.transaction():
            try:
                store.runs.create(run_obj)
            except ConflictError as exc:
                typer.echo(f"error: {exc.message}", err=True)
                raise typer.Exit(code=exc.status) from exc
            job = enqueue_run(store, run_obj)
        announce_run(run_obj.id)
        typer.echo(
            _json.dumps(
                {
                    "run_id": run_obj.id,
                    "job_id": job.id,
                    "status": run_obj.status.value,
                }
            )
        )
    finally:
        store.close()


@app.command(name="list", rich_help_panel="📊 Gestión de Corridas")
def list_runs(
    tech: Annotated[
        str | None,
        typer.Option("--tech", help="Filter by tech key (e.g. ``react``)."),
    ] = None,
    status: Annotated[
        str | None,
        typer.Option(
            "--status",
            help=("Filter by run status (queued, running, succeeded, failed, cancelled)."),
        ),
    ] = None,
    limit: Annotated[
        int,
        typer.Option("--limit", "-n", min=1, help="Maximum number of runs to return."),
    ] = 20,
    db: Annotated[
        Path | None,
        typer.Option("--db", help="Override the SQLite path."),
    ] = None,
    json_output: Annotated[
        bool,
        typer.Option("--json/--no-json", help="Emit JSON (default) or a human table."),
    ] = True,
) -> None:
    """List recent runs (Fase 35)."""
    from docscraper.core.models import RunStatus

    settings = load_settings()
    db_path = db or settings.db_path
    status_enum: RunStatus | None = None
    if status is not None:
        try:
            status_enum = RunStatus(status)
        except ValueError:
            typer.echo(
                _json.dumps(
                    {
                        "ok": False,
                        "error": f"invalid status {status!r}",
                        "valid": [s.value for s in RunStatus],
                    }
                )
            )
            raise typer.Exit(code=2) from None
    store = Store.open(db_path)
    try:
        runs = store.runs.list(tech=tech, status=status_enum, limit=limit)
    finally:
        store.close()
    if json_output:
        typer.echo(
            _json.dumps(
                {
                    "items": [
                        {
                            "id": r.id,
                            "tech": r.tech,
                            "version": r.version,
                            "status": r.status.value,
                            "stages": [s.value for s in r.stages],
                            "created_at": r.created_at.isoformat(),
                            "finished_at": r.finished_at.isoformat() if r.finished_at else None,
                            "counters": r.counters,
                        }
                        for r in runs
                    ],
                    "count": len(runs),
                }
            )
        )
    else:
        if not runs:
            typer.echo("no runs match the filter")
            return
        header = f"{'id':<24} {'tech':<14} {'version':<10} {'status':<10} created_at"
        typer.echo(header)
        typer.echo("-" * len(header))
        for r in runs:
            typer.echo(
                f"{r.id:<24} {r.tech:<14} {r.version:<10} {r.status.value:<10} "
                f"{r.created_at.isoformat()}"
            )


@app.command("top", rich_help_panel="📊 Gestión de Corridas")
def top_monitor(
    run_id: Annotated[
        str | None,
        typer.Argument(
            help="Optional Run ID to monitor (defaults to currently running or most recent run).",
        ),
    ] = None,
    db: Annotated[
        Path | None,
        typer.Option("--db", help="Override the SQLite database path."),
    ] = None,
    rate: Annotated[
        float,
        typer.Option("--rate", "-r", help="Refresh rate in seconds.", min=0.2, max=10.0),
    ] = 1.0,
    once: Annotated[
        bool,
        typer.Option("--once", help="Print a single dashboard snapshot and exit."),
    ] = False,
) -> None:
    """Live interactive service load and progress dashboard (circuito de carga en vivo)."""
    from docscraper.monitor.dashboard import run_live_monitor

    run_live_monitor(
        db_path=db,
        run_id=run_id,
        refresh_per_second=1.0 / rate if rate > 0 else 1.0,
        once=once,
    )


@app.command("status", rich_help_panel="📊 Gestión de Corridas")
def status(
    run_id: Annotated[str, typer.Argument(help="Run id (e.g. ``run-...``).")],
    db: Annotated[
        Path | None,
        typer.Option("--db", help="Override the SQLite path."),
    ] = None,
    json_output: Annotated[
        bool,
        typer.Option("--json/--no-json", help="Emit JSON (default) or a human table."),
    ] = True,
) -> None:
    """Show the detailed status of one run (Fase 35)."""
    from docscraper.core.models import PageStatus

    settings = load_settings()
    db_path = db or settings.db_path
    store = Store.open(db_path)
    try:
        run_obj = store.runs.find_by_id(run_id)
        if run_obj is None:
            typer.echo(_json.dumps({"ok": False, "error": f"run {run_id} not found"}))
            raise typer.Exit(code=1)
        events = store.events.list_for_run(run_obj.id, limit=20)
        pages = store.pages.list_for_run(run_obj.id)
        counters = {
            "discovered": len(pages),
            "scraped": sum(1 for p in pages if p.status == PageStatus.SCRAPED),
            "converted": sum(1 for p in pages if p.markdown_path),
            "duplicates": sum(1 for p in pages if p.status == PageStatus.DUPLICATE),
            "failed": sum(1 for p in pages if p.status == PageStatus.FAILED),
        }
    finally:
        store.close()
    payload: dict[str, object] = {
        "id": run_obj.id,
        "tech": run_obj.tech,
        "version": run_obj.version,
        "status": run_obj.status.value,
        "stages": [s.value for s in run_obj.stages],
        "force": run_obj.force,
        "limit": run_obj.limit,
        "created_at": run_obj.created_at.isoformat(),
        "started_at": run_obj.started_at.isoformat() if run_obj.started_at else None,
        "finished_at": run_obj.finished_at.isoformat() if run_obj.finished_at else None,
        "counters": run_obj.counters,
        "pages": counters,
        "last_events": [
            {
                "id": e.id,
                "ts": e.ts.isoformat(),
                "level": e.level.value,
                "type": e.type.value,
                "message": e.message,
            }
            for e in events
        ],
    }
    if json_output:
        typer.echo(_json.dumps(payload))
    else:
        typer.echo(
            f"run={run_obj.id} tech={run_obj.tech} version={run_obj.version} "
            f"status={run_obj.status.value}"
        )
        typer.echo(
            f"  pages: discovered={counters['discovered']} "
            f"scraped={counters['scraped']} converted={counters['converted']} "
            f"duplicates={counters['duplicates']} failed={counters['failed']}"
        )
        typer.echo(f"  last {len(events)} events:")
        for e in events:
            typer.echo(f"    [{e.ts.isoformat()}] {e.level.value} {e.type.value}: {e.message}")
    if run_obj.status in (RunStatus.FAILED, RunStatus.CANCELLED):
        raise typer.Exit(code=1)


@app.command("cancel", rich_help_panel="📊 Gestión de Corridas")
def cancel(
    run_id: Annotated[str, typer.Argument(help="Run id to cancel.")],
    db: Annotated[
        Path | None,
        typer.Option("--db", help="Override the SQLite path."),
    ] = None,
) -> None:
    """Cancel a run (Fase 35)."""

    from docscraper.core.models import RunStatus

    settings = load_settings()
    db_path = db or settings.db_path
    store = Store.open(db_path)
    try:
        run_obj = store.runs.find_by_id(run_id)
        if run_obj is None:
            typer.echo(_json.dumps({"ok": False, "error": f"run {run_id} not found"}))
            raise typer.Exit(code=1)
        if run_obj.status in (
            RunStatus.SUCCEEDED,
            RunStatus.FAILED,
            RunStatus.CANCELLED,
        ):
            typer.echo(
                _json.dumps(
                    {
                        "ok": False,
                        "error": "already_finished",
                        "status": run_obj.status.value,
                    }
                )
            )
            raise typer.Exit(code=1)
        updated = store.runs.cancel(run_id)
    finally:
        store.close()
    typer.echo(
        _json.dumps(
            {
                "ok": True,
                "run_id": updated.id,
                "status": updated.status.value,
            }
        )
    )


# ---------------------------------------------------------------------------
# Canary (Fase 37)
# ---------------------------------------------------------------------------


@app.command("canary", rich_help_panel="📊 Gestión de Corridas")
def canary(
    tech: Annotated[
        list[str] | None,
        typer.Argument(help="Tech key(s) to canary. Use ``--all`` for every config."),
    ] = None,
    all: Annotated[
        bool,
        typer.Option(
            "--all",
            help="Canary every config in ``configs/sites/`` (ignores positional ``tech``).",
        ),
    ] = False,
    limit: Annotated[
        int,
        typer.Option("--limit", "-n", min=1, help="URLs per tech (default 5)."),
    ] = 5,
    out: Annotated[
        Path | None,
        typer.Option(
            "--out",
            help="NDJSON output path. Default: ``out/_canary/<UTC-date>.ndjson``.",
        ),
    ] = None,
    update_baseline: Annotated[
        bool,
        typer.Option(
            "--update-baseline",
            help="Replace the baseline with the just-collected observations.",
        ),
    ] = False,
    offline: Annotated[
        bool,
        typer.Option(
            "--offline/--online",
            help=(
                "Serve pages from the on-disk fixture tree (default: respect "
                "DOCSCRAPER_CANARY_OFFLINE)."
            ),
        ),
    ] = False,
    offline_root: Annotated[
        Path | None,
        typer.Option(
            "--offline-root",
            help="Directory to serve in offline mode. Default: ``bench/fixtures``.",
        ),
    ] = None,
    tolerance: Annotated[
        float,
        typer.Option(
            "--tolerance",
            min=0.0,
            max=1.0,
            help="Allowed regression on the page length (default 0.2 = 20%%).",
        ),
    ] = 0.2,
    fail_fast: Annotated[
        bool,
        typer.Option(
            "--fail-fast",
            help="Exit on the first regression.",
        ),
    ] = False,
    json_output: Annotated[
        bool,
        typer.Option(
            "--json",
            help="Emit a single JSON document instead of NDJSON lines.",
        ),
    ] = False,
) -> None:
    """Run the selector-regression canary (Fase 37)."""
    from docscraper.canary import main as canary_main

    argv: list[str] = list(tech or [])
    if all:
        argv.append("--all")
    argv.extend(["--limit", str(limit)])
    if out is not None:
        argv.extend(["--out", str(out)])
    if offline_root is not None:
        argv.extend(["--offline-root", str(offline_root)])
    argv.extend(["--tolerance", str(tolerance)])
    if update_baseline:
        argv.append("--update-baseline")
    if offline:
        argv.append("--offline")
    if fail_fast:
        argv.append("--fail-fast")
    if json_output:
        argv.append("--json")
    exit_code = canary_main(argv)
    if exit_code:
        raise typer.Exit(code=exit_code)


# ---------------------------------------------------------------------------
# Worker (Fase 3)
# ---------------------------------------------------------------------------


def _execute_one_job(store_path: str, job_id: str, worker_id: str, lease_seconds: int) -> str:
    """Open a fresh store, claim/complete/fail the given job, and return its final status."""
    store = Store.open(Path(store_path))
    try:
        job = store.jobs.get(job_id)
        if job.status == JobStatus.CANCELLED:
            return JobStatus.CANCELLED.value
        if job.run_id:
            run_obj = store.runs.find_by_id(job.run_id)
            if run_obj and run_obj.status == RunStatus.CANCELLED:
                with contextlib.suppress(Exception):
                    store.jobs.mark_status(job.id, JobStatus.CANCELLED)
                return JobStatus.CANCELLED.value
        if job.claimed_by != worker_id or job.status is not JobStatus.RUNNING:
            return str(job.status.value)
        from docscraper.worker.lease import LeaseKeeper

        try:
            with LeaseKeeper(store_path, job.id, worker_id, lease_seconds):
                status = execute_job(store, job)
        except Exception as exc:
            error = f"{type(exc).__name__}: {exc}"
            outcome = record_job_outcome(store, job, "failed", worker_id=worker_id, error=error)
            finalize_run_if_done(store, job.run_id)
            return outcome.value
        if status == "cancelled":
            with contextlib.suppress(Exception):
                store.jobs.mark_status(job.id, JobStatus.CANCELLED)
            return JobStatus.CANCELLED.value
        outcome = record_job_outcome(store, job, status, worker_id=worker_id)
        finalize_run_if_done(store, job.run_id)
        return outcome.value
    finally:
        store.close()


def _worker_loop(
    store_path: str,
    worker_id: str,
    concurrency: int,
    lease_seconds: int,
    max_jobs: int | None,
    exit_on_empty: bool = False,
    should_stop: Callable[[], bool] = lambda: False,
) -> int:
    """Single-worker process: claim jobs, dispatch them, exit when ``max_jobs`` is hit or shutdown is requested."""
    processed = 0
    executor = ThreadPoolExecutor(max_workers=concurrency, thread_name_prefix=worker_id)
    try:
        while not should_stop():
            if max_jobs is not None and processed >= max_jobs:
                break
            store = Store.open(Path(store_path))
            try:
                store.queue.reap_expired()
                job = store.queue.claim_next(worker_id, lease_seconds=lease_seconds)
            finally:
                store.close()
            if job is None:
                if exit_on_empty or (max_jobs is not None and processed >= max_jobs):
                    break
                time.sleep(0.5)
                continue
            fut = executor.submit(_execute_one_job, store_path, job.id, worker_id, lease_seconds)
            fut.result()  # serialize: keep ordering deterministic per worker
            processed += 1
    finally:
        executor.shutdown(wait=True, cancel_futures=False)
    return processed


@app.command("worker", rich_help_panel="🌐 API & Infraestructura")
def worker(
    concurrency: Annotated[
        int | None,
        typer.Option("--concurrency", "-c", min=1, help="Number of concurrent jobs per worker."),
    ] = None,
    max_jobs: Annotated[
        int | None,
        typer.Option("--max-jobs", "-m", min=1, help="Stop after processing this many jobs."),
    ] = None,
    lease_seconds: Annotated[
        int,
        typer.Option(
            "--lease-seconds",
            min=1,
            help="Lease duration in seconds for a claimed job.",
        ),
    ] = 30,
) -> None:
    """Start a queue worker process."""
    settings = load_settings()
    settings.ensure_paths()
    startup_store = Store.open(settings.db_path)
    try:
        reconcile_running_runs(startup_store)
    finally:
        startup_store.close()
    conc = max(1, concurrency or 1)
    worker_id = f"worker-{uuid.uuid4().hex[:8]}"
    stop = {"flag": False}

    def _signal(_signum: int, _frame: object) -> None:
        stop["flag"] = True

    signal.signal(signal.SIGINT, _signal)
    signal.signal(signal.SIGTERM, _signal)
    typer.echo(
        _json.dumps(
            {
                "worker_id": worker_id,
                "db_path": str(settings.db_path),
                "concurrency": conc,
                "lease_seconds": lease_seconds,
                "max_jobs": max_jobs,
            }
        )
    )

    deadline: datetime | None = utcnow() + timedelta(seconds=2) if max_jobs is None else None
    processed_total = 0
    while not stop["flag"]:
        remaining = max_jobs - processed_total if max_jobs is not None else None
        cap = remaining if remaining is not None and remaining > 0 else None
        try:
            processed = _worker_loop(
                store_path=str(settings.db_path),
                worker_id=worker_id,
                concurrency=conc,
                lease_seconds=lease_seconds,
                max_jobs=cap,
                should_stop=lambda: stop["flag"],
            )
        except Exception as exc:
            typer.echo(f"worker error: {exc}", err=True)
            raise typer.Exit(code=1) from exc
        processed_total += processed
        if max_jobs is not None and processed_total >= max_jobs:
            break
        if deadline is not None and datetime.now(UTC) >= deadline:
            break
        time.sleep(0.5)
    typer.echo(_json.dumps({"worker_id": worker_id, "processed": processed_total}))


@app.command("serve", rich_help_panel="🌐 API & Infraestructura")
def serve(
    host: Annotated[
        str | None,
        typer.Option("--host", "-H", help="Interface to bind (default 127.0.0.1)."),
    ] = None,
    port: Annotated[
        int | None,
        typer.Option(
            "--port",
            "-p",
            min=0,
            max=65535,
            help="TCP port (default 8080). 0 = OS-assigned ephemeral port.",
        ),
    ] = None,
    workers: Annotated[
        int | None,
        typer.Option("--workers", "-w", min=1, help="Workers per Robyn process."),
    ] = None,
    processes: Annotated[
        int | None,
        typer.Option("--processes", "-P", min=1, help="Robyn processes (multi-process mode)."),
    ] = None,
    fast: Annotated[
        bool,
        typer.Option(
            "--fast",
            help=(
                "Enable Robyn's optimised handler compilation. "
                "Fase 27 tuning: --fast consistently yields 5-15%% "
                "more throughput on CPU-bound handlers."
            ),
        ),
    ] = False,
    allow_public_bind: Annotated[
        bool,
        typer.Option(
            "--allow-public-bind",
            help=(
                "Allow binding to a non-loopback address (e.g. 0.0.0.0). "
                "Off by default; required for docker compose / reverse-proxy "
                "deployments that intentionally expose the API."
            ),
        ),
    ] = False,
) -> None:
    """Start the Robyn HTTP API (Phase 20-25)."""
    settings = load_settings()
    settings.ensure_paths()
    bind_host = host or settings.api_host
    # Phase 25: refuse to bind to a public interface without the explicit
    # flag. The default ``api_host = "127.0.0.1"`` is a safety net; this
    # command-level check is the user-facing counterpart.
    if bind_host.startswith("0.") and not allow_public_bind:
        typer.echo(
            f"refusing to bind to {bind_host!r} without --allow-public-bind",
            err=True,
        )
        raise typer.Exit(code=1)
    # Fase 48: refuse to start in multi-process mode without a stable
    # stream-token signing key. The per-process random fallback would
    # otherwise produce 401s on reconnections that cross process
    # boundaries.
    bind_processes = processes if processes is not None else settings.api_processes
    settings_for_check = settings.model_copy(update={"api_processes": bind_processes})
    try:
        from docscraper.api.security import require_stream_token_in_multi_process

        require_stream_token_in_multi_process(settings_for_check)
    except Exception as exc:  # StreamSigningKeyError
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=1) from exc
    from docscraper.api import create_app

    bind_port = port if port is not None else settings.api_port
    bind_workers = workers if workers is not None else settings.api_workers
    # Tell ``create_app`` not to register /openapi.json + /docs
    # now — ``app.start()`` does that for the real server. Without
    # this flag both would try to register the same routes and
    # Robyn raises ``ValueError: Route already exists`` (#Fase 43).
    os.environ.setdefault("DOCSCRAPER_OPENAPI_AT_START", "1")
    app_obj = create_app(settings)
    if fast:
        # Robyn reads ``self.config.fast`` at start() time. The cleanest
        # way to flip the flag from the CLI is to update the config in
        # place before start() runs.
        app_obj.config.fast = True
    typer.echo(
        _json.dumps(
            {
                "host": bind_host,
                "port": bind_port,
                "workers": bind_workers,
                "processes": bind_processes,
                "auth_required": bool(settings.api_token),
            }
        )
    )
    # ``Robyn.start`` blocks; we let it run the server until the user
    # Ctrl-C's it.
    app_obj.start(host=bind_host, port=bind_port)


@app.command("prune-errors", rich_help_panel="🩺 Mantenimiento")
def prune_errors(
    days: Annotated[
        int | None,
        typer.Option(
            "--days",
            help="Retention window in days (default: settings.error_sample_retention_days).",
        ),
    ] = None,
    apply: Annotated[
        bool,
        typer.Option("--apply", help="Delete the samples (default: dry-run)."),
    ] = False,
) -> None:
    """Delete stale or orphan error samples under ``error_samples_dir``."""
    from docscraper.core.capture import prune_error_samples

    settings = load_settings()
    settings.ensure_paths()
    report = prune_error_samples(settings, older_than_days=days, dry_run=not apply)
    typer.echo(_json.dumps({"ok": True, "dry_run": not apply, **report}))


def main() -> None:
    """Console-script entry point: ``docscraper``."""
    try:
        app()
    except DocscraperError as exc:
        typer.echo(f"error: {exc.message}", err=True)
        raise typer.Exit(code=exc.status) from exc


def _to_stages(items: Iterable[str]) -> list[RunStage]:
    return [RunStage(s) for s in items]


if __name__ == "__main__":
    main()
