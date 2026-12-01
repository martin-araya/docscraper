"""Static lint pass over every ``bash`` block in the contract doc.

This is a **zero-network** test.  It runs in milliseconds and
exists to fail the build before a regression sneaks into the
executable contract (Fase 50 acceptance criteria):

* No block may use ``$(...)`` or ``$VAR`` inside a single-quoted
  body (variables would not expand when the example is pasted
  into a real shell).
* No URL that contains ``?`` (or ``&``) may appear in the block
  without being wrapped in double quotes — zsh treats ``?`` as
  a glob character and would corrupt the URL.
* The regenerated contract must not mention ``Next.js 14`` (Fase
  50 updated the stack to Next.js 16).
"""

from __future__ import annotations

from pathlib import Path

import pytest

from ._curl_blocks import CurlBlock, lint_block

REPO = Path(__file__).resolve().parent.parent.parent.parent
CONTRACT = REPO / "docs" / "frontend-contract.md"


def _id_for_block(block: CurlBlock) -> str:
    import re

    slug = re.sub(r"[^a-z0-9]+", "-", block.name.lower()).strip("-")[:40]
    return f"{block.method}-{slug}"


def pytest_generate_tests(metafunc: pytest.Metafunc) -> None:
    if metafunc.function.__name__ != "test_curl_block_lints":
        return
    if not CONTRACT.exists():
        return
    from ._curl_blocks import extract_curl_blocks

    blocks = extract_curl_blocks(CONTRACT)
    metafunc.parametrize(
        "block_index",
        list(range(len(blocks))),
        ids=[_id_for_block(b) for b in blocks],
    )


def test_curl_block_lints(
    block_index: int,
    curl_blocks: list[CurlBlock],
) -> None:
    """Each block must satisfy the static contract invariants."""
    block = curl_blocks[block_index]
    problems = lint_block(block)
    assert not problems, f"block {block.name!r} has static problems:\n  - " + "\n  - ".join(
        problems
    )


def test_next_js_14_is_gone() -> None:
    """Fase 50 updated the stack from Next.js 14 to Next.js 16.

    The contract is regenerated from the template; if someone
    reverts that change (or hand-edits the doc), this test fails.
    """
    assert CONTRACT.exists(), f"{CONTRACT} missing"
    text = CONTRACT.read_text(encoding="utf-8")
    assert "Next.js 14" not in text, (
        "docs/frontend-contract.md still mentions 'Next.js 14'; "
        "Fase 50 updated the stack to Next.js 16.  Update the "
        "banner in tests/scripts/render_frontend_contract.py and "
        "regenerate with `just contract`."
    )
    assert "Next.js 16" in text, (
        "docs/frontend-contract.md does not mention 'Next.js 16'; "
        "the banner in render_frontend_contract.py must reference "
        "the current target stack."
    )


def test_at_least_one_block() -> None:
    """Smoke: the doc still has the executable appendix."""
    assert CONTRACT.exists(), f"{CONTRACT} missing"
    text = CONTRACT.read_text(encoding="utf-8")
    assert "```bash" in text, "no ```bash``` blocks in docs/frontend-contract.md"
    assert "### Health (público)" in text, (
        "canonical first block 'Health' is missing from the appendix"
    )
