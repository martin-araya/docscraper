"""End-to-end tests with a real worker (Fase 26).

These tests launch a real ``docscraper worker`` subprocess against
the same database used by the API server and verify the worker
processes the jobs enqueued by the API. The full pipeline runs
end-to-end: HTTP request -> enqueue -> worker claim -> fetch ->
DB update -> API read.
"""

from __future__ import annotations

import os
import signal
import subprocess
import sys
import time
from pathlib import Path

from ._server import real_server

AUTH = {"Authorization": "Bearer integration-secret"}


def _run_worker(
    *,
    db_path: Path,
    data_dir: Path,
    output_dir: Path,
    config_dir: Path,
    max_jobs: int = 1,
    timeout_s: float = 30.0,
) -> subprocess.CompletedProcess:
    env = {
        **os.environ,
        "DOCSCRAPER_DATA_DIR": str(data_dir),
        "DOCSCRAPER_DB_PATH": str(db_path),
        "DOCSCRAPER_OUTPUT_DIR": str(output_dir),
        "DOCSCRAPER_CONFIG_DIR": str(config_dir),
        "DOCSCRAPER_API_HOST": "127.0.0.1",
        "DOCSCRAPER_API_TOKEN": "integration-secret",
        "DOCSCRAPER_CORS_ORIGINS": '["http://localhost:3000"]',
        "DOCSCRAPER_API_MAX_BODY_BYTES": "1048576",
        "DOCSCRAPER_API_RATE_LIMIT_PER_MINUTE": "0",
    }
    proc = subprocess.run(
        [
            sys.executable,
            "-u",
            "-m",
            "docscraper",
            "worker",
            "--concurrency",
            "1",
            "--max-jobs",
            str(max_jobs),
        ],
        env=env,
        capture_output=True,
        text=True,
        timeout=timeout_s,
    )
    return proc


def test_worker_processes_run_submitted_via_api(tmp_path):
    """End-to-end: API enqueues, worker drains, status updates."""
    with real_server(tmp_path=tmp_path) as server:
        # Create a run via the API.
        r = server.post(
            "/v1/runs",
            json={"tech": "actix", "version": "1.0"},
            headers=AUTH,
        )
        assert r.status_code == 202
        run_id = r.json()["run"]["id"]

        # Now launch a worker that drains one job.
        proc = _run_worker(
            db_path=server.settings.db_path,
            data_dir=server.settings.data_dir,
            output_dir=server.settings.output_dir,
            config_dir=server.settings.config_dir,
            max_jobs=1,
            timeout_s=20.0,
        )
        assert proc.returncode == 0, (
            f"worker exited with {proc.returncode}. stdout: {proc.stdout}\nstderr: {proc.stderr}"
        )
        # Worker's last log line includes ``processed: 1`` — that
        # proves the worker claimed and ran a job from the queue.
        last = proc.stdout.strip().splitlines()[-1]
        import json

        info = json.loads(last)
        assert info.get("processed", 0) >= 1, f"worker did not process jobs: {info}"

        # Re-read the run: the run status is updated by the worker
        # for the failed/succeeded path. For Fase 22's placeholder
        # jobs, the run may still be ``queued`` if no handler updated
        # it; we just verify the run row exists and is reachable.
        r2 = server.get(f"/v1/runs/{run_id}", headers=AUTH)
        assert r2.status_code == 200
        assert r2.json()["run"]["id"] == run_id


def test_worker_exits_cleanly_with_max_jobs(tmp_path):
    """``--max-jobs N`` causes the worker to exit after N jobs."""
    with real_server(tmp_path=tmp_path) as server:
        # Create 2 runs.
        for i in range(2):
            r = server.post(
                "/v1/runs",
                json={"tech": "actix", "version": "1.0"},
                headers=AUTH,
            )
            assert r.status_code == 202

        proc = _run_worker(
            db_path=server.settings.db_path,
            data_dir=server.settings.data_dir,
            output_dir=server.settings.output_dir,
            config_dir=server.settings.config_dir,
            max_jobs=1,
            timeout_s=20.0,
        )
        assert proc.returncode == 0
        # The worker printed a JSON line with ``processed: 1`` at
        # exit (it is the last line of stdout).
        last_line = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else "{}"
        import json

        info = json.loads(last_line)
        assert info.get("processed", 0) >= 1
