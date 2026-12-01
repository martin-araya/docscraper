"""HTML to Markdown conversion (Phase 10 + Phase 30 backend dispatch).

The public entry point is :func:`convert`. Two backends are supported:

* **Python** (Phase 10) — the original state machine on top of
  ``selectolax.lexbor``. Always available; the source of truth.
* **Rust** (Phase 30) — the ``docscraper_html2md`` wheel built on
  ``html5ever`` + a 1:1 state machine port. Opt-in via
  ``Settings.convert_backend = "rust"`` or auto-detected when the
  wheel is installed and the backend is ``"auto"`` (the default).

Selection is centralised in :func:`get_backend` and the dispatch is
a thin wrapper around the chosen backend. The Rust backend is
surrounded by a try/except that falls back to Python on any
exception; the Python output is the contract, the Rust output is
optimised for speed.
"""

from __future__ import annotations

import json
import logging
from typing import Any, Literal

from docscraper.convert.context import ConvertContext
from docscraper.convert.convert import (
    ConvertResult,
    ConvertStats,
)
from docscraper.convert.convert import (
    convert as _convert_python,
)
from docscraper.convert.errors import ConvertError
from docscraper.convert.io import DEFAULT_MMAP_THRESHOLD_BYTES, read_html

logger = logging.getLogger(__name__)

BackendName = Literal["auto", "python", "rust"]

__all__ = [
    "convert",
    "get_backend",
    "ConvertContext",
    "ConvertResult",
    "ConvertStats",
    "ConvertError",
    "read_html",
    "DEFAULT_MMAP_THRESHOLD_BYTES",
    "BackendName",
]


# ``get_backend`` is the single source of truth for which backend is
# active. It caches the resolved name in a module-level variable so
# the first import of ``docscraper_html2md`` (which can be slow) only
# happens once.
_active_backend: str | None = None
_rust_import_attempted: bool = False
_rust_import_error: BaseException | None = None


def get_backend() -> str:
    """Return the active backend name (``"python"`` or ``"rust"``).

    The decision honours the ``Settings.convert_backend`` field
    (``"auto" | "python" | "rust"``). ``"auto"`` (the default) prefers
    Rust when the ``docscraper_html2md`` wheel is importable, falling
    back to Python otherwise. The result is cached for the process
    lifetime.
    """
    global _active_backend, _rust_import_attempted, _rust_import_error
    if _active_backend is not None:
        return _active_backend

    from docscraper.core.config import load_settings

    settings = load_settings()
    requested = getattr(settings, "convert_backend", "auto")
    if requested == "python":
        _active_backend = "python"
        return _active_backend
    if requested == "rust":
        if _try_import_rust() is None:
            raise RuntimeError(
                "convert_backend='rust' but docscraper_html2md is not installed; "
                "install the optional dependency with `uv sync --extra rust`."
            )
        _active_backend = "rust"
        return _active_backend

    # auto
    _active_backend = "python" if _try_import_rust() is None else "rust"
    return _active_backend


def _try_import_rust() -> Any | None:
    """Attempt to import the Rust wheel. Return the module or None.

    Cached: the first import is the only one that hits the disk; the
    error (if any) is preserved and re-raised only on a forced re-import
    via :func:`reset_backend_cache`.
    """
    global _rust_import_attempted, _rust_import_error
    if not _rust_import_attempted:
        try:
            import docscraper_html2md

            _rust_import_attempted = True
            _rust_import_error = None
            return docscraper_html2md
        except ImportError as exc:
            _rust_import_attempted = True
            _rust_import_error = exc
            return None
    if _rust_import_error is not None:
        return None
    import docscraper_html2md

    return docscraper_html2md


def reset_backend_cache() -> None:
    """Forget the cached backend choice. Test helper."""
    global _active_backend, _rust_import_attempted, _rust_import_error
    _active_backend = None
    _rust_import_attempted = False
    _rust_import_error = None


def _convert_via_rust(html: str, ctx: ConvertContext | None) -> ConvertResult:
    """Dispatch to the Rust wheel; the wrapper exposes the same
    ``ConvertResult`` shape as the Python backend so callers don't care
    which one ran."""
    module = _try_import_rust()
    if module is None:  # pragma: no cover - guarded by get_backend
        raise RuntimeError("docscraper_html2md is not installed")

    ctx_payload: dict[str, Any] = {}
    if ctx is not None:
        if ctx.source_url is not None:
            ctx_payload["source_url"] = str(ctx.source_url)
        if ctx.default_language is not None:
            ctx_payload["default_language"] = ctx.default_language
    ctx_json = json.dumps(ctx_payload) if ctx_payload else None

    markdown, stats_json = module.convert_md(html, ctx_json)
    stats_data = json.loads(stats_json)
    stats = ConvertStats(
        code_blocks=stats_data.get("code_blocks", 0),
        code_blocks_unfenced=stats_data.get("code_blocks_unfenced", 0),
        tables=stats_data.get("tables", 0),
        images=stats_data.get("images", 0),
        footnotes=stats_data.get("footnotes", 0),
        anchors=stats_data.get("anchors", 0),
        anchor_map=stats_data.get("anchor_map", {}),
    )
    return ConvertResult(markdown=markdown, stats=stats, backend="rust")


def convert(html: str, *, ctx: ConvertContext | None = None) -> ConvertResult:
    """Convert ``html`` to Markdown using the active backend.

    The dispatch falls back to the Python backend if the Rust backend
    raises — keeping the Python output as the contract.
    """
    backend = get_backend()
    if backend == "rust":
        try:
            return _convert_via_rust(html, ctx)
        except Exception as exc:  # pragma: no cover - defensive
            logger.warning("rust convert failed (%s); falling back to python", exc, exc_info=False)
            return _convert_python(html, ctx=ctx)
    return _convert_python(html, ctx=ctx)
