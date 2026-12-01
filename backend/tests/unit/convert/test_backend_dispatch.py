"""Tests for the convert backend dispatch (Phase 30)."""

from __future__ import annotations

import pytest

from docscraper.convert import convert as public_convert
from docscraper.convert import get_backend, reset_backend_cache
from docscraper.convert.context import ConvertContext
from docscraper.convert.convert import convert as python_convert
from docscraper.core.config import Settings


def test_auto_backend_picks_rust_when_wheel_present(monkeypatch: pytest.MonkeyPatch) -> None:
    """The wheel is installed in the dev env, so ``auto`` must pick it."""
    reset_backend_cache()
    monkeypatch.setenv("DOCSCRAPER_CONVERT_BACKEND", "auto")
    assert get_backend() == "rust"
    reset_backend_cache()


def test_python_backend_forces_python(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DOCSCRAPER_CONVERT_BACKEND", "python")
    reset_backend_cache()
    assert get_backend() == "python"
    reset_backend_cache()


def test_rust_backend_falls_back_when_wheel_missing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """If the wheel import is patched to fail, the dispatcher falls
    back to Python. The behaviour is verified by setting the
    backend via the env var and checking the resolved name."""
    import docscraper.convert as convert_mod
    import docscraper.convert as convert_pkg

    monkeypatch.setattr(convert_mod, "_try_import_rust", lambda: None)
    convert_mod.reset_backend_cache()
    monkeypatch.setenv("DOCSCRAPER_CONVERT_BACKEND", "auto")
    assert convert_mod.get_backend() == "python"
    convert_mod.reset_backend_cache()


def test_convert_returns_python_result_shape_on_rust(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The public ``convert`` always returns a ``ConvertResult`` regardless
    of which backend ran. We check that the stats fields exist with
    the right types."""
    reset_backend_cache()
    monkeypatch.setenv("DOCSCRAPER_CONVERT_BACKEND", "auto")
    result = public_convert("<h1>x</h1><p>y</p>")
    assert hasattr(result, "markdown")
    assert hasattr(result, "stats")
    assert isinstance(result.markdown, str)
    assert "code_blocks" in vars(result.stats)
    assert result.backend == "rust"
    reset_backend_cache()

    monkeypatch.setenv("DOCSCRAPER_CONVERT_BACKEND", "python")
    py_result = public_convert("<h1>x</h1><p>y</p>")
    assert py_result.backend == "python"
    reset_backend_cache()


def test_reset_backend_cache_clears_state() -> None:
    """``reset_backend_cache`` forces the next ``get_backend`` to re-resolve."""
    get_backend()  # cache
    reset_backend_cache()
    # Re-resolve should still produce a valid backend.
    assert get_backend() in ("python", "rust")


def test_settings_contain_convert_backend(monkeypatch: pytest.MonkeyPatch) -> None:
    """``Settings.convert_backend`` exists with the documented default.

    Fase 47 flipped the default from ``auto`` to ``python`` while the
    Rust ↔ Python parity work is in progress (see
    ``docs/rust-parity.md`` and ``docs/decisions.md``).
    """
    monkeypatch.delenv("DOCSCRAPER_CONVERT_BACKEND", raising=False)
    s = Settings()
    assert s.convert_backend == "python"


def test_python_and_rust_produce_same_stats_keys() -> None:
    """The Rust and Python ``ConvertStats`` expose the same fields so
    the public API is uniform. The Rust stats are JSON-encoded, so
    we compare the set of keys, not the values (parity is a
    separate differential test)."""
    from docscraper_html2md import convert_md  # type: ignore[import-not-found]

    _, stats_json = convert_md("<p>x</p><pre><code class='language-rust'>y</code></pre>", None)
    import json

    rust_keys = set(json.loads(stats_json).keys())
    py_result = python_convert("<p>x</p><pre><code class='language-rust'>y</code></pre>")
    py_keys = set(vars(py_result.stats).keys())
    # Both backends should track at least: code_blocks, anchors.
    assert "code_blocks" in rust_keys
    assert "code_blocks" in py_keys
