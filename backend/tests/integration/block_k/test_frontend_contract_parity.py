"""Frontend contract parity check (Fase 46).

Re-runs the contract test suite (Fase 45) to make sure the
generated ``docs/frontend-contract.md`` is still executable against
the current API. A failure here is a **critical** finding because
it means the handoff document is out of date.

Findings
--------
* **critical**: any curl example in the contract doc fails against
  the real server.
"""

from __future__ import annotations

import pytest


@pytest.mark.block_k_critical
def test_frontend_contract_curl_blocks_still_pass(real) -> None:
    """Re-execute the contract doc's curl blocks against the live server.

    We import the same parser the contract suite uses and call the
    block runner directly so we don't depend on the parametrized
    test discovery. Any failure is reported as a critical Bloque K
    finding.
    """
    from pathlib import Path

    from tests.integration.contract._bash_executor import run_curl_block
    from tests.integration.contract._curl_blocks import extract_curl_blocks
    from tests.integration.contract._setup import bootstrap_test_data
    from tests.integration.contract.test_curl_blocks_execute import (
        _assert_expectations,
        _substitute_env,
    )

    repo = Path(__file__).resolve().parent.parent.parent.parent
    contract_path = repo / "docs" / "frontend-contract.md"
    if not contract_path.exists():
        pytest.skip("contract doc not generated; run `just contract`")

    blocks = extract_curl_blocks(contract_path)
    failures: list[tuple[str, str]] = []
    for block in blocks:
        try:
            # Re-seed per block so state-mutating examples (cancel,
            # audit, export) never poison later blocks.
            run_id, page_id, error_id, stream_token, export_token = bootstrap_test_data(real)
            real.bootstrap = {  # type: ignore[attr-defined]
                "run_id": run_id,
                "page_id": page_id,
                "error_id": error_id,
                "stream_token": stream_token,
                "export_token": export_token,
            }
            env = _substitute_env(block, real)
            is_stream = block.is_stream() or any(e.kind == "stream" for e in block.expectations)
            results = run_curl_block(
                block,
                env,
                shells=("bash",),
                stream=is_stream,
                timeout=15.0 if is_stream else 10.0,
            )
            _assert_expectations(block, results)
        except (AssertionError, Exception) as exc:
            failures.append((block.name, str(exc)))

    assert not failures, (
        "frontend contract doc has failing curl blocks (handoff is out of date):\n"
        + "\n".join(f"- {name}: {msg[:200]}" for name, msg in failures)
    )
