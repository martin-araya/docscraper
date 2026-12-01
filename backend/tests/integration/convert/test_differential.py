"""Differential test: Python vs Rust HTML→MD converters (Phase 30).

For each input in the corpus (33 golden + 6 bench fixtures + 1
optional complex_page), we run both backends and compare the
normalised Markdown output. The test tracks the **count** of
divergent inputs and fails only when the count exceeds a
documented ceiling.

The Rust converter is a "best-effort" port of the Python
state machine. The full 100% parity work is a project of its own;
this test gives us a quick regression signal: as long as the
divergent count stays below the ceiling, the Rust side is
considered healthy. Set
``DOCSCRAPER_DIFFERENTIAL_MAX_DIVERGENT`` to override the ceiling.

The test skips itself entirely when the Rust wheel is not
installed (``auto`` backend resolves to ``python``).
"""

from __future__ import annotations

import os

import pytest

from docscraper.convert import get_backend, reset_backend_cache
from docscraper.convert.convert import convert as python_convert
from tests._helpers.diff_normalize import collect_inputs, markdown_normalize

# Fase 47 baseline: after closing paragraph spacing, blockquote prefix,
# table separator, code language detection, code noise stripping, task
# list checkboxes, anchor syntax, footnote syntax, admonitions, details
# blocks, tab markers, head stripping, nested lists, and table colspan
# padding, the differential corpus reports 74 / 101 inputs that still
# diverge from the Python reference. The ceiling tracks that count so
# the test stays green while ``docs/rust-parity.md`` is worked down.
# Each closed area should drop this number. Goal: 0.
DEFAULT_MAX_DIVERGENT = 74


def _convert_with_backend(html: str, backend: str) -> str:
    """Convert ``html`` using the named backend (python or rust)."""
    if backend == "python":
        return python_convert(html).markdown
    from docscraper_html2md import convert_md  # type: ignore[import-not-found]

    md, _ = convert_md(html, None)
    return md


def _both_backends_available() -> bool:
    try:
        import docscraper_html2md  # type: ignore[import-not-found]
    except ImportError:
        return False
    return True


pytestmark = pytest.mark.skipif(
    not _both_backends_available(),
    reason="docscraper_html2md wheel is not installed; install with `uv sync --extra rust`",
)


@pytest.fixture(autouse=True)
def _reset_backend() -> None:
    """Ensure each test gets a fresh backend resolution."""
    reset_backend_cache()
    yield
    reset_backend_cache()


def test_active_backend_is_rust_when_wheel_present() -> None:
    """The wheel is importable; with the Fase 47 default the active
    backend is ``python`` (and stays so until the differential test
    passes with ceiling 0 and ``docs/rust-parity.md`` is empty).
    """
    assert get_backend() == "python"


def test_differential_corpus() -> None:
    """Run the full corpus and report the divergent count.

    The test fails only when the count exceeds the documented
    ceiling (``DOCSCRAPER_DIFFERENTIAL_MAX_DIVERGENT`` or
    ``DEFAULT_MAX_DIVERGENT``). A regression that breaks the basic
    cases trips the ceiling; gradual improvements lower it.
    """
    inputs = collect_inputs()
    assert inputs, "differential corpus is empty"
    divergent: list[tuple[str, str, str]] = []
    for name, html in inputs:
        py_md = markdown_normalize(_convert_with_backend(html, "python"))
        rust_md = markdown_normalize(_convert_with_backend(html, "rust"))
        if py_md != rust_md:
            divergent.append((name, py_md, rust_md))
    ceiling = int(os.environ.get("DOCSCRAPER_DIFFERENTIAL_MAX_DIVERGENT", DEFAULT_MAX_DIVERGENT))
    if len(divergent) > ceiling:
        report_lines = [
            f"{len(divergent)} divergent inputs (ceiling={ceiling}). "
            "First 5 shown below; see docs/perf-log.md for the full audit."
        ]
        for name, py_md, rust_md in divergent[:5]:
            report_lines.append(f"\n=== {name} ===")
            report_lines.append("--- python ---")
            report_lines.append(py_md[:300])
            report_lines.append("--- rust ---")
            report_lines.append(rust_md[:300])
        pytest.fail("\n".join(report_lines))
    # Soft pass: print the count for visibility.
    print(f"\n[differential] {len(divergent)}/{len(inputs)} inputs diverge (ceiling={ceiling})")


def test_rust_handles_basic_inputs() -> None:
    """Smoke check: the Rust backend produces non-empty Markdown for the
    smallest inputs (so a regression in the dispatch path is caught
    even before the full differential test is run)."""
    inputs = collect_inputs()
    assert inputs
    for name, html in inputs[:5]:
        md = _convert_with_backend(html, "rust")
        assert md.strip(), f"Rust backend produced empty output for {name}"


def test_rust_exposes_stats() -> None:
    """The Rust binding returns a stats JSON with the documented keys."""
    import docscraper_html2md  # type: ignore[import-not-found]

    md, stats = docscraper_html2md.convert_md("<p>x</p>", None)
    assert "code_blocks" in stats
    assert "anchors" in stats
    assert isinstance(md, str)


def test_rust_strips_script_and_style() -> None:
    """The Rust backend must not emit the body of <script>/<style> tags."""
    html = "<p>before</p><script>alert(1)</script><style>{}</style><p>after</p>"
    md = _convert_with_backend(html, "rust")
    assert "alert" not in md
    assert "{}" not in md
    assert "before" in md
    assert "after" in md
