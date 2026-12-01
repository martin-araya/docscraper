"""Bench stage: API download streaming throughput and peak RSS (Phase 49).

Measures the throughput and peak-RSS-delta of the three Phase 49
streaming endpoints:

* ``GET /v1/corpus/{tech}/{version}.zip``
* ``GET /v1/export/notion-zip/{tech}/{version}``
* ``GET /v1/errors/export.ndjson``

The stage generates a synthetic corpus on disk, seeds the
:mod:`docscraper.store` with a matching set of pages and errors,
launches a real Robyn server via the ``docscraper serve`` CLI,
downloads each endpoint with :mod:`httpx`, and reports the
peak RSS of the server process. The acceptance target from
``docs/perf-budget.md`` is **≤ 32 MiB of peak RSS delta** during
a 500 MB download; we use 256 MB here so the test runs in
under a minute on a developer machine.

This stage is **opt-in** (like ``api``, ``render_long`` and
``convert_rust``); it is NOT part of ``bench-check`` because
spinning up a real server and seeding 256 MB of files takes
several seconds. Run it with::

    just bench-streaming

or::

    uv run python -m bench run --stages streaming --reps 3 --warmup 1
"""

from __future__ import annotations

import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time
from datetime import UTC, datetime
from pathlib import Path

import psutil

from bench.types import StageResult

_STARTING_RE = re.compile(r"Starting server at http://127\.0\.0\.1:(\d+)")


def is_available() -> bool:
    """Always available: the streaming endpoints are part of the API.

    The stage still requires enough free disk for the synthetic
    corpus (256 MB by default). Callers can short-circuit by
    checking :func:`shutil.disk_usage` before invoking :func:`run`.
    """
    return True


def _find_free_port() -> int:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]
    finally:
        s.close()


def _wait_for_starting_line(log_path: Path, *, timeout_s: float) -> int:
    deadline = time.monotonic() + timeout_s
    last_exc: Exception | None = None
    while time.monotonic() < deadline:
        try:
            text = log_path.read_text()
        except (FileNotFoundError, OSError) as exc:
            last_exc = exc
            time.sleep(0.05)
            continue
        m = _STARTING_RE.search(text)
        if m:
            return int(m.group(1))
        time.sleep(0.05)
    snippet = log_path.read_text()[-2000:] if log_path.exists() else "(no log file)"
    raise RuntimeError(
        f"Robyn server did not start within {timeout_s}s. Last error: "
        f"{last_exc}. Log tail:\n{snippet}"
    )


def _wait_for_healthy(base_url: str, *, timeout_s: float) -> None:
    import httpx

    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        try:
            r = httpx.get(base_url + "/health", timeout=2.0)
            if r.status_code == 200:
                return
        except Exception:
            time.sleep(0.1)
    raise RuntimeError(f"Robyn server did not respond to /health within {timeout_s}s")


def _seed_corpus(
    *,
    db_path: Path,
    output_dir: Path,
    n_files: int,
    per_file: int,
) -> None:
    """Write ``n_files`` files of ``per_file`` bytes to ``output_dir`` and
    register each as a Page row.
    """
    from docscraper.core.models import Page, PageStatus, new_id, utcnow
    from docscraper.store.connection import Store

    output_dir.mkdir(parents=True, exist_ok=True)
    payload = b"x" * per_file
    for i in range(n_files):
        (output_dir / f"p{i:05d}.md").write_bytes(payload)
    store = Store.open(db_path)
    try:
        for i in range(n_files):
            store.pages.upsert(
                Page(
                    id=new_id(),
                    tech="actix",
                    version="1.0",
                    source_url=f"https://example.com/p{i}",
                    title=f"p{i}",
                    status=PageStatus.SCRAPED,
                    markdown_path=f"p{i:05d}.md",
                    created_at=utcnow(),
                    updated_at=utcnow(),
                )
            )
    finally:
        store.close()


def _seed_errors(*, db_path: Path, n: int) -> None:
    from docscraper.store.connection import Store

    store = Store.open(db_path)
    try:
        for i in range(n):
            store.errors.upsert_by_fingerprint(
                fingerprint=f"fp-{i:016x}",
                category="network",
                stage="fetch",
                severity="error",
                exception_type="NetworkError",
                message=f"msg {i}",
                ts=datetime.now(UTC),
                new_id=f"err-{i}",
            )
    finally:
        store.close()


def run(
    fixtures: list,
    server: object,
    *,
    corpus_mb: int = 256,
    n_errors: int = 5000,
    timeout_s: float = 60.0,
) -> list[StageResult]:
    """Run the streaming bench and return one :class:`StageResult` per endpoint.

    Each result has the throughput (``mb_per_s``), the peak RSS of
    the server during the download (``rss_end_kb``) and the delta
    vs. the baseline (``rss_delta_kb``). The corpus endpoint
    validates the Phase 49 budget (``rss_delta_kb`` < 32 MiB); the
    other two endpoints provide a sanity baseline.
    """

    if shutil.disk_usage("/").free < (corpus_mb + 64) * 1024 * 1024:
        return [
            StageResult(
                stage="streaming",
                fixture="skipped",
                items=0,
                bytes=0,
                duration_s=0.0,
                rss_start_kb=0,
                rss_end_kb=0,
                rss_delta_kb=0,
            )
        ]

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        data_dir = td / "data"
        output_dir = td / "out"
        config_dir = td / "configs" / "sites"
        db_path = data_dir / "docscraper.sqlite"
        config_dir.mkdir(parents=True, exist_ok=True)
        (config_dir / "actix.yaml").write_text(
            "tech: actix\nname: Actix\nbase_url: https://actix.rs/\n",
            encoding="utf-8",
        )

        # 256 MB / 64 KiB per file = 4096 files
        n_files = (corpus_mb * 1024) // 64
        per_file = 64 * 1024
        _seed_corpus(db_path=db_path, output_dir=output_dir, n_files=n_files, per_file=per_file)
        _seed_errors(db_path=db_path, n=n_errors)

        port = _find_free_port()
        env = {
            **os.environ,
            "DOCSCRAPER_API_HOST": "127.0.0.1",
            "DOCSCRAPER_API_PORT": str(port),
            "DOCSCRAPER_API_RATE_LIMIT_PER_MINUTE": "0",
            "DOCSCRAPER_DATA_DIR": str(data_dir),
            "DOCSCRAPER_DB_PATH": str(db_path),
            "DOCSCRAPER_OUTPUT_DIR": str(output_dir),
            "DOCSCRAPER_CONFIG_DIR": str(config_dir),
            "DOCSCRAPER_API_PROCESSES": "1",
            "DOCSCRAPER_API_TOKEN": "bench-token",
            "ROBYN_LOG_LEVEL": "WARN",
            "ROBYN_PORT": str(port),
        }
        log_path = td / "server.log"
        cmd = [
            sys.executable,
            "-u",
            "-m",
            "docscraper",
            "serve",
            "--host",
            "127.0.0.1",
            "--port",
            str(port),
        ]
        with open(log_path, "w") as log_fh:
            proc = subprocess.Popen(cmd, env=env, stdout=log_fh, stderr=subprocess.STDOUT)
        try:
            actual_port = _wait_for_starting_line(log_path, timeout_s=15.0)
            base_url = f"http://127.0.0.1:{actual_port}"
            _wait_for_healthy(base_url, timeout_s=10.0)
            return _measure(
                proc=proc,
                base_url=base_url,
                token="bench-token",
                timeout_s=timeout_s,
                n_files=n_files,
                per_file=per_file,
            )
        finally:
            if proc.poll() is None:
                proc.send_signal(signal.SIGTERM)
                try:
                    proc.wait(timeout=5.0)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()


def _measure(
    *,
    proc: subprocess.Popen,
    base_url: str,
    token: str,
    timeout_s: float,
    n_files: int,
    per_file: int,
) -> list[StageResult]:
    import httpx

    auth = {"Authorization": f"Bearer {token}"}
    ps_proc = psutil.Process(proc.pid)
    rss_baseline = ps_proc.memory_info().rss
    results: list[StageResult] = []
    for name, path, _expected_bytes in (
        (
            "corpus",
            f"{base_url}/v1/corpus/actix/1.0.zip",
            n_files * per_file,
        ),
        (
            "notion_zip",
            f"{base_url}/v1/export/notion-zip/actix/1.0",
            n_files * per_file,
        ),
        (
            "errors_ndjson",
            f"{base_url}/v1/errors/export.ndjson",
            None,
        ),
    ):
        peak = rss_baseline
        t0 = time.perf_counter()
        pulled = 0
        with httpx.stream("GET", path, headers=auth, timeout=timeout_s) as resp:
            assert resp.status_code == 200, f"{name}: {resp.status_code}"
            for chunk in resp.iter_bytes(chunk_size=64 * 1024):
                pulled += len(chunk)
                rss_now = ps_proc.memory_info().rss
                if rss_now > peak:
                    peak = rss_now
        dt = time.perf_counter() - t0
        mb = pulled / (1024 * 1024)
        mbps = mb / dt if dt > 0 else 0.0
        results.append(
            StageResult(
                stage="streaming",
                fixture=name,
                items=pulled,
                bytes=pulled,
                duration_s=dt,
                p50_ms=0.0,
                p95_ms=0.0,
                p99_ms=0.0,
                min_ms=0.0,
                median_ms=0.0,
                max_ms=0.0,
                rss_start_kb=rss_baseline // 1024,
                rss_end_kb=peak // 1024,
                rss_delta_kb=(peak - rss_baseline) // 1024,
                items_per_s=(pulled / dt) if dt > 0 else 0,
                mb_per_s=mbps,
            )
        )
    return results


__all__ = ["run", "is_available"]
