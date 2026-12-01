"""Unit and concurrency tests for RunLogger and failure diagnostics (Phase 64)."""

from __future__ import annotations

import asyncio
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import pytest

from docscraper.core.run_logger import (
    FRIENDLY_MESSAGES,
    RunDiagnostics,
    RunLogger,
    classify_failure,
    stream_run_log,
)


def test_classify_failure_categories() -> None:
    # 1. 404
    d404 = classify_failure("https://ex.com/missing", "FETCH", "404 Not Found", http_status=404)
    assert d404.error_type == "HTTP_404"
    assert d404.friendly_message == FRIENDLY_MESSAGES["HTTP_404"]
    assert "Omisión" in d404.action_taken

    # 2. 401/403
    d401 = classify_failure("https://ex.com/private", "FETCH", "Forbidden", http_status=403)
    assert d401.error_type == "HTTP_AUTH"
    assert d401.friendly_message == FRIENDLY_MESSAGES["HTTP_AUTH"]

    # 3. 429/503
    d429 = classify_failure("https://ex.com/busy", "FETCH", "Rate limited", http_status=429)
    assert d429.error_type == "HTTP_RATE_LIMIT"
    assert d429.friendly_message == FRIENDLY_MESSAGES["HTTP_RATE_LIMIT"]

    # 4. Timeout
    d_to = classify_failure("https://ex.com/slow", "FETCH", "ConnectTimeout: timed out")
    assert d_to.error_type == "TIMEOUT"
    assert d_to.friendly_message == FRIENDLY_MESSAGES["TIMEOUT"]

    # 5. Robots
    d_rob = classify_failure("https://ex.com/disallowed", "DISCOVER", "Blocked by robots.txt")
    assert d_rob.error_type == "ROBOTS"
    assert d_rob.friendly_message == FRIENDLY_MESSAGES["ROBOTS"]

    # 6. SPA / Empty
    d_spa = classify_failure("https://ex.com/app", "EXTRACT", "empty html content / SPA")
    assert d_spa.error_type == "SPA_EMPTY"
    assert d_spa.friendly_message == FRIENDLY_MESSAGES["SPA_EMPTY"]

    # 7. Selector
    d_sel = classify_failure(
        "https://ex.com/docs", "EXTRACT", "main container selector no coincide"
    )
    assert d_sel.error_type == "SELECTOR_NOT_FOUND"
    assert d_sel.friendly_message == FRIENDLY_MESSAGES["SELECTOR_NOT_FOUND"]

    # 8. Quality
    d_qua = classify_failure("https://ex.com/bad", "QUALITY", "text ratio below threshold 0.15")
    assert d_qua.error_type == "QUALITY_FAILED"
    assert d_qua.friendly_message == FRIENDLY_MESSAGES["QUALITY_FAILED"]

    # 9. DNS Error
    d_dns = classify_failure(
        "https://invalid.test", "FETCH", "gaierror: nodename nor servname provided"
    )
    assert d_dns.error_type == "DNS_ERROR"
    assert d_dns.friendly_message == FRIENDLY_MESSAGES["DNS_ERROR"]
    assert "Omisión inmediata" in d_dns.action_taken


def test_mixed_run_simulation_log(tmp_path: Path) -> None:
    """Simulate a run with mixed links: 1 success, 1 404, 1 timeout, 1 selector failure."""
    log_file = tmp_path / "test_run" / "log.txt"
    rlog = RunLogger("run-mixed-123", log_path=log_file)
    rlog.set_total_links(4)

    # 1. Enlace exitoso
    url_ok = "https://example.com/page-success"
    rlog.log_discover(url_ok, origin="links.txt:1", link_index=1, total_links=4)
    rlog.log_fetch(
        url_ok,
        status_code=200,
        elapsed_ms=85.0,
        protocol="HTTP/2",
        bytes_count=15200,
        link_index=1,
        total_links=4,
    )
    rlog.log_render(url_ok, elapsed_ms=0.0, js_needed=False, link_index=1, total_links=4)
    rlog.log_extract(
        url_ok,
        adapter_name="generic",
        title="Página 1",
        headings_count=5,
        code_blocks_count=2,
        link_index=1,
        total_links=4,
    )
    rlog.log_convert(
        url_ok,
        backend="python",
        bytes_count=3500,
        out_path="out/adhoc/run-mixed-123/page-1.md",
        link_index=1,
        total_links=4,
    )
    rlog.log_quality(
        url_ok, verdict="OK", text_ratio=0.45, has_h1=True, link_index=1, total_links=4
    )
    rlog.log_export(url_ok, dest="out/adhoc/run-mixed-123/page-1.md", link_index=1, total_links=4)

    # 2. Enlace con error 404
    url_404 = "https://example.com/not-found"
    rlog.log_discover(url_404, origin="links.txt:2", link_index=2, total_links=4)
    d404 = classify_failure(url_404, "FETCH", "HTTP 404 Not Found", http_status=404)
    rlog.log_failure(url_404, "FETCH", d404, link_index=2, total_links=4)

    # 3. Enlace con Timeout
    url_to = "https://example.com/timeout"
    rlog.log_discover(url_to, origin="links.txt:3", link_index=3, total_links=4)
    dto = classify_failure(url_to, "FETCH", "ConnectTimeout: connection timed out after 30s")
    rlog.log_failure(url_to, "FETCH", dto, link_index=3, total_links=4)

    # 4. Enlace con fallo de selector
    url_sel = "https://example.com/selector-fail"
    rlog.log_discover(url_sel, origin="links.txt:4", link_index=4, total_links=4)
    rlog.log_fetch(
        url_sel, status_code=200, elapsed_ms=110.0, bytes_count=8000, link_index=4, total_links=4
    )
    dsel = classify_failure(url_sel, "EXTRACT", "main content selector no coincide con DOM")
    rlog.log_failure(url_sel, "EXTRACT", dsel, link_index=4, total_links=4)

    # Resumen final
    summary = rlog.log_summary()

    assert summary.total_links == 4
    assert summary.processed == 4
    assert summary.succeeded == 1
    assert summary.failed == 3
    assert len(summary.failures) == 3

    content = rlog.read_log()
    assert "[run-mixed-123]" in content
    assert "[DISCOVER]" in content
    assert "[FETCH]" in content
    assert "[RENDER]" in content
    assert "[EXTRACT]" in content
    assert "[CONVERT]" in content
    assert "[QUALITY]" in content
    assert "[EXPORT]" in content
    assert "[FALLO] URL: https://example.com/not-found | Etapa: FETCH" in content
    assert FRIENDLY_MESSAGES["HTTP_404"] in content
    assert FRIENDLY_MESSAGES["TIMEOUT"] in content
    assert FRIENDLY_MESSAGES["SELECTOR_NOT_FOUND"] in content
    assert "[RESUMEN FINAL]" in content
    assert "Exitosos:         1" in content
    assert "Fallidos:         3" in content


def test_mixed_run_quality_is_not_counted_as_failure(tmp_path: Path) -> None:
    """A suspicious page stays a warning and is not counted twice."""
    log_file = tmp_path / "test_run" / "log.txt"
    rlog = RunLogger("run-quality-123", log_path=log_file)
    rlog.set_total_links(3)
    for idx, url in enumerate(
        ("https://example.com/ok", "https://example.com/warn", "https://example.com/dup"),
        start=1,
    ):
        rlog.log_discover(url, origin="links.txt", link_index=idx, total_links=3)
        rlog.log_convert(
            url,
            backend="python",
            bytes_count=1000,
            out_path=f"out/{idx}.md",
            link_index=idx,
            total_links=3,
        )
    rlog.log_quality("https://example.com/ok", verdict="OK", reason=None)
    rlog.log_quality("https://example.com/warn", verdict="SUSPICIOUS", reason="single_h1")
    rlog.log_duplicate("https://example.com/dup", "https://example.com/ok")
    diag = rlog.log_summary()
    assert diag.processed == 3
    assert diag.succeeded == 1
    assert diag.suspicious == 1
    assert diag.duplicates == 1
    assert diag.failed == 0
    content = rlog.read_log()
    assert "Sospechosos:      1" in content
    assert "Duplicados:       1" in content
    assert "Fallidos:         0" in content
    assert "Veredicto: SUSPICIOUS (single_h1)" in content


def test_failed_page_cannot_be_downgraded_by_later_events(tmp_path: Path) -> None:
    rlog = RunLogger("run-fail-123", log_path=tmp_path / "log.txt")
    rlog.set_total_links(1)
    url = "https://example.com/broken"
    diag = classify_failure(url, "FETCH", "HTTP 500", http_status=500)
    rlog.log_failure(url, "FETCH", diag)
    rlog.log_skip(url, "late skip")
    rlog.log_quality(url, "OK")
    result = rlog.get_diagnostics()
    assert result.processed == 1
    assert result.failed == 1
    assert result.succeeded == 0
    assert result.skipped == 0


def _worker_write_task(log_path_str: str, worker_id: int, count: int) -> int:
    """Worker task executed in separate processes for concurrency test."""
    rlog = RunLogger("run-concurrency", log_path=Path(log_path_str))
    for i in range(count):
        rlog._write_atomic(f"WORKER_{worker_id}_LINE_{i}: message content and metadata")
    return count


def test_concurrent_atomic_logging(tmp_path: Path) -> None:
    """Verify that multiple worker processes writing concurrently produce no corrupted or broken lines."""
    log_file = tmp_path / "concurrency_test.log"
    workers = 4
    lines_per_worker = 100

    with ProcessPoolExecutor(max_workers=workers) as pool:
        futures = [
            pool.submit(_worker_write_task, str(log_file), wid, lines_per_worker)
            for wid in range(workers)
        ]
        results = [f.result() for f in futures]

    assert sum(results) == workers * lines_per_worker

    lines = log_file.read_text(encoding="utf-8").splitlines()
    assert len(lines) == workers * lines_per_worker

    for line in lines:
        assert line.startswith("WORKER_")
        assert ": message content and metadata" in line


@pytest.mark.asyncio
async def test_stream_run_log_generator(tmp_path: Path) -> None:
    """Verify that stream_run_log streams chunks in real time as file grows."""
    log_file = tmp_path / "stream_test.log"
    rlog = RunLogger("stream-run-1", log_path=log_file)

    class DummyStore:
        class DummyRuns:
            def __init__(self) -> None:
                self.is_done = False

            def find_by_id(self, _run_id: str) -> Any:
                class DummyRun:
                    def __init__(self, done: bool) -> None:
                        self.status = "succeeded" if done else "running"

                return DummyRun(self.is_done)

        def __init__(self) -> None:
            self.runs = self.DummyRuns()

    dummy_store = DummyStore()

    # Escribir primera línea antes del stream
    rlog.log_discover("https://ex.com/1", origin="links.txt:1")

    received_chunks: list[bytes] = []

    async def _stream_reader() -> None:
        async for chunk in stream_run_log(
            "stream-run-1",
            log_path=log_file,
            store=dummy_store,
            poll_interval=0.05,
            idle_timeout=2.0,
        ):
            received_chunks.append(chunk)

    reader_task = asyncio.create_task(_stream_reader())
    await asyncio.sleep(0.1)

    # Escribir segunda línea mientras el stream corre
    rlog.log_fetch("https://ex.com/1", status_code=200, elapsed_ms=45.0)
    await asyncio.sleep(0.1)

    # Marcar run como terminado y escribir resumen
    rlog.log_summary(RunDiagnostics(run_id="stream-run-1", total_links=1, processed=1, succeeded=1))
    dummy_store.runs.is_done = True
    await asyncio.sleep(0.15)

    await asyncio.wait_for(reader_task, timeout=2.0)

    full_output = b"".join(received_chunks).decode("utf-8")
    assert "[DISCOVER]" in full_output
    assert "[FETCH]" in full_output
    assert "[RESUMEN FINAL]" in full_output
