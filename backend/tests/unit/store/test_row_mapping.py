"""Tests for the JSON helpers in :mod:`docscraper.store.row_mapping` (Phase 29 B.1).

orjson differs from stdlib :mod:`json` in two ways that this suite pins down:

* ``dumps`` returns ``bytes``; we decode to ``str`` so the column type
  stays ``TEXT`` and existing callers keep working.
* ``loads`` returns ``int`` for whole numbers, not ``float``. The tests
  assert the orjson behaviour so future refactors catch accidental
  regressions.
"""

from __future__ import annotations

from collections.abc import Mapping

import pytest

from docscraper.store.row_mapping import dumps_json, loads_json


def test_dumps_loads_roundtrip_simple_types() -> None:
    for value in (
        {"a": 1, "b": "two"},
        [1, 2, 3],
        "hello",
        42,
        3.14,
        True,
        None,
        "",
    ):
        assert loads_json(dumps_json(value)) == value


def test_dumps_returns_str_not_bytes() -> None:
    """``dumps_json`` must return ``str`` so the SQLite TEXT column type is preserved."""
    out = dumps_json({"k": "v"})
    assert isinstance(out, str)


def test_dumps_compact_separators() -> None:
    """Compact JSON (no whitespace) keeps the pages table lean."""
    out = dumps_json({"a": 1, "b": 2})
    assert out == '{"a":1,"b":2}'


def test_dumps_handles_non_str_keys_via_fallback() -> None:
    """orjson rejects dicts with non-str keys; the helper must fall back to json."""
    value = {1: "one", 2: "two"}
    out = dumps_json(value)
    assert isinstance(out, str)
    # The stdlib fallback encodes int keys as str keys (Python's default
    # JSON encoder behaviour). We only assert that the fallback does
    # not raise and produces valid JSON that ``loads_json`` can parse.
    parsed = loads_json(out)
    assert parsed == {"1": "one", "2": "two"}


def test_dumps_handles_nested_structure() -> None:
    value = {"context": {"url": "https://x", "status": 200}, "tags": ["a", "b"]}
    out = dumps_json(value)
    assert loads_json(out) == value


def test_loads_returns_int_for_whole_numbers() -> None:
    """orjson returns ``int`` for whole numbers; this is the contract."""
    assert loads_json("42") == 42
    assert isinstance(loads_json("42"), int)
    assert loads_json("3.14") == 3.14
    assert isinstance(loads_json("3.14"), float)


def test_loads_none_and_empty() -> None:
    assert loads_json(None) is None
    assert loads_json("") is None


def test_loads_invalid_json_raises() -> None:
    with pytest.raises(Exception):
        loads_json("not json")


def test_safe_row_includes_only_serializable_values() -> None:
    from docscraper.store.row_mapping import _safe_row

    src: Mapping[str, object] = {"a": 1, "b": "two", "c": object()}
    out = _safe_row(src)
    assert out["a"] == 1
    assert out["b"] == "two"
    # The unserializable value falls back to ``repr`` (a string).
    assert isinstance(out["c"], str)


def test_dumps_and_loads_handle_unicode() -> None:
    value = {"msg": "ñáéíóú 🚀"}
    assert loads_json(dumps_json(value)) == value
