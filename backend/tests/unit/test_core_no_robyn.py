"""Acceptance test: ``import docscraper.core`` does not pull in heavy deps.

Fase 2 explicitly requires that the core package is decoupled from Robyn,
httpx, selectolax and playwright. This test is the canonical guard.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]

_FORBIDDEN = ("robyn", "httpx", "selectolax", "playwright")


@pytest.mark.parametrize("module_name", _FORBIDDEN)
def test_importing_core_does_not_pull_module(module_name: str) -> None:
    code = (
        "import sys\n"
        "import docscraper.core\n"
        f"raise SystemExit(0 if {module_name!r} not in sys.modules else 1)\n"
    )
    result = subprocess.run(
        [sys.executable, "-c", code],
        cwd=REPO_ROOT,
        env={"PYTHONPATH": "src", "PATH": __import__("os").environ["PATH"]},
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, (
        f"importing docscraper.core transitively imported {module_name!r}.\n"
        f"stdout={result.stdout!r}\nstderr={result.stderr!r}"
    )
