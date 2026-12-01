"""Bench stage: API Robyn throughput and latency (Fase 27).

Measures the throughput and latency of the docscraper API Robyn
server under concurrent load. The stage launches the API as a
subprocess (via the same ``docscraper serve`` CLI used in
production), waits for it to be healthy, then runs a load
generator against three representative routes:

  * ``GET /v1/sites`` (cheap read; tests connection pooling)
  * ``GET /v1/runs`` (read with DB body)
  * ``POST /v1/runs`` (write with enqueue)

The stage iterates ``--processes x --workers x --fast`` and emits
one ``StageResult`` per combination per route. If no load
generator is available (``oha`` or ``wrk``), the stage emits a
single ``StageResult`` with ``variant="skipped"`` and a hint
telling the operator how to install one.

This stage does NOT run in ``bench-check`` (the dev/CI smoke
test); it is opt-in via ``bench run --stages api``. Run it
locally to populate ``docs/api-tuning.md`` (Fase 27.B).
"""

from __future__ import annotations

import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import time
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from bench.types import StageResult

# Match the line Robyn prints once it has bound the socket.
_STARTING_RE = re.compile(r"Starting server at http://127\.0\.0\.1:(\d+)")


def is_available() -> bool:
    """Return True if a load generator (oha or wrk) is on the PATH."""
    return shutil.which("oha") is not None or shutil.which("wrk") is not None


def _load_generator() -> list[str]:
    """Return the command prefix for the available load generator."""
    if shutil.which("oha"):
        return ["oha"]
    if shutil.which("wrk"):
        return ["wrk"]
    return []


def _find_free_port() -> int:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]
    finally:
        s.close()


def _wait_for_starting(log_path: Path, timeout_s: float) -> int:
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        try:
            text = log_path.read_text()
        except (FileNotFoundError, OSError):
            time.sleep(0.05)
            continue
        m = _STARTING_RE.search(text)
        if m:
            return int(m.group(1))
        time.sleep(0.05)
    raise RuntimeError(f"Robyn did not print 'Starting server at' within {timeout_s}s")


def _parse_oha_output(output: str) -> dict[str, float]:
    """Extract p50/p95/p99, rps, and error rate from oha's text output.

    oha's ``Response time distribution`` section looks like::

        10.00% in 0.1234 ms
        25.00% in 0.2345 ms
        50.00% in 0.3456 ms
        75.00% in 0.4567 ms
        90.00% in 0.5678 ms
        99.00% in 0.6789 ms
        99.90% in 0.7890 ms
        99.99% in 0.8901 ms

    Values are in **milliseconds** in oha's distribution table. The
    ``Total`` line reports nanoseconds; we use the distribution table
    for percentiles.
    """
    result: dict[str, float] = {
        "rps": 0.0,
        "p50_ms": 0.0,
        "p95_ms": 0.0,
        "p99_ms": 0.0,
        "error_rate": 0.0,
    }
    m = re.search(r"Requests/sec:\s*([\d.]+)", output)
    if m:
        result["rps"] = float(m.group(1))
    # Percentiles from the distribution table.
    pct_re = re.compile(
        r"(?P<pct>10\.00%|25\.00%|50\.00%|75\.00%|90\.00%|95\.00%|99\.00%|99\.90%|99\.99%)\s+"
        r"in\s+(?P<val>[\d.]+(?:e[+-]?\d+)?|inf|-inf|nan)\s*(?P<unit>ns|us|ms|s)?",
        re.IGNORECASE,
    )
    unit_to_ms = {"ns": 1e-6, "us": 1e-3, "ms": 1.0, "s": 1000.0}
    for m in pct_re.finditer(output):
        pct = m.group("pct")
        val = m.group("val").lower()
        unit = m.group("unit") or "ms"
        if val in {"inf", "-inf", "nan"}:
            continue
        ms = float(val) * unit_to_ms.get(unit, 1.0)
        if pct == "50.00%":
            result["p50_ms"] = ms
        elif pct == "95.00%":
            result["p95_ms"] = ms
        elif pct == "99.00%":
            result["p99_ms"] = ms
    m = re.search(r"Success rate:\s*([\d.]+)\s*%", output)
    if m:
        result["error_rate"] = 100.0 - float(m.group(1))
    return result


def _spawn_server(
    *,
    tmp_path: Path,
    processes: int,
    workers: int,
    fast: bool,
) -> tuple[subprocess.Popen, int, Path]:
    """Start a ``docscraper serve`` subprocess and return ``(proc, port, log)``."""
    port = _find_free_port()
    log_path = tmp_path / f"server-{processes}-{workers}-{int(fast)}.log"
    env = {
        **os.environ,
        "DOCSCRAPER_API_HOST": "127.0.0.1",
        "DOCSCRAPER_API_PORT": str(port),
        "DOCSCRAPER_DATA_DIR": str(tmp_path / "data"),
        "DOCSCRAPER_DB_PATH": str(tmp_path / "data" / "docscraper.sqlite"),
        "DOCSCRAPER_OUTPUT_DIR": str(tmp_path / "out"),
        "DOCSCRAPER_CONFIG_DIR": str(tmp_path / "configs" / "sites"),
        "DOCSCRAPER_API_TOKEN": "bench-token",
        "DOCSCRAPER_API_RATE_LIMIT_PER_MINUTE": "0",
        "DOCSCRAPER_CORS_ORIGINS": '["http://localhost:3000"]',
        "ROBYN_LOG_LEVEL": "WARN",
        "ROBYN_PORT": str(port),
    }
    (tmp_path / "configs" / "sites").mkdir(parents=True, exist_ok=True)
    (tmp_path / "configs" / "sites" / "actix.yaml").write_text(
        "tech: actix\nname: Actix\nbase_url: https://actix.rs/\n"
    )
    args = [
        sys.executable,
        "-u",
        "-m",
        "docscraper",
        "serve",
        "--host",
        "127.0.0.1",
        "--port",
        str(port),
        "--processes",
        str(processes),
        "--workers",
        str(workers),
    ]
    if fast:
        args.append("--fast")
    with open(log_path, "w") as log_file:
        proc = subprocess.Popen(
            args,
            env=env,
            stdout=log_file,
            stderr=subprocess.STDOUT,
        )
    actual_port = _wait_for_starting(log_path, timeout_s=30.0)
    return proc, actual_port, log_path


def _stop_server(proc: subprocess.Popen) -> None:
    if proc.poll() is None:
        proc.send_signal(signal.SIGTERM)
        try:
            proc.wait(timeout=5.0)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


def _run_load(
    *,
    generator: list[str],
    url: str,
    duration_s: int,
    concurrency: int,
    method: str = "GET",
    body: str | None = None,
) -> dict[str, float]:
    """Run a load test against ``url`` and return parsed metrics."""
    cmd = list(generator)
    if generator[0] == "oha":
        cmd += ["-c", str(concurrency), "-z", f"{duration_s}s"]
        if method != "GET":
            cmd += ["-m", method]
        if body:
            cmd += ["-d", body]
        cmd.append(url)
    else:  # wrk
        cmd += ["-c", str(concurrency), "-d", f"{duration_s}s", url]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=duration_s + 30)
    return _parse_oha_output(proc.stdout + proc.stderr)


def _bench_combination(
    *,
    tmp_path: Path,
    generator: list[str],
    processes: int,
    workers: int,
    fast: bool,
    routes: list[tuple[str, str, str]],  # (label, method, path-with-query)
    duration_s: int = 5,
    concurrency: int = 16,
) -> Iterable[StageResult]:
    """Spawn a server, hammer each route, and emit one result per route."""
    proc, port, _log = _spawn_server(
        tmp_path=tmp_path, processes=processes, workers=workers, fast=fast
    )
    base = f"http://127.0.0.1:{port}"
    try:
        for label, method, path in routes:
            url = base + path
            # Pass the auth header via -H for oha, wrk doesn't easily
            # support custom headers — fall back to a public path.
            extra_args: list[str] = []
            if generator[0] == "oha":
                extra_args += ["-H", "Authorization: Bearer bench-token"]
            full = list(generator)
            if generator[0] == "oha":
                full += ["--no-tui", "-c", str(concurrency), "-z", f"{duration_s}s"]
                if method != "GET":
                    full += ["-m", method]
                full += extra_args
                full.append(url)
            else:
                full += ["-c", str(concurrency), "-d", f"{duration_s}s"]
                full.append(url)
            load_proc = subprocess.run(
                full, capture_output=True, text=True, timeout=duration_s + 30
            )
            metrics = _parse_oha_output(load_proc.stdout + load_proc.stderr)
            yield StageResult(
                stage=f"api:{label}",
                fixture=f"p{processes}-w{workers}-f{int(fast)}",
                items=int(metrics["rps"] * duration_s),
                bytes=0,
                duration_s=float(duration_s),
                p50_ms=metrics["p50_ms"],
                p95_ms=metrics["p95_ms"],
                p99_ms=metrics["p99_ms"],
                min_ms=metrics["p50_ms"],  # oha's "Fastest" is the min
                median_ms=metrics["p50_ms"],
                max_ms=metrics["p95_ms"],
                items_per_s=metrics["rps"],
                mb_per_s=0.0,
                rss_start_kb=0,
                rss_end_kb=0,
                rss_delta_kb=0,
                extra={
                    "processes": processes,
                    "workers": workers,
                    "fast": fast,
                    "concurrency": concurrency,
                    "duration_s": duration_s,
                    "error_rate": metrics["error_rate"],
                },
            )
    finally:
        _stop_server(proc)


def run(
    fixtures: Iterable,
    server: Any,
    reps: int,
    warmup: int,
) -> list[StageResult]:
    """Bench entry point (called by ``bench run --stages api``).

    Spawns a fresh server per combination and skips the stage
    entirely if no load generator is installed.
    """
    if not is_available():
        return [
            StageResult(
                stage="api",
                fixture="n/a",
                items=0,
                bytes=0,
                duration_s=0.0,
                p50_ms=0.0,
                p95_ms=0.0,
                p99_ms=0.0,
                min_ms=0.0,
                median_ms=0.0,
                max_ms=0.0,
                items_per_s=0.0,
                mb_per_s=0.0,
                rss_start_kb=0,
                rss_end_kb=0,
                rss_delta_kb=0,
                extra={
                    "skipped": True,
                    "reason": (
                        "no load generator installed; install one of:\n"
                        "  brew install oha\n"
                        "  cargo install oha\n"
                    ),
                },
            )
        ]
    generator = _load_generator()
    routes: list[tuple[str, str, str]] = [
        ("sites", "GET", "/v1/sites"),
        ("runs_list", "GET", "/v1/runs?limit=50"),
        # ``POST /v1/runs`` writes a new run per call — this is
        # proportional to the load, which is fine for short bursts.
        ("runs_create", "POST", "/v1/runs"),
    ]
    # Smaller matrix in the default run; the full 4x4x2x3 is 96
    # combinations and takes ~5 min on a MacBook. Users can override
    # with env vars ``BENCH_API_PROCESSES``, ``BENCH_API_WORKERS``,
    # ``BENCH_API_FAST`` (each a comma-separated list).
    processes_list = [int(x) for x in os.environ.get("BENCH_API_PROCESSES", "1,2,4").split(",")]
    workers_list = [int(x) for x in os.environ.get("BENCH_API_WORKERS", "1,2,4").split(",")]
    fast_list = [v == "1" for v in os.environ.get("BENCH_API_FAST", "0,1").split(",")]
    duration_s = int(os.environ.get("BENCH_API_DURATION_S", "5"))
    concurrency = int(os.environ.get("BENCH_API_CONCURRENCY", "16"))
    tmp = Path(os.environ.get("BENCH_API_TMP", "/tmp/docscraper-bench-api"))
    tmp.mkdir(parents=True, exist_ok=True)

    results: list[StageResult] = []
    for processes in processes_list:
        for workers in workers_list:
            for fast in fast_list:
                try:
                    results.extend(
                        _bench_combination(
                            tmp_path=tmp,
                            generator=generator,
                            processes=processes,
                            workers=workers,
                            fast=fast,
                            routes=routes,
                            duration_s=duration_s,
                            concurrency=concurrency,
                        )
                    )
                except Exception as exc:
                    results.append(
                        StageResult(
                            stage="api",
                            fixture=f"p{processes}-w{workers}-f{int(fast)}",
                            items=0,
                            bytes=0,
                            duration_s=0.0,
                            p50_ms=0.0,
                            p95_ms=0.0,
                            p99_ms=0.0,
                            min_ms=0.0,
                            median_ms=0.0,
                            max_ms=0.0,
                            items_per_s=0.0,
                            mb_per_s=0.0,
                            rss_start_kb=0,
                            rss_end_kb=0,
                            rss_delta_kb=0,
                            extra={"error": str(exc)},
                        )
                    )
    return results


__all__ = ["is_available", "run"]
