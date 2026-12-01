"""Execution logger, atomic traceability, and failure diagnostics (Phase 64).

Provides real-time per-run human-readable logging with atomic cross-process file
synchronization, stage transitions (DISCOVER, FETCH, RENDER, EXTRACT, CONVERT,
QUALITY, EXPORT), structured failure classification ([FALLO]), and a final summary
([RESUMEN FINAL]).
"""

from __future__ import annotations

import contextlib
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

# Optional fcntl for POSIX cross-process file locking
try:
    import fcntl
except ImportError:  # pragma: no cover - Windows fallback
    fcntl = None  # type: ignore[assignment]


# ---------------------------------------------------------------------------
# Failure Classification Models
# ---------------------------------------------------------------------------

FRIENDLY_MESSAGES: dict[str, str] = {
    "HTTP_404": "Recurso no encontrado (URL inválida o página eliminada)",
    "HTTP_AUTH": "Acceso denegado / autenticación requerida o bloqueo anti-bot",
    "HTTP_RATE_LIMIT": "Rate limit excedido por el servidor remoto o servicio no disponible",
    "TIMEOUT": "Tiempo de espera agotado al conectar o recibir respuesta tras N reintentos",
    "DNS_ERROR": "Error de resolución DNS (dominio inexistente o inválido)",
    "ROBOTS": "Ruta bloqueada por robots.txt del sitio",
    "SPA_EMPTY": "HTML vacío o sin contenido principal extraíble (requiere renderizado JS)",
    "SELECTOR_NOT_FOUND": "El selector de contenido principal configurado no coincide con el DOM",
    "QUALITY_FAILED": "La página fue marcada como suspicious/failed (ej. exceso de restos de UI o ratio de texto insuficiente)",
    "GENERIC": "Fallo inesperado durante la ejecución de la etapa",
}


@dataclass
class FailureDiagnostic:
    """Structured details for a single stage failure."""

    url: str
    stage: str
    error_type: str
    friendly_message: str
    root_cause: str
    action_taken: str
    clean_trace: str | None = None
    suggested_fix: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class RunDiagnostics:
    """Summary of run results and classified failures."""

    run_id: str
    total_links: int = 0
    processed: int = 0
    succeeded: int = 0
    suspicious: int = 0
    skipped: int = 0
    duplicates: int = 0
    failed: int = 0
    duration_seconds: float = 0.0
    failures: list[FailureDiagnostic] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "run_id": self.run_id,
            "total_links": self.total_links,
            "processed": self.processed,
            "succeeded": self.succeeded,
            "suspicious": self.suspicious,
            "skipped": self.skipped,
            "duplicates": self.duplicates,
            "failed": self.failed,
            "duration_seconds": round(self.duration_seconds, 2),
            "failures": [f.to_dict() for f in self.failures],
        }


def classify_failure(
    url: str,
    stage: str,
    exc_or_msg: Exception | str,
    *,
    http_status: int | None = None,
    clean_trace: str | None = None,
    details: dict[str, Any] | None = None,
) -> FailureDiagnostic:
    """Map errors and HTTP statuses into friendly diagnostic explanations."""
    err_str = str(exc_or_msg)
    err_type = type(exc_or_msg).__name__ if isinstance(exc_or_msg, Exception) else "Error"
    stage_upper = stage.upper()
    _ = details or {}

    # 1. HTTP Status checks
    if http_status == 404 or "404" in err_str:
        return FailureDiagnostic(
            url=url,
            stage=stage_upper,
            error_type="HTTP_404",
            friendly_message=FRIENDLY_MESSAGES["HTTP_404"],
            root_cause=f"HTTP 404 Not Found para la URL solicitada ({err_str})",
            action_taken="Omisión de la página (no se encolan etapas posteriores)",
            clean_trace=clean_trace or err_str,
            suggested_fix="Verificar si la URL cambió de estructura o fue eliminada; actualizar seed URLs o enlaces asociados.",
        )
    if http_status in (401, 403) or any(
        x in err_str for x in ("401", "403", "forbidden", "unauthorized")
    ):
        return FailureDiagnostic(
            url=url,
            stage=stage_upper,
            error_type="HTTP_AUTH",
            friendly_message=FRIENDLY_MESSAGES["HTTP_AUTH"],
            root_cause=f"HTTP {http_status or '401/403'}: Autenticación denegada o protección anti-bot ({err_str})",
            action_taken="Omisión de la página por rechazo de acceso del servidor remoto",
            clean_trace=clean_trace or err_str,
            suggested_fix="El servidor requiere autenticación o bloqueó la IP/User-Agent; verificar cabeceras o cookies.",
        )
    if http_status in (429, 503) or any(
        x in err_str.lower() for x in ("429", "503", "rate limit", "too many requests")
    ):
        return FailureDiagnostic(
            url=url,
            stage=stage_upper,
            error_type="HTTP_RATE_LIMIT",
            friendly_message=FRIENDLY_MESSAGES["HTTP_RATE_LIMIT"],
            root_cause=f"HTTP {http_status or '429/503'}: Servidor saturado o cuota excedida ({err_str})",
            action_taken="Reintento con backoff exponencial o detención de solicitud",
            clean_trace=clean_trace or err_str,
            suggested_fix="Aumentar rate_limit_seconds o reducir la concurrencia en la configuración del sitio.",
        )

    # 2. Network / DNS / Timeout checks
    lowered = err_str.lower()
    if any(
        k in lowered
        for k in (
            "gaierror",
            "nodename nor servname",
            "name or service not known",
            "temporary failure in name resolution",
            "failed to resolve",
            "nxdomain",
            ".invalid",
        )
    ):
        return FailureDiagnostic(
            url=url,
            stage=stage_upper,
            error_type="DNS_ERROR",
            friendly_message=FRIENDLY_MESSAGES["DNS_ERROR"],
            root_cause=f"Fallo de resolución de nombre de host / DNS ({err_str})",
            action_taken="Omisión inmediata de la página (no se reintenta dominio inválido)",
            clean_trace=clean_trace or err_str,
            suggested_fix="Comprobar la sintaxis del dominio o la conectividad de red del host.",
        )
    if any(k in lowered for k in ("timeout", "timed out", "connecttimeout", "readtimeout")):
        return FailureDiagnostic(
            url=url,
            stage=stage_upper,
            error_type="TIMEOUT",
            friendly_message=FRIENDLY_MESSAGES["TIMEOUT"],
            root_cause=f"Tiempo de espera agotado al conectar o recibir respuesta ({err_str})",
            action_taken="Reintento según política de reintentos o marcado como fallido",
            clean_trace=clean_trace or err_str,
            suggested_fix="Incrementar http_timeout_seconds o verificar si el servidor está bloqueando peticiones lentas.",
        )

    # 3. Robots.txt checks
    if any(k in lowered for k in ("robots.txt", "blocked by robots", "robotsblocked")):
        return FailureDiagnostic(
            url=url,
            stage=stage_upper,
            error_type="ROBOTS",
            friendly_message=FRIENDLY_MESSAGES["ROBOTS"],
            root_cause=f"La URL está excluida por robots.txt del host ({err_str})",
            action_taken="Omisión respetando directivas de cortesía de robots.txt",
            clean_trace=clean_trace or err_str,
            suggested_fix="Verificar directivas de robots.txt en el dominio objetivo.",
        )

    # 4. SPA / Empty content checks
    if any(
        k in lowered
        for k in ("spa", "empty html", "empty content", "renderizado js", "sin contenido principal")
    ):
        return FailureDiagnostic(
            url=url,
            stage=stage_upper,
            error_type="SPA_EMPTY",
            friendly_message=FRIENDLY_MESSAGES["SPA_EMPTY"],
            root_cause=f"El HTML recibido no contiene texto ni etiquetas de contenido principal ({err_str})",
            action_taken="Reintento con renderizado Playwright (--render-js) o reporte de contenido vacío",
            clean_trace=clean_trace or err_str,
            suggested_fix="El sitio es una SPA renderizada en cliente; activar needs_js / --render-js.",
        )

    # 5. Selector checks
    if any(
        k in lowered
        for k in ("selector", "selector no coincide", "container not found", "main container")
    ):
        return FailureDiagnostic(
            url=url,
            stage=stage_upper,
            error_type="SELECTOR_NOT_FOUND",
            friendly_message=FRIENDLY_MESSAGES["SELECTOR_NOT_FOUND"],
            root_cause=f"Ningún selector configurado ni heurístico coincidió en el DOM ({err_str})",
            action_taken="Fallback automático a GenericAdapter / trafilatura",
            clean_trace=clean_trace or err_str,
            suggested_fix="Inspeccionar el DOM y actualizar el selector en configs/sites/<tech>.yaml o crear un adaptador dedicado.",
        )

    # 6. Quality validation checks
    if stage_upper == "QUALITY" or any(
        k in lowered for k in ("quality", "suspicious", "text ratio", "h1")
    ):
        return FailureDiagnostic(
            url=url,
            stage=stage_upper,
            error_type="QUALITY_FAILED",
            friendly_message=FRIENDLY_MESSAGES["QUALITY_FAILED"],
            root_cause=f"Fallo en validación de umbrales de calidad de Markdown ({err_str})",
            action_taken="Marcado como sospechoso o fallido en el manifest del corpus",
            clean_trace=clean_trace or err_str,
            suggested_fix="Revisar si el contenido extraído contiene exceso de restos de UI o si falta el encabezado H1.",
        )

    # 7. Generic fallback
    return FailureDiagnostic(
        url=url,
        stage=stage_upper,
        error_type=err_type,
        friendly_message=FRIENDLY_MESSAGES["GENERIC"],
        root_cause=err_str,
        action_taken="Marcado como fallido y registro en eventos de error",
        clean_trace=clean_trace or err_str,
        suggested_fix="Revisar traza de error en los logs detallados para diagnosticar el fallo inesperado.",
    )


# ---------------------------------------------------------------------------
# RunLogger
# ---------------------------------------------------------------------------


class RunLogger:
    """Manages an atomic per-run log.txt file with stage traceability and diagnostics."""

    def __init__(self, run_id: str, log_path: Path | str | None = None) -> None:
        self.run_id = run_id
        if log_path is None:
            try:
                from docscraper.core.config import get_settings

                self.log_path = get_settings().output_dir / "runs" / run_id / "log.txt"
            except Exception:
                self.log_path = Path("out/runs") / run_id / "log.txt"
        else:
            self.log_path = Path(log_path)
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        self.log_ndjson_path = self.log_path.with_suffix(".ndjson")

        self._start_time: datetime = datetime.now(UTC)
        self._total_links: int = 0
        self._processed: int = 0
        self._succeeded: int = 0
        self._skipped: int = 0
        self._failed: int = 0
        self._failures: list[FailureDiagnostic] = []
        self._outcomes: dict[str, str] = {}

    def set_total_links(self, count: int) -> None:
        self._total_links = count

    def _set_outcome(self, url: str, outcome: str) -> None:
        """Record the current outcome for ``url`` (one bucket per URL).

        A failed URL stays failed: later informational events must not
        downgrade it. ``duplicate`` is allowed to override a previous
        success because the dedupe pass runs at the very end.
        """
        current = self._outcomes.get(url)
        if current == "failed" and outcome in ("ok", "suspicious", "skipped"):
            return
        self._outcomes[url] = outcome

    def _outcome_counts(self) -> dict[str, int]:
        if not self._outcomes:
            return {
                "processed": self._processed,
                "succeeded": self._succeeded,
                "suspicious": 0,
                "skipped": self._skipped,
                "duplicates": 0,
                "failed": self._failed,
            }
        counts = {"ok": 0, "suspicious": 0, "skipped": 0, "duplicate": 0, "failed": 0}
        for outcome in self._outcomes.values():
            if outcome in counts:
                counts[outcome] += 1
        return {
            "processed": len(self._outcomes),
            "succeeded": counts["ok"],
            "suspicious": counts["suspicious"],
            "skipped": counts["skipped"],
            "duplicates": counts["duplicate"],
            "failed": counts["failed"],
        }

    def _format_prefix(
        self,
        stage: str,
        link_index: int | None = None,
        total_links: int | None = None,
    ) -> str:
        now_str = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        tot = total_links if total_links is not None else self._total_links
        link_part = f" [link {link_index}/{tot}]" if link_index is not None and tot > 0 else ""
        return f"{now_str} [{self.run_id}]{link_part} [{stage.upper()}]"

    def _write_atomic(self, text: str, structured: dict[str, Any] | None = None) -> None:
        """Write string atomically using flock to prevent broken/interleaved lines."""
        if not text.endswith("\n"):
            text += "\n"
        with open(self.log_path, "a", encoding="utf-8") as f:
            if fcntl is not None:
                with contextlib.suppress(Exception):
                    fcntl.flock(f.fileno(), fcntl.LOCK_EX)
            try:
                f.write(text)
                f.flush()
            finally:
                if fcntl is not None:
                    with contextlib.suppress(Exception):
                        fcntl.flock(f.fileno(), fcntl.LOCK_UN)

        if structured is not None:
            import json as _json

            json_line = _json.dumps(structured, default=str) + "\n"
            with open(self.log_ndjson_path, "a", encoding="utf-8") as f_nd:
                if fcntl is not None:
                    with contextlib.suppress(Exception):
                        fcntl.flock(f_nd.fileno(), fcntl.LOCK_EX)
                try:
                    f_nd.write(json_line)
                    f_nd.flush()
                finally:
                    if fcntl is not None:
                        with contextlib.suppress(Exception):
                            fcntl.flock(f_nd.fileno(), fcntl.LOCK_UN)

    # -----------------------------------------------------------------------
    # Step-by-step stage logging
    # -----------------------------------------------------------------------

    def log_discover(
        self,
        url: str,
        origin: str,
        *,
        link_index: int | None = None,
        total_links: int | None = None,
    ) -> None:
        prefix = self._format_prefix("DISCOVER", link_index, total_links)
        line = f"{prefix} origen: {origin} -> {url}"
        structured = {
            "timestamp": datetime.now(UTC).isoformat(),
            "run_id": self.run_id,
            "stage": "DISCOVER",
            "level": "info",
            "url": url,
            "message": line,
            "details": {"origin": origin},
        }
        self._write_atomic(line, structured)

    def log_fetch(
        self,
        url: str,
        status_code: int,
        elapsed_ms: float,
        *,
        protocol: str = "HTTP/2",
        bytes_count: int = 0,
        headers: dict[str, str] | None = None,
        redirect_url: str | None = None,
        link_index: int | None = None,
        total_links: int | None = None,
    ) -> None:
        prefix = self._format_prefix("FETCH", link_index, total_links)
        redir_str = f" -> redir: {redirect_url}" if redirect_url else ""
        line = (
            f"{prefix} GET {url} ({protocol}, {elapsed_ms:.1f}ms, "
            f"código {status_code}, {bytes_count} bytes){redir_str}"
        )
        structured = {
            "timestamp": datetime.now(UTC).isoformat(),
            "run_id": self.run_id,
            "stage": "FETCH",
            "level": "info" if status_code < 400 else "error",
            "url": url,
            "message": line,
            "details": {
                "status_code": status_code,
                "elapsed_ms": round(elapsed_ms, 2),
                "bytes_count": bytes_count,
                "protocol": protocol,
                "headers": headers or {},
                "redirect_url": redirect_url,
            },
        }
        self._write_atomic(line, structured)

    def log_render(
        self,
        url: str,
        *,
        elapsed_ms: float = 0.0,
        js_needed: bool = False,
        link_index: int | None = None,
        total_links: int | None = None,
    ) -> None:
        prefix = self._format_prefix("RENDER", link_index, total_links)
        if js_needed:
            line = f"{prefix} Playwright renderizado activo ({elapsed_ms:.1f}ms) para {url}"
        else:
            line = f"{prefix} Renderizado estático suficiente (sin Playwright) para {url}"
        structured = {
            "timestamp": datetime.now(UTC).isoformat(),
            "run_id": self.run_id,
            "stage": "RENDER",
            "level": "info",
            "url": url,
            "message": line,
            "details": {"elapsed_ms": round(elapsed_ms, 2), "js_needed": js_needed},
        }
        self._write_atomic(line, structured)

    def log_extract(
        self,
        url: str,
        adapter_name: str,
        *,
        title: str | None = None,
        headings_count: int = 0,
        code_blocks_count: int = 0,
        selector_info: str | None = None,
        selectors_matched: list[str] | None = None,
        selectors_missed: list[str] | None = None,
        stripped_elements: list[str] | None = None,
        fallback_reason: str | None = None,
        headings_breakdown: dict[str, int] | None = None,
        code_languages: list[str] | None = None,
        tables_count: int = 0,
        link_index: int | None = None,
        total_links: int | None = None,
    ) -> None:
        prefix = self._format_prefix("EXTRACT", link_index, total_links)
        title_str = f"'{title}'" if title else "(sin título)"
        sel_str = f"selector={selector_info}, " if selector_info else ""
        line = (
            f"{prefix} Adaptador: {adapter_name} ({sel_str}título={title_str}, "
            f"{headings_count} encabezados, {code_blocks_count} bloques de código) para {url}"
        )
        structured = {
            "timestamp": datetime.now(UTC).isoformat(),
            "run_id": self.run_id,
            "stage": "EXTRACT",
            "level": "info",
            "url": url,
            "message": line,
            "details": {
                "adapter": adapter_name,
                "title": title,
                "headings_count": headings_count,
                "code_blocks_count": code_blocks_count,
                "selector_info": selector_info,
                "selectors_matched": selectors_matched or [],
                "selectors_missed": selectors_missed or [],
                "stripped_elements": stripped_elements or [],
                "fallback_reason": fallback_reason,
                "headings_breakdown": headings_breakdown or {},
                "code_languages": code_languages or [],
                "tables_count": tables_count,
            },
        }
        self._write_atomic(line, structured)

    def log_convert(
        self,
        url: str,
        backend: str,
        bytes_count: int,
        out_path: str,
        *,
        markdown_chars: int = 0,
        mermaid_tables: int = 0,
        internal_links: int = 0,
        external_links: int = 0,
        link_index: int | None = None,
        total_links: int | None = None,
    ) -> None:
        prefix = self._format_prefix("CONVERT", link_index, total_links)
        line = f"{prefix} Conversión Markdown ({backend}): {bytes_count} bytes -> {out_path} para {url}"
        structured = {
            "timestamp": datetime.now(UTC).isoformat(),
            "run_id": self.run_id,
            "stage": "CONVERT",
            "level": "info",
            "url": url,
            "message": line,
            "details": {
                "backend": backend,
                "bytes_count": bytes_count,
                "markdown_chars": markdown_chars or bytes_count,
                "out_path": out_path,
                "mermaid_tables": mermaid_tables,
                "internal_links": internal_links,
                "external_links": external_links,
            },
        }
        self._write_atomic(line, structured)
        self._processed += 1
        self._succeeded += 1
        self._set_outcome(url, "ok")

    def log_quality(
        self,
        url: str,
        verdict: str,
        *,
        reason: str | None = None,
        text_ratio: float | None = None,
        boilerplate_ratio: float | None = None,
        has_h1: bool | None = None,
        flags: list[str] | None = None,
        link_index: int | None = None,
        total_links: int | None = None,
    ) -> None:
        prefix = self._format_prefix("QUALITY", link_index, total_links)
        parts: list[str] = []
        if reason:
            parts.append(reason)
        if text_ratio is not None:
            parts.append(f"ratio texto/HTML={text_ratio:.2f}")
        if has_h1 is not None:
            parts.append(f"H1={'presente' if has_h1 else 'ausente'}")
        if flags:
            parts.append(f"flags={','.join(flags)}")
        suffix = f" ({', '.join(parts)})" if parts else ""
        line = f"{prefix} Veredicto: {verdict.upper()}{suffix} para {url}"
        structured = {
            "timestamp": datetime.now(UTC).isoformat(),
            "run_id": self.run_id,
            "stage": "QUALITY",
            "level": "info" if verdict.upper() == "OK" else "warning",
            "url": url,
            "message": line,
            "details": {
                "verdict": verdict,
                "reason": reason,
                "text_ratio": round(text_ratio, 3) if text_ratio is not None else None,
                "boilerplate_ratio": (
                    round(boilerplate_ratio, 3) if boilerplate_ratio is not None else None
                ),
                "has_h1": has_h1,
                "flags": flags or [],
            },
        }
        self._write_atomic(line, structured)
        normalized = verdict.lower()
        if normalized in ("ok", "suspicious", "failed"):
            self._set_outcome(url, normalized)

    def log_duplicate(
        self,
        url: str,
        canonical_url: str,
        *,
        stage: str = "CONVERT",
        link_index: int | None = None,
        total_links: int | None = None,
    ) -> None:
        prefix = self._format_prefix(stage, link_index, total_links)
        line = f"{prefix} Duplicado: contenido idéntico a {canonical_url} para {url}"
        structured = {
            "timestamp": datetime.now(UTC).isoformat(),
            "run_id": self.run_id,
            "stage": stage.upper(),
            "level": "info",
            "url": url,
            "message": line,
            "details": {"duplicate_of": canonical_url},
        }
        self._write_atomic(line, structured)
        self._set_outcome(url, "duplicate")

    def log_export(
        self,
        url: str,
        dest: str,
        *,
        link_index: int | None = None,
        total_links: int | None = None,
    ) -> None:
        prefix = self._format_prefix("EXPORT", link_index, total_links)
        line = f"{prefix} Exportado exitosamente a: {dest} para {url}"
        structured = {
            "timestamp": datetime.now(UTC).isoformat(),
            "run_id": self.run_id,
            "stage": "EXPORT",
            "level": "info",
            "url": url,
            "message": line,
            "details": {"destination": dest},
        }
        self._write_atomic(line, structured)

    def log_skip(
        self,
        url: str,
        reason: str = "HTTP 304 Not Modified / sin cambios",
        *,
        stage: str = "FETCH",
        link_index: int | None = None,
        total_links: int | None = None,
    ) -> None:
        prefix = self._format_prefix(stage, link_index, total_links)
        line = f"{prefix} Omitido: {reason} para {url}"
        structured = {
            "timestamp": datetime.now(UTC).isoformat(),
            "run_id": self.run_id,
            "stage": stage.upper(),
            "level": "info",
            "url": url,
            "message": line,
            "details": {"reason": reason},
        }
        self._write_atomic(line, structured)
        self._processed += 1
        self._skipped += 1
        self._set_outcome(url, "skipped")

    # -----------------------------------------------------------------------
    # Failure diagnostics block [FALLO]
    # -----------------------------------------------------------------------

    def log_failure(
        self,
        url: str,
        stage: str,
        diagnostic: FailureDiagnostic,
        *,
        link_index: int | None = None,
        total_links: int | None = None,
    ) -> None:
        self._processed += 1
        self._failed += 1
        self._failures.append(diagnostic)
        self._set_outcome(url, "failed")

        now_str = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        tot = total_links if total_links is not None else self._total_links
        link_part = f" [link {link_index}/{tot}]" if link_index is not None and tot > 0 else ""

        banner = "=" * 80
        block = [
            banner,
            f"{now_str} [{self.run_id}]{link_part} [FALLO] URL: {url} | Etapa: {stage.upper()}",
            f"  Diagnóstico: {diagnostic.friendly_message}",
            f"  Causa raíz:  {diagnostic.root_cause}",
            f"  Acción:      {diagnostic.action_taken}",
        ]
        if diagnostic.suggested_fix:
            block.append(f"  Sugerencia:  {diagnostic.suggested_fix}")
        if diagnostic.clean_trace:
            block.append(f"  Traza:       {diagnostic.clean_trace}")
        block.append(banner)

        structured = {
            "timestamp": datetime.now(UTC).isoformat(),
            "run_id": self.run_id,
            "stage": stage.upper(),
            "level": "error",
            "url": url,
            "message": f"[{stage.upper()}] {url} -> {diagnostic.friendly_message}",
            "details": diagnostic.to_dict(),
        }
        self._write_atomic("\n".join(block), structured)

    # -----------------------------------------------------------------------
    # Final summary block [RESUMEN FINAL]
    # -----------------------------------------------------------------------

    def log_summary(self, diagnostics: RunDiagnostics | None = None) -> RunDiagnostics:
        if diagnostics is None:
            now = datetime.now(UTC)
            duration = max(0.0, (now - self._start_time).total_seconds())
            counts = self._outcome_counts()
            diagnostics = RunDiagnostics(
                run_id=self.run_id,
                total_links=self._total_links or counts["processed"],
                processed=counts["processed"],
                succeeded=counts["succeeded"],
                suspicious=counts["suspicious"],
                skipped=counts["skipped"],
                duplicates=counts["duplicates"],
                failed=counts["failed"],
                duration_seconds=duration,
                failures=list(self._failures),
            )

        banner = "=" * 80
        sep = "-" * 80
        lines = [
            banner,
            f"[RESUMEN FINAL] Run: {diagnostics.run_id} | Tiempo total: {diagnostics.duration_seconds:.2f}s",
            f"  Total de enlaces: {diagnostics.total_links}",
            f"  Procesados:       {diagnostics.processed}",
            f"  Exitosos:         {diagnostics.succeeded}",
            f"  Sospechosos:      {diagnostics.suspicious}",
            f"  Omitidos (304):   {diagnostics.skipped}",
            f"  Duplicados:       {diagnostics.duplicates}",
            f"  Fallidos:         {diagnostics.failed}",
        ]

        if diagnostics.failures:
            lines.append(sep)
            lines.append("Detalle de fallos:")
            for idx, f in enumerate(diagnostics.failures, start=1):
                lines.append(f"  {idx}. [{f.stage}] {f.url}")
                lines.append(f"     Motivo: {f.friendly_message}")
                lines.append(f"     Causa:  {f.root_cause}")

        lines.append(banner)
        self._write_atomic("\n".join(lines))
        return diagnostics

    def get_diagnostics(self) -> RunDiagnostics:
        now = datetime.now(UTC)
        duration = max(0.0, (now - self._start_time).total_seconds())
        counts = self._outcome_counts()
        return RunDiagnostics(
            run_id=self.run_id,
            total_links=self._total_links or counts["processed"],
            processed=counts["processed"],
            succeeded=counts["succeeded"],
            suspicious=counts["suspicious"],
            skipped=counts["skipped"],
            duplicates=counts["duplicates"],
            failed=counts["failed"],
            duration_seconds=duration,
            failures=list(self._failures),
        )

    def read_log(self) -> str:
        """Read the current log file contents."""
        if not self.log_path.exists():
            return ""
        return self.log_path.read_text(encoding="utf-8")


# ---------------------------------------------------------------------------
# Global Registry of active RunLoggers (for worker lookup by run_id)
# ---------------------------------------------------------------------------

_ACTIVE_LOGGERS: dict[str, RunLogger] = {}


def get_or_create_run_logger(
    run_id: str,
    log_path: Path | str | None = None,
) -> RunLogger:
    """Retrieve an existing RunLogger for run_id or create a new one."""
    if run_id in _ACTIVE_LOGGERS:
        existing = _ACTIVE_LOGGERS[run_id]
        if log_path is not None and existing.log_path != Path(log_path):
            existing.log_path = Path(log_path)
            existing.log_path.parent.mkdir(parents=True, exist_ok=True)
        return existing
    logger = RunLogger(run_id, log_path=log_path)
    _ACTIVE_LOGGERS[run_id] = logger
    return logger


def find_run_logger(run_id: str) -> RunLogger | None:
    return _ACTIVE_LOGGERS.get(run_id)


def read_structured_log(
    log_path: Path | str,
    *,
    stage: str | None = None,
    level: str | None = None,
    query: str | None = None,
    limit: int = 50,
    after: int | None = None,
) -> tuple[list[dict[str, Any]], int | None]:
    """Read and filter structured JSON log entries from an ndjson log file."""
    import json as _json

    p = Path(log_path)
    ndjson_path = p.with_suffix(".ndjson") if p.suffix != ".ndjson" else p
    if not ndjson_path.exists():
        return [], None
    entries: list[dict[str, Any]] = []
    last_idx: int | None = None
    with open(ndjson_path, encoding="utf-8") as f:
        for idx, line in enumerate(f):
            if after is not None and idx <= after:
                continue
            stripped = line.strip()
            if not stripped:
                continue
            try:
                data = _json.loads(stripped)
            except Exception:
                continue

            if stage and str(data.get("stage", "")).upper() != stage.upper():
                continue
            if level and str(data.get("level", "")).lower() != level.lower():
                continue
            if query:
                q_lower = query.lower()
                url_val = str(data.get("url") or "").lower()
                msg_val = str(data.get("message") or "").lower()
                if q_lower not in url_val and q_lower not in msg_val:
                    continue

            data["_cursor"] = idx
            entries.append(data)
            last_idx = idx
            if len(entries) >= limit:
                return entries, last_idx

    return entries, None


def build_run_diagnostics(
    store: Any,
    run_id: str,
    log_path: Path | str | None = None,
) -> RunDiagnostics:
    """Build or reconstruct RunDiagnostics for a run."""
    logger = find_run_logger(run_id)
    if logger is not None:
        return logger.get_diagnostics()

    run = store.runs.find_by_id(run_id) if hasattr(store, "runs") else None
    if run is None:
        return RunDiagnostics(run_id=run_id)

    pages = list(store.pages.list_for_run(run_id)) if hasattr(store, "pages") else []
    total_links = len(pages)
    succeeded = 0
    suspicious = 0
    skipped = 0
    duplicates = 0
    failed = 0
    failures: list[FailureDiagnostic] = []
    quality_by_page: dict[str, Any] = {}
    if hasattr(store, "quality"):
        with contextlib.suppress(Exception):
            quality_by_page = store.quality.latest_by_page(run_id)

    for p in pages:
        status_val = getattr(p.status, "value", str(p.status))
        if status_val == "duplicate":
            duplicates += 1
            continue
        if status_val == "skipped" or getattr(p, "http_status", None) == 304:
            skipped += 1
            continue
        if status_val == "failed":
            failed += 1
            err_msg = getattr(p, "error", None) or f"HTTP {getattr(p, 'http_status', 'error')}"
            failures.append(
                classify_failure(
                    url=str(p.source_url),
                    stage="FETCH",
                    exc_or_msg=err_msg,
                    http_status=getattr(p, "http_status", None),
                )
            )
            continue
        if getattr(p, "markdown_path", None):
            quality = quality_by_page.get(p.id)
            quality_status = getattr(quality, "status", None)
            if quality_status == "failed":
                failed += 1
                failures.append(
                    classify_failure(
                        url=str(p.source_url),
                        stage="QUALITY",
                        exc_or_msg=getattr(quality, "reason", None) or "Calidad no superada",
                    )
                )
            elif quality_status == "suspicious":
                suspicious += 1
            else:
                succeeded += 1
            continue
        if getattr(p, "error", None):
            failed += 1
            failures.append(
                classify_failure(
                    url=str(p.source_url),
                    stage="FETCH",
                    exc_or_msg=str(p.error),
                    http_status=getattr(p, "http_status", None),
                )
            )

    processed = succeeded + suspicious + skipped + duplicates + failed
    duration = 0.0
    if run.started_at and run.finished_at:
        duration = max(0.0, (run.finished_at - run.started_at).total_seconds())

    return RunDiagnostics(
        run_id=run_id,
        total_links=total_links or processed,
        processed=processed,
        succeeded=succeeded,
        suspicious=suspicious,
        skipped=skipped,
        duplicates=duplicates,
        failed=failed,
        duration_seconds=duration,
        failures=failures,
    )


async def stream_run_log(
    run_id: str,
    log_path: Path | str | None = None,
    store: Any | None = None,
    poll_interval: float = 0.1,
    idle_timeout: float = 30.0,
) -> Any:
    """Async generator yielding chunks of log.txt in real time until run finishes."""
    import asyncio
    import time

    if log_path is None:
        logger = find_run_logger(run_id)
        path = logger.log_path if logger is not None else Path("out/runs") / run_id / "log.txt"
    else:
        path = Path(log_path)

    pos = 0
    start_time = time.monotonic()

    # Wait up to idle_timeout for file to appear
    while not path.exists():
        if time.monotonic() - start_time > idle_timeout:
            return
        await asyncio.sleep(poll_interval)

    while True:
        is_finished = False
        if path.exists():
            with open(path, "rb") as f:
                f.seek(pos)
                chunk = f.read()
                pos = f.tell()
                if chunk:
                    yield chunk
                    start_time = time.monotonic()
                    if b"[RESUMEN FINAL]" in chunk:
                        is_finished = True

        # Check if run finished in store
        if not is_finished and store is not None:
            with contextlib.suppress(Exception):
                run = store.runs.find_by_id(run_id)
                if run is not None and getattr(run.status, "value", str(run.status)) in (
                    "succeeded",
                    "failed",
                    "cancelled",
                ):
                    is_finished = True

        if is_finished:
            # Drain any last byte written before exiting
            if path.exists():
                with open(path, "rb") as f:
                    f.seek(pos)
                    chunk = f.read()
                    if chunk:
                        yield chunk
            break

        if time.monotonic() - start_time > idle_timeout:
            break

        await asyncio.sleep(poll_interval)


__all__ = [
    "FRIENDLY_MESSAGES",
    "FailureDiagnostic",
    "RunDiagnostics",
    "RunLogger",
    "build_run_diagnostics",
    "classify_failure",
    "find_run_logger",
    "get_or_create_run_logger",
    "read_structured_log",
    "stream_run_log",
]
