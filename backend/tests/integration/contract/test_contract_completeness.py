"""Contract completeness test (Fase 45).

Verifies that ``docs/frontend-contract.md`` covers every non-infra
route in the live app (via :func:`introspect_routes`) and that the
doc is regenerable (its heading + structure is intact).
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from docscraper.api import create_app
from docscraper.api.introspect import introspect_routes
from docscraper.core.config import load_settings
from tests.scripts.render_frontend_contract import SCREENS, Screen

# Paths that are infrastructure and need not be listed in the
# frontend screen catalog (they're documented in §2 of the doc).
_INFRA_PATHS: frozenset[str] = frozenset(
    {"/health", "/ready", "/docs", "/openapi.json", "/favicon.ico"}
)


def _screen_template(s: Screen) -> str:
    """Return the path with ``{param}`` placeholders intact (regex-friendly)."""
    return s.path


def _escape_for_regex(text: str) -> str:
    return re.escape(text)


def test_all_non_infra_routes_have_a_screen() -> None:
    """Every protected route must appear in the SCREENS catalog."""
    settings = load_settings()
    app = create_app(settings)
    inventory = introspect_routes(app)
    screens_by_path: dict[str, list[Screen]] = {}
    for s in SCREENS:
        screens_by_path.setdefault(s.path, []).append(s)
    missing: list[tuple[str, str]] = []
    for entry in inventory:
        if entry["path"] in _INFRA_PATHS:
            continue
        if entry["is_infra"]:
            continue
        # Find a screen whose path matches (with literal segments).
        path = entry["path"]
        candidates = screens_by_path.get(path) or screens_by_path.get(_normalize_path(path))
        if not candidates:
            # Robyn may register ``/v1/runs/:id`` while the doc uses
            # ``/v1/runs/{id}``; the catalog allows {param} so check
            # a normalized form.
            if not _has_match(path):
                missing.append((entry["method"], path))
    assert not missing, (
        "The contract doc SCREENS catalog is missing routes that exist in "
        f"the live app: {missing!r}. Add them to render_frontend_contract.py "
        "and re-run `just contract`."
    )


def _normalize_path(path: str) -> str:
    """Convert ``:id`` style to ``{id}`` for catalog comparison."""
    return re.sub(r":([a-zA-Z_][a-zA-Z0-9_]*)", r"{\1}", path)


def _has_match(route_path: str) -> bool:
    norm = _normalize_path(route_path)
    for s in SCREENS:
        if s.path == norm:
            return True
    return False


def test_doc_has_required_sections() -> None:
    repo = Path(__file__).resolve().parent.parent.parent.parent
    doc = (repo / "docs" / "frontend-contract.md").read_text(encoding="utf-8")
    for heading in (
        "## 1. Resumen ejecutivo",
        "## 2. Entornos y URLs",
        "## 3. Variables de entorno del cliente",
        "## 4. Autenticación",
        "## 5. Convenciones del API",
        "## 6. SSE y descargas en streaming",
        "## 7. Catálogo de pantallas",
        "## 8. Generación de tipos TypeScript",
        "## 9. Anexo: ejemplos curl ejecutables",
    ):
        assert heading in doc, f"missing section {heading!r} in contract doc"


def test_doc_has_curl_examples() -> None:
    repo = Path(__file__).resolve().parent.parent.parent.parent
    doc = (repo / "docs" / "frontend-contract.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```bash\s*\n(.*?)```", doc, flags=re.DOTALL)
    assert len(blocks) >= 10, (
        f"expected >=10 bash examples in the contract doc, found {len(blocks)}"
    )
    for block in blocks:
        # Each block must look like a curl invocation.
        assert "curl" in block, f"bash block is not a curl: {block[:80]!r}"


def test_doc_does_not_mention_next_js_14() -> None:
    """Fase 50 updated the stack target from Next.js 14 to Next.js 16.

    The contract is regenerated from the template; this test is
    the canary that catches a hand-edit or a template regression
    that brings back the old version pin.
    """
    repo = Path(__file__).resolve().parent.parent.parent.parent
    doc = (repo / "docs" / "frontend-contract.md").read_text(encoding="utf-8")
    assert "Next.js 14" not in doc, (
        "docs/frontend-contract.md still mentions 'Next.js 14'; "
        "Fase 50 targets Next.js 16 — update the banner in "
        "tests/scripts/render_frontend_contract.py and regenerate "
        "with `just contract`."
    )


def test_screens_table_includes_critical_endpoints() -> None:
    """Spot-check a handful of endpoints that must never disappear from the doc."""
    must_have: dict[str, str] = {
        "POST /v1/runs": "POST",
        "GET /v1/runs/{run_id}/events": "GET",
        "GET /v1/meta/services": "GET",
        "POST /v1/auth/stream-token": "POST",
        "GET /v1/errors": "GET",
        "POST /v1/errors/{error_id}/promote-fixture": "POST",
        "GET /v1/audit/sitemap/{tech}/{version}": "GET",
        "POST /v1/audit/scan": "POST",
        "POST /v1/export/notion": "POST",
        "GET /v1/export/notion/{run_id}/events": "GET",
        "GET /v1/corpus/{tech}/{version}": "GET",
        "GET /v1/diff": "GET",
        "GET /v1/quality/{run_id}": "GET",
    }
    by_key = {(s.method, _normalize_path(s.path)): s for s in SCREENS}
    for label, method in must_have.items():
        path = label.split(" ", 1)[1]
        assert (method, path) in by_key, f"screen catalog missing critical endpoint {label!r}"
