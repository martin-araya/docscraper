"""Command-line entry point for the bench harness.

Usage::

    python -m bench run [--stages fetch,parse,write,e2e] [--reps N] [--warmup N]
    python -m bench baseline
    python -m bench check
    python -m bench fixtures
    python -m bench profile [--stages ...] [--output-dir ...] [--skip-py-spy] [--skip-scalene]
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Annotated

import typer

from bench.fixtures.build import FIXTURES_ROOT, build_all
from bench.harness import BASELINE_JSON, LATEST_JSON, BenchRunner

app = typer.Typer(
    no_args_is_help=True,
    help="docscraper bench harness: run, baseline, check, fixtures.",
    pretty_exceptions_enable=False,
)


def _configure_logging() -> None:
    # Bench emits one JSON-ish line per stage result to stderr; quiet otherwise.
    import logging

    level = os.environ.get("DOCSCRAPER_BENCH_LOG_LEVEL", "WARNING").upper()
    logging.basicConfig(
        level=level,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )


@app.callback()
def _root() -> None:
    """docscraper bench harness."""
    _configure_logging()


@app.command()
def run(
    stages: Annotated[
        str | None,
        typer.Option(
            "--stages",
            "-s",
            help="Comma-separated stages (default: fetch,parse,write,e2e).",
        ),
    ] = None,
    reps: Annotated[
        int,
        typer.Option("--reps", "-n", min=1, help="Number of measured repetitions per stage."),
    ] = 3,
    warmup: Annotated[
        int,
        typer.Option("--warmup", "-w", min=0, help="Number of warmup repetitions."),
    ] = 1,
    fixtures_root: Annotated[
        Path | None,
        typer.Option("--fixtures", help="Override the fixtures root directory."),
    ] = None,
) -> None:
    """Run the bench stages and write ``bench/results/latest.json`` (+ .md)."""
    runner = BenchRunner(fixtures_root=fixtures_root or FIXTURES_ROOT)
    stage_list = [s.strip() for s in stages.split(",")] if stages else None
    report = runner.run(stages=stage_list, reps=reps, warmup=warmup)
    runner.save_latest(report)
    typer.echo(f"wrote {LATEST_JSON}")
    typer.echo(runner.render_markdown(report))


@app.command()
def baseline() -> None:
    """Promote the latest run to the baseline and update thresholds.toml."""
    runner = BenchRunner()
    runner.promote_baseline()
    typer.echo(f"wrote {BASELINE_JSON} and updated bench/thresholds.toml")


@app.command()
def check() -> None:
    """Compare the latest run against the baseline; exit 1 on regression."""
    runner = BenchRunner()
    regressions = runner.check_against_baseline()
    if regressions:
        typer.echo("REGRESSIONS DETECTED:", err=True)
        for msg in regressions:
            typer.echo(f"  - {msg}", err=True)
        raise typer.Exit(code=1)
    typer.echo("no regressions")


@app.command()
def profile(
    stages: Annotated[
        str | None,
        typer.Option(
            "--stages",
            "-s",
            help=(
                "Comma-separated stages to profile (default: parse,write,convert_prop,link). "
                "Stages requiring external services (fetch, e2e, render, api) are out of scope."
            ),
        ),
    ] = None,
    reps: Annotated[
        int,
        typer.Option("--reps", "-n", min=1, help="Number of measured repetitions per stage."),
    ] = 3,
    warmup: Annotated[
        int,
        typer.Option("--warmup", "-w", min=0, help="Number of warmup repetitions."),
    ] = 1,
    output_dir: Annotated[
        Path | None,
        typer.Option(
            "--output-dir",
            help="Override the profile output directory (default: bench/profiles/<ISO>/).",
        ),
    ] = None,
    skip_py_spy: Annotated[
        bool,
        typer.Option("--skip-py-spy", help="Do not run py-spy even if available."),
    ] = False,
    skip_scalene: Annotated[
        bool,
        typer.Option("--skip-scalene", help="Do not run scalene even if available."),
    ] = False,
) -> None:
    """Run py-spy, scalene and tracemalloc on one or more bench stages.

    Writes artefacts under ``<output-dir>/<stage>/``:

    * ``tracemalloc.txt`` (always)
    * ``py-spy.svg`` (when py-spy is on PATH and not skipped)
    * ``scalene.json`` (when scalene is on PATH and not skipped)
    * ``wall_clock.txt`` (always)
    """
    from bench.profiling import default_output_dir, profile_stages

    stage_list = (
        [s.strip() for s in stages.split(",")]
        if stages
        else [
            "parse",
            "write",
            "convert_prop",
            "link",
        ]
    )
    out_dir = output_dir or default_output_dir()
    results = profile_stages(
        stage_list,
        output_dir=out_dir,
        reps=reps,
        warmup=warmup,
        run_py_spy=not skip_py_spy,
        run_scalene=not skip_scalene,
    )
    for r in results:
        flag = "ok" if r.ok else f"FAIL (rc={r.returncode})"
        typer.echo(
            f"{r.stage}: wall_clock={r.wall_clock_s:.2f}s "
            f"py-spy={'yes' if r.py_spy_svg else 'no'} "
            f"scalene={'yes' if r.scalene_json else 'no'} "
            f"[{flag}] -> {r.output_dir}"
        )


@app.command()
def profile_report(
    input_dir: Annotated[
        Path | None,
        typer.Option(
            "--input-dir", help="Profile directory; default: latest under bench/profiles/."
        ),
    ] = None,
    output: Annotated[
        Path | None,
        typer.Option("--output", "-o", help="Write Markdown here (default: stdout)."),
    ] = None,
) -> None:
    """Emit a Markdown summary of the latest profile artefacts."""
    from bench.profiling.summary import main as _summary_main

    argv: list[str] = []
    if input_dir is not None:
        argv.extend(["--input-dir", str(input_dir)])
    if output is not None:
        argv.extend(["--output", str(output)])
    argv.append("--root")
    argv.append(str(Path.cwd()))
    raise typer.Exit(code=_summary_main(argv))


@app.command()
def fixtures(
    out: Annotated[
        Path | None,
        typer.Option("--out", help="Override the fixtures output directory."),
    ] = None,
) -> None:
    """(Re)generate the synthetic HTML fixtures under ``bench/fixtures/``."""
    out_dir = out or FIXTURES_ROOT
    metas = build_all(out_dir)
    for meta in metas:
        typer.echo(
            f"{meta.name}: {meta.pages} page(s), {meta.expected_size_bytes} bytes, "
            f"hash={meta.content_hash[:12]}"
        )


def main() -> None:
    try:
        app()
    except Exception as exc:
        typer.echo(f"bench error: {exc}", err=True)
        raise typer.Exit(code=1) from exc


if __name__ == "__main__":  # pragma: no cover
    main()
