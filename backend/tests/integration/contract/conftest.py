"""Shared fixtures for the contract integration tests (Fase 45)."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

import httpx
import pytest

# Make ``tests.integration.api._server`` importable.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from tests.integration.api._server import RealServer, real_server

from ._curl_blocks import CurlBlock, extract_curl_blocks
from ._setup import bootstrap_test_data

REPO = Path(__file__).resolve().parent.parent.parent.parent
CONTRACT = REPO / "docs" / "frontend-contract.md"

AUTH = {"Authorization": "Bearer integration-secret"}


@pytest.fixture(scope="module")
def contract_path() -> Path:
    assert CONTRACT.exists(), (
        f"docs/frontend-contract.md missing at {CONTRACT}; run `just contract` first."
    )
    return CONTRACT


@pytest.fixture(scope="module")
def curl_blocks(contract_path: Path) -> list[CurlBlock]:
    return extract_curl_blocks(contract_path)


@pytest.fixture(scope="module")
def real(tmp_path_factory):
    """Yield a :class:`RealServer` with a fresh DB seeded for the contract checks.

    The seed includes a finished run + a page + an error so that the
    curl blocks that depend on those resources find valid IDs to
    substitute. Module-scoped to keep the 29-block suite under a
    few seconds (one Robyn start per module).
    """
    tmp_path = tmp_path_factory.mktemp("contract")
    with real_server(tmp_path=tmp_path) as server:
        run_id, page_id, error_id, stream_token, export_token = bootstrap_test_data(server)
        # Attach the bootstrap values to the server for tests to use.
        server.bootstrap = {  # type: ignore[attr-defined]
            "run_id": run_id,
            "page_id": page_id,
            "error_id": error_id,
            "stream_token": stream_token,
            "export_token": export_token,
        }
        yield server


__all__ = ["RealServer", "real", "real_server", "CONTRACT", "AUTH", "extract_curl_blocks"]
