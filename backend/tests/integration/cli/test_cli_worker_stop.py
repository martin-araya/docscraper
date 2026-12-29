"""An idle ``worker`` without ``--max-jobs`` must stop when asked to."""

from __future__ import annotations

import os
import signal
import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.parametrize("sig", [signal.SIGINT, signal.SIGTERM])
def test_worker_stops_on_signal(sig: signal.Signals, tmp_path: Path) -> None:
    env = {
        **os.environ,
        "DOCSCRAPER_DB_PATH": str(tmp_path / "store.sqlite"),
        "DOCSCRAPER_OUTPUT_DIR": str(tmp_path / "out"),
        "DOCSCRAPER_DATA_DIR": str(tmp_path / "data"),
    }
    proc = subprocess.Popen(
        [sys.executable, "-u", "-m", "docscraper", "worker"],
        env=env,
        stdout=subprocess.PIPE,
        text=True,
    )
    try:
        assert proc.stdout is not None
        assert "worker_id" in proc.stdout.readline()
        with pytest.raises(subprocess.TimeoutExpired):
            proc.wait(timeout=1)
        proc.send_signal(sig)
        assert proc.wait(timeout=5) == 0
    finally:
        proc.kill()
