"""Execute every ``bash`` block in ``docs/frontend-contract.md``.

Each block is dispatched against a live :class:`RealServer` using
a **real ``bash`` subprocess** (and ``zsh`` when available).  The
old Fase 45 path used ``httpx`` directly with string
substitutions; Fase 50 replaced that with
:func:`tests.integration.contract._bash_executor.run_curl_block`
because the contract is the source of truth for the frontend
team and the examples must work when copy-pasted into a real
shell.

Inline ``# expect:`` assertions are evaluated against the
captured status, headers and body.  The fixture wires the same
``$API_BASE_URL`` / ``$TOKEN`` / ``$RUN_ID`` / ``$STREAM_TOKEN`` /
``$EXPORT_TOKEN`` / ``$PAGE_ID`` / ``$ERROR_ID`` variables the
harness exports.
"""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

import pytest

from ._bash_executor import BashRunResult, run_curl_block
from ._curl_blocks import CurlBlock, evaluate_expectation, safe_json


def _id_for_block(block: CurlBlock) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", block.name.lower()).strip("-")[:40]
    return f"{block.method}-{slug}"


def _substitute_env(block: CurlBlock, server) -> dict[str, str]:
    boot = getattr(server, "bootstrap", {})
    return {
        "API_BASE_URL": server.base_url,
        "TOKEN": "integration-secret",
        "RUN_ID": boot.get("run_id", "missing-run-id"),
        "STREAM_TOKEN": boot.get("stream_token", "missing-stream-token"),
        "EXPORT_TOKEN": boot.get("export_token", "missing-export-token"),
        "PAGE_ID": boot.get("page_id", "missing-page-id"),
        "ERROR_ID": boot.get("error_id", "missing-error-id"),
    }


def _assert_expectations(block: CurlBlock, results: list[BashRunResult]) -> None:
    """Evaluate ``# expect:`` clauses against the (first) result."""
    if not results:
        pytest.fail(f"block {block.name!r}: no shells produced a result (no bash available?)")
    result = results[0]

    # Build a tiny shim that satisfies ``evaluate_expectation``'s
    # interface without dragging in httpx.
    class _Shim:
        def __init__(self, r: BashRunResult) -> None:
            self.status_code = r.status if r.status is not None else 0
            self.headers = _HeaderDict(r.headers)
            self.text = r.body

    shim = _Shim(result)
    parsed_json = safe_json(result.body)
    for exp in block.expectations:
        try:
            evaluate_expectation(exp, response=shim, text=result.body, parsed_json=parsed_json)
        except AssertionError as e:
            raise AssertionError(
                f"block {block.name!r} ({result.shell}): {e}\n"
                f"  stdout (head): {result.raw_stdout[:400]!r}\n"
                f"  stderr (head): {result.stderr[:400]!r}"
            ) from e


class _HeaderDict:
    """``httpx.Headers``-shaped mapping for the assertion helper."""

    def __init__(self, data: dict[str, str]) -> None:
        # The original ``evaluate_expectation`` calls
        # ``response.headers.get(name)``; we only need that.
        self._data = {k.lower(): v for k, v in data.items()}

    def get(self, name: str, default: str | None = None) -> str | None:
        return self._data.get(name.lower(), default)


def test_curl_blocks_collected(curl_blocks: list[CurlBlock]) -> None:
    """Smoke test: the parser finds at least one block and they look right."""
    assert curl_blocks, "no ```bash``` blocks found in docs/frontend-contract.md"
    for block in curl_blocks:
        assert block.method in {"GET", "POST", "PATCH", "PUT", "DELETE"}, (
            f"block {block.name!r}: bad method {block.method!r}"
        )
        assert block.url, f"block {block.name!r}: no URL parsed"


def test_curl_block_executes(block_index: int, real, curl_blocks: list[CurlBlock]) -> None:
    """Parametrized over every curl block in the contract doc.

    Fase 50: the block is dispatched through a real ``bash``
    subprocess with the harness from
    :mod:`tests.integration.contract._bash_executor`.  Assertions
    are evaluated on the captured status, headers and body.
    """
    block = curl_blocks[block_index]
    env = _substitute_env(block, real)
    is_stream = block.is_stream() or any(e.kind == "stream" for e in block.expectations)
    # SSE blocks need more wall-clock time because the harness
    # waits for the first event delimiter; plain blocks finish
    # in well under a second.
    timeout = 15.0 if is_stream else 10.0
    results = run_curl_block(block, env, shells=("bash",), stream=is_stream, timeout=timeout)
    _assert_expectations(block, results)


def test_curl_block_executes_zsh(block_index: int, real, curl_blocks: list[CurlBlock]) -> None:
    """Same blocks re-run under ``zsh`` when the binary is available.

    zsh in bash-emulation mode (``emulate -L bash`` in the
    harness) accepts the same syntax; this test is the guardrail
    that catches ``?``-as-glob and other zsh-specific surprises
    before the frontend team hits them.

    For state-mutating blocks (``POST /v1/runs/{id}/cancel`` and
    friends) the bash run already consumed the fixture run, so
    we create a fresh run for the zsh path.
    """
    if not shutil.which("zsh"):
        pytest.skip("zsh not available on this host")
    block = curl_blocks[block_index]
    env = dict(_substitute_env(block, real))
    is_stream = block.is_stream() or any(e.kind == "stream" for e in block.expectations)
    if _is_state_mutating(block):
        env = _fresh_env_for_zsh(env)
    timeout = 15.0 if is_stream else 10.0
    results = run_curl_block(block, env, shells=("zsh",), stream=is_stream, timeout=timeout)
    _assert_expectations(block, results)


_STATE_MUTATING_SUBSTRINGS = (
    "/cancel",
    "/promote-fixture",
    "/v1/audit/scan",
    "/v1/export/notion",
)


def _is_state_mutating(block: CurlBlock) -> bool:
    """Return True if running the block twice would change the result.

    The bash suite already runs every block once; for the zsh
    suite we need a fresh run / page / error for the blocks that
    mutate server state.
    """
    return any(s in block.url for s in _STATE_MUTATING_SUBSTRINGS)


def _fresh_env_for_zsh(env: dict[str, str]) -> dict[str, str]:
    """Create a fresh run + tokens so the zsh block sees a valid target.

    Hits the live server with the same public API the bash suite
    uses; the conftest's bootstrap already set up the rest of the
    fixtures (page, error, etc.).
    """
    import uuid

    import httpx

    fresh = dict(env)
    with httpx.Client(
        base_url=env["API_BASE_URL"],
        headers={"Authorization": f"Bearer {env['TOKEN']}"},
        timeout=10.0,
    ) as client:
        r = client.post(
            "/v1/runs",
            json={"tech": "actix", "version": "4.0", "stages": ["fetch"]},
            headers={"Idempotency-Key": str(uuid.uuid4())},
        )
        assert r.status_code in (200, 202), f"fresh run: {r.status_code} {r.text}"
        body = r.json()
        run = body.get("run") or body
        run_id = str(run.get("id") or run.get("run_id") or body.get("run_id"))
        fresh["RUN_ID"] = run_id
        # Mint matching stream + export tokens.
        r = client.post("/v1/auth/stream-token", json={"run_id": run_id})
        assert r.status_code == 200, f"fresh stream token: {r.status_code} {r.text}"
        fresh["STREAM_TOKEN"] = r.json()["token"]
        r = client.post("/v1/auth/stream-token", json={"scope": f"export:{run_id}"})
        assert r.status_code == 200, f"fresh export token: {r.status_code} {r.text}"
        fresh["EXPORT_TOKEN"] = r.json()["token"]
    return fresh


def pytest_generate_tests(metafunc: pytest.Metafunc) -> None:
    if metafunc.function.__name__ not in {
        "test_curl_block_executes",
        "test_curl_block_executes_zsh",
    }:
        return
    contract = metafunc.config.rootpath / "docs" / "frontend-contract.md"
    if not contract.exists():
        return
    from ._curl_blocks import extract_curl_blocks

    blocks = extract_curl_blocks(contract)
    metafunc.parametrize(
        "block_index",
        list(range(len(blocks))),
        ids=[_id_for_block(b) for b in blocks],
    )


def test_openapi_artifact_is_present() -> None:
    """The contract script mirrors the snapshot to ``docs/openapi.json``."""
    repo = Path(__file__).resolve().parent.parent.parent.parent
    target = repo / "docs" / "openapi.json"
    assert target.exists(), (
        f"{target} missing; run `just contract` to regenerate "
        "docs/openapi.json and docs/frontend-contract.md."
    )
    head = target.read_text(encoding="utf-8")[:50]
    assert head.lstrip().startswith("{"), f"docs/openapi.json not JSON: {head!r}"


# ``json`` is imported so the test can be extended to evaluate
# JSON path assertions; silence the linter.
_ = json
