"""Markdown normalisation helpers shared by the differential test.

The Python and Rust converters can produce semantically identical
Markdown that differs in whitespace, attribute order, or fence
alignment. The differential test calls :func:`markdown_normalize`
on both outputs and compares the result.

Normalisations applied:

* Trailing whitespace on each line is stripped.
* Consecutive blank lines collapse to a single blank line.
* Hard tabs are converted to four spaces.

A Rust port of this function lives in
``crates/docscraper-html2md/src/diff.rs``; the two implementations
should stay in sync. This Python copy exists so the test can run
without depending on the Rust wheel.
"""

from __future__ import annotations


def markdown_normalize(input_text: str) -> str:
    """Normalise Markdown for comparison.

    See module docstring for the rules.
    """
    out_lines: list[str] = []
    last_was_blank = False
    for line in input_text.splitlines():
        line = line.rstrip()
        line = line.replace("\t", "    ")
        if line == "":
            if not last_was_blank and out_lines:
                out_lines.append("")
            last_was_blank = True
            continue
        if last_was_blank and out_lines:
            out_lines.append("")
        out_lines.append(line)
        last_was_blank = False
    while out_lines and out_lines[-1] == "":
        out_lines.pop()
    return "\n".join(out_lines) + ("\n" if out_lines else "")


def collect_inputs() -> list[tuple[str, str]]:
    """Return ``[(id, html), ...]`` for the differential test corpus.

    Pulls from:

    * ``tests/golden/convert/*.html`` — 33 inputs from Phase 10
      (the contract).
    * ``bench/fixtures/**/*.html`` — 6 synthetic profiles built
      by ``bench fixtures``.
    * ``tests/fixtures/complex_page.html`` if present — 1
      large fixture for stress testing.

    The ``id`` is the path relative to the repo root so the report
    is easy to map back to a fixture.
    """
    from pathlib import Path

    repo_root = Path(__file__).resolve().parents[2]
    inputs: list[tuple[str, str]] = []

    golden = repo_root / "tests" / "golden" / "convert"
    if golden.is_dir():
        for p in sorted(golden.glob("*.html")):
            inputs.append((str(p.relative_to(repo_root)), p.read_text(encoding="utf-8")))

    bench_fixtures = repo_root / "bench" / "fixtures"
    if bench_fixtures.is_dir():
        for p in sorted(bench_fixtures.rglob("*.html")):
            inputs.append((str(p.relative_to(repo_root)), p.read_text(encoding="utf-8")))

    complex = repo_root / "tests" / "fixtures" / "complex_page.html"
    if complex.is_file():
        inputs.append((str(complex.relative_to(repo_root)), complex.read_text(encoding="utf-8")))

    return inputs


__all__ = ["markdown_normalize", "collect_inputs"]
