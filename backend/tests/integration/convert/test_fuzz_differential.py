"""Fuzz differential test: Python vs Rust on ``bench/fixtures/**/*.html``.

Runs the full bench fixture corpus through both backends and compares
the normalized Markdown output. Gated on the optional Rust wheel.

Fase 47: uses the same ceiling as the golden differential
(``DOCSCRAPER_DIFFERENTIAL_MAX_DIVERGENT``, default 74) so the suite
stays green while ``docs/rust-parity.md`` is worked down. When the
golden differential reaches 0, this test should also pass at ceiling 0.
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from docscraper.convert import get_backend, reset_backend_cache
from docscraper.convert.convert import convert as python_convert
from tests._helpers.diff_normalize import markdown_normalize


def _both_backends_available() -> bool:
    try:
        import docscraper_html2md  # type: ignore[import-not-found]
    except ImportError:
        return False
    return True


def _collect_fixtures() -> list[Path]:
    repo_root = Path(__file__).resolve().parents[3]
    fixtures = repo_root / "bench" / "fixtures"
    if not fixtures.is_dir():
        return []
    return sorted(fixtures.rglob("*.html"))


DEFAULT_MAX_DIVERGENT = 74  # Tracks the golden differential (Fase 47).


pytestmark = pytest.mark.skipif(
    not _both_backends_available(),
    reason="docscraper_html2md wheel is not installed",
)


@pytest.fixture(autouse=True)
def _reset_backend() -> None:
    reset_backend_cache()
    yield
    reset_backend_cache()


def test_active_backend_is_python_with_fase47_default() -> None:
    """With the Fase 47 default, the active backend is ``python``."""
    assert get_backend() == "python"


def test_fuzz_corpus_not_empty() -> None:
    """Sanity: the corpus has at least one fixture."""
    assert _collect_fixtures(), "bench/fixtures/**/*.html is empty"


def test_fuzz_differential_corpus() -> None:
    """Run the full bench corpus and report the divergent count.

    Fails only when the count exceeds
    ``DOCSCRAPER_DIFFERENTIAL_MAX_DIVERGENT`` (default 74). The goal
    is 0; see ``docs/rust-parity.md`` for the open items.
    """
    divergent: list[tuple[Path, str, str]] = []
    for path in _collect_fixtures():
        html = path.read_text(encoding="utf-8")
        py_md = markdown_normalize(python_convert(html).markdown)
        from docscraper_html2md import convert_md  # type: ignore[import-not-found]

        rust_md, _ = convert_md(html, None)
        rs_md = markdown_normalize(rust_md)
        if py_md != rs_md:
            divergent.append((path, py_md, rs_md))
    ceiling = int(os.environ.get("DOCSCRAPER_DIFFERENTIAL_MAX_DIVERGENT", DEFAULT_MAX_DIVERGENT))
    if len(divergent) > ceiling:
        sample = "\n\n".join(
            f"=== {p.name} ===\n--- python ---\n{py[:200]}\n--- rust ---\n{rs[:200]}"
            for p, py, rs in divergent[:3]
        )
        pytest.fail(
            f"{len(divergent)}/{len(_collect_fixtures())} bench fixtures "
            f"diverge (ceiling={ceiling}). First 3:\n\n{sample}"
        )
    print(
        f"\n[fuzz] {len(divergent)}/{len(_collect_fixtures())} bench fixtures "
        f"diverge (ceiling={ceiling})"
    )
