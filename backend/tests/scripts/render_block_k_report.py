"""Render ``docs/block-k-report.md`` from a pytest JUnit XML (Fase 46).

Parses the JUnit XML produced by the Bloque K verification suite,
groups results by category, classifies them by severity (the suite
uses the ``block_k_critical`` and ``block_k_major`` markers), and
writes a Markdown report that satisfies the ROADMAP.md acceptance
criterion: *"sin hallazgos críticos abiertos"*.

Usage::

    # End-to-end via just:
    just block-k-check

    # Manual regeneration from an existing JUnit XML:
    python tests/scripts/render_block_k_report.py \
        --from-junit docs/.block-k-report.xml

The script exits **0** when the report has no critical findings
(and writes ``docs/block-k-report.md``), **1** otherwise. Critical
findings are tests marked with ``block_k_critical`` that failed.
Major findings are tests marked with ``block_k_major`` that failed.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parent.parent.parent
DEFAULT_OUTPUT = REPO / "docs" / "block-k-report.md"
DEFAULT_JUNIT = REPO / "docs" / ".block-k-report.xml"


@dataclass
class Finding:
    severity: str  # "critical" | "major" | "minor"
    title: str
    detail: str


@dataclass
class CheckResult:
    name: str
    classname: str
    severity: str  # "critical" | "major" | "minor"
    outcome: str  # "passed" | "failed" | "skipped" | "error"


@dataclass
class SuiteResult:
    checks: list[CheckResult] = field(default_factory=list)

    @property
    def passed(self) -> int:
        return sum(1 for c in self.checks if c.outcome == "passed")

    @property
    def failed(self) -> int:
        return sum(1 for c in self.checks if c.outcome in ("failed", "error"))

    @property
    def skipped(self) -> int:
        return sum(1 for c in self.checks if c.outcome == "skipped")

    def findings(self) -> list[Finding]:
        out: list[Finding] = []
        for c in self.checks:
            if c.outcome == "passed":
                continue
            severity = c.severity if c.outcome in ("failed", "error") else "minor"
            if c.outcome == "skipped":
                severity = "minor"
            out.append(
                Finding(
                    severity=severity,
                    title=f"{c.classname}.{c.name}" if c.classname else c.name,
                    detail=c.outcome,
                )
            )
        return out


#: Static mapping of test name (without parametrize id) → severity.
#: Pytest markers don't survive into JUnit XML, so the report
#: script uses this map as the source of truth for severity. The
#: ``@pytest.mark.block_k_critical`` / ``@pytest.mark.block_k_major``
#: markers on each test MUST stay in sync with this table.
_SEVERITY_BY_TEST: dict[str, str] = {
    # test_cors — every CORS leak is critical.
    "test_preflight_allowed_origin_returns_204": "critical",
    "test_preflight_disallowed_origin_returns_403_without_cors_headers": "critical",
    "test_actual_request_disallowed_origin_has_no_cors_headers": "critical",
    "test_actual_request_allowed_origin_exposes_acao": "critical",
    "test_health_endpoint_has_no_cors_restrictions": "critical",
    # test_errors_api
    "test_seed_error_creates_row": "critical",
    "test_fingerprint_is_stable_across_seeds": "critical",
    "test_sample_is_stored_and_truncated": "critical",
    "test_error_stats_returns_all_categories": "major",
    "test_severity_warning_for_4xx_category": "major",
    # test_hardening
    "test_secret_does_not_leak_to_log": "critical",
    "test_body_limit_returns_413": "critical",
    "test_debug_false_keeps_stack_traces_out": "critical",
    "test_rate_limit_returns_429_with_retry_after": "critical",
    "test_cors_credentials_with_wildcard_is_rejected": "major",
    # test_meta_vs_docker
    "test_compose_api_port_matches_settings_default": "major",
    "test_compose_cors_origins_are_reachable": "major",
    # test_documentation_completeness
    "test_every_inventory_route_is_in_screens": "major",
    "test_every_inventory_route_is_in_openapi": "major",
    "test_every_screen_entry_exists_in_inventory_and_openapi": "major",
    "test_no_orphan_routes_in_openapi": "major",
    # test_frontend_contract_parity
    "test_frontend_contract_curl_blocks_still_pass": "critical",
}


def _severity_for(name: str) -> str:
    """Map a pytest test name (without parametrize id) to severity."""
    base = name.split("[", 1)[0] if name else name
    return _SEVERITY_BY_TEST.get(base, "minor")


def _parse_junit(path: Path) -> SuiteResult:
    tree = ET.parse(path)
    root = tree.getroot()
    suite = SuiteResult()
    for testcase in root.iter("testcase"):
        name = testcase.attrib.get("name", "")
        classname = testcase.attrib.get("classname", "")
        severity = _severity_for(name)
        outcome = "passed"
        for child in testcase:
            tag = child.tag
            if tag == "failure":
                outcome = "failed"
            elif tag == "error":
                outcome = "error"
            elif tag == "skipped":
                outcome = "skipped"
        suite.checks.append(
            CheckResult(
                name=name,
                classname=classname,
                severity=severity,
                outcome=outcome,
            )
        )
    return suite


def _group_by_category(suite: SuiteResult) -> dict[str, list[CheckResult]]:
    """Group checks by the test file they live in (test_cors, ...)."""
    out: dict[str, list[CheckResult]] = {}
    for c in suite.checks:
        cat = c.classname.split(".")[-1] if c.classname else "unknown"
        out.setdefault(cat, []).append(c)
    return out


def _git_commit() -> str:
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"],
            stderr=subprocess.DEVNULL,
            timeout=1.0,
            cwd=str(REPO),
        )
        return out.decode("utf-8", errors="replace").strip() or "unknown"
    except (subprocess.SubprocessError, FileNotFoundError, OSError):
        return "unknown"


def _render_table(rows: list[tuple[str, str, str, str, str]]) -> str:
    """Render a table with columns: Category, Check, Severity, Outcome, Detail."""
    lines = [
        "| Categoría | Check | Severidad | Resultado | Detalle |",
        "|-----------|-------|-----------|-----------|---------|",
    ]
    for cat, name, severity, outcome, detail in rows:
        lines.append(f"| {cat} | `{name}` | {severity} | {outcome} | {detail} |")
    return "\n".join(lines)


def build_report(suite: SuiteResult, *, output: Path) -> tuple[str, bool]:
    """Build the Markdown report and return ``(markdown, pass_ok)``."""
    findings = suite.findings()
    critical = [f for f in findings if f.severity == "critical"]
    major = [f for f in findings if f.severity == "major"]
    minor = [f for f in findings if f.severity == "minor"]
    pass_ok = not critical

    groups = _group_by_category(suite)
    table_rows: list[tuple[str, str, str, str, str]] = []
    for cat in sorted(groups):
        for c in groups[cat]:
            detail = ""
            if c.outcome != "passed":
                detail = "falló" if c.outcome in ("failed", "error") else "skipped"
            table_rows.append((cat, c.name, c.severity, c.outcome, detail))

    status_emoji = "✅" if pass_ok else "❌"
    status_text = "PASS" if pass_ok else "FAIL"

    lines: list[str] = []
    lines.append("# Reporte de cierre del Bloque K")
    lines.append("")
    lines.append(
        f"> Generado por el subagente verificador en Fase 46. "
        f"Commit `{_git_commit()}` · {datetime.now(UTC).isoformat(timespec='seconds')}"
    )
    lines.append("")
    lines.append(f"## Estado: {status_emoji} {status_text}")
    lines.append("")
    lines.append("- **Criterio de aceptación (ROADMAP.md):** *sin hallazgos críticos abiertos*")
    lines.append(
        f"- **Total checks:** {len(suite.checks)} "
        f"(pass: {suite.passed}, fail: {suite.failed}, skipped: {suite.skipped})"
    )
    lines.append(
        f"- **Hallazgos críticos:** {len(critical)} · "
        f"**mayores:** {len(major)} · **menores:** {len(minor)}"
    )
    lines.append("")

    lines.append("## Tabla de checks por categoría")
    lines.append("")
    lines.append(_render_table(table_rows))
    lines.append("")

    lines.append("## Hallazgos críticos")
    lines.append("")
    if not critical:
        lines.append("_Ninguno._ ✅")
    else:
        for f in critical:
            lines.append(f"- ❌ **{f.title}** — {f.detail}")
    lines.append("")

    lines.append("## Hallazgos mayores")
    lines.append("")
    if not major:
        lines.append("_Ninguno._")
    else:
        for f in major:
            lines.append(f"- ⚠️  **{f.title}** — {f.detail}")
    lines.append("")

    lines.append("## Hallazgos menores")
    lines.append("")
    if not minor:
        lines.append("_Ninguno._")
    else:
        for f in minor:
            lines.append(f"- · {f.title} — {f.detail}")
    lines.append("")

    lines.append("## Apéndice: cómo reproducir")
    lines.append("")
    lines.append("```bash")
    lines.append("# Regenera el reporte desde el JUnit XML:")
    lines.append("python tests/scripts/render_block_k_report.py \\")
    lines.append("    --from-junit docs/.block-k-report.xml")
    lines.append("")
    lines.append("# O end-to-end (corre la suite + render):")
    lines.append("just block-k-check")
    lines.append("```")
    lines.append("")

    lines.append("## Caveats")
    lines.append("")
    lines.append(
        "- El reporte se regenera desde la salida de pytest; editar a mano se sobrescribe en el próximo `just block-k-check`."
    )
    lines.append(
        '- El "subagente verificador" del enunciado se interpreta como una suite automatizada reproducible (este reporte es la salida). Un subagente LLM puede complementar leyendo este archivo y emitiendo un veredicto cualitativo, pero la fuente de verdad es la suite.'
    )
    lines.append(
        "- El endpoint `/v1/_dev/*` solo se monta con el triple guard (`DOCSCRAPER_BLOCK_K_SEED=1` + `debug=True` + `api_host` loopback); está documentado y excluido del inventario de frontend."
    )
    lines.append("")

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return "\n".join(lines) + "\n", pass_ok


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--from-junit",
        type=Path,
        default=DEFAULT_JUNIT,
        help="Path to the JUnit XML produced by the block-k suite.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Path of the Markdown report to write.",
    )
    args = parser.parse_args()

    if not args.from_junit.exists():
        print(
            f"missing JUnit XML at {args.from_junit}; run `just block-k-check`",
            file=sys.stderr,
        )
        return 1
    suite = _parse_junit(args.from_junit)
    _, pass_ok = build_report(suite, output=args.output)
    crit_n = sum(
        1 for c in suite.checks if c.outcome in ("failed", "error") and c.severity == "critical"
    )
    print(
        f"wrote {args.output} ({suite.passed} pass, {suite.failed} fail, "
        f"{suite.skipped} skipped; {crit_n} critical findings)"
    )
    return 0 if pass_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
