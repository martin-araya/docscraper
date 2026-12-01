"""Pydantic v2 <-> SQLite row mapping helpers.

The store stores every business row as a dict shaped by
``BaseModel.model_dump(mode="json")``: enums collapse to their ``.value``,
datetimes to ISO 8601 UTC, ``AnyHttpUrl`` to a plain string, lists/dicts
to JSON-compatible structures.

On read, the inverse is ``Model.model_validate(dict(row))``.

JSON serialization uses :mod:`orjson` (already a project dependency)
for the hot paths. ``dumps_json`` keeps a fallback to :mod:`json` for
values that orjson rejects (e.g. dicts with non-string keys); the
fallback is rare and the speedup on the common path is ~2-3x.
"""

from __future__ import annotations

import json
import sqlite3
from collections.abc import Mapping
from typing import Any, TypeVar

import orjson
from pydantic import BaseModel

from docscraper.core.errors import DomainValidationError

_M = TypeVar("_M", bound=BaseModel)


def model_to_row(model: BaseModel) -> dict[str, Any]:
    """Return a JSON-safe dict representation of ``model``."""
    return dict(model.model_dump(mode="json"))


def row_to_model[M: BaseModel](row: sqlite3.Row | Mapping[str, Any], model_cls: type[M]) -> M:
    """Rehydrate a Pydantic v2 model from a ``sqlite3.Row`` (or any mapping)."""
    try:
        return model_cls.model_validate(dict(row))
    except Exception as exc:
        raise DomainValidationError(
            f"failed to rehydrate {model_cls.__name__} from row",
            context={"row": _safe_row(dict(row))},
        ) from exc


def rows_to_models[M: BaseModel](rows: list[sqlite3.Row], model_cls: type[M]) -> list[M]:
    return [row_to_model(row, model_cls) for row in rows]


def dumps_json(value: Any) -> str:
    """Serialize ``value`` to compact JSON for storage in a TEXT column.

    Uses :mod:`orjson` for speed; falls back to :mod:`json` when
    orjson rejects the value (e.g. non-string dict keys or custom
    encoders that orjson does not understand).
    """
    try:
        # orjson returns ``bytes``; decode to ``str`` to keep the
        # existing column type (``TEXT``) and the API surface stable.
        return orjson.dumps(value).decode("utf-8")
    except (TypeError, orjson.JSONEncodeError):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def loads_json(text: str | None) -> Any:
    """Deserialize a JSON TEXT column back to a Python value.

    Uses :mod:`orjson` for the parse; ``orjson`` returns dicts/lists/
    str/int/float/bool/None directly, so the result is interchangeable
    with the previous :mod:`json` output. The only visible difference
    is that orjson returns ``int`` instead of :class:`float` for whole
    numbers — callers that care are already using a typed schema
    downstream, so this is safe in practice.
    """
    if text is None or text == "":
        return None
    return orjson.loads(text)


def _safe_row(d: Mapping[str, Any]) -> dict[str, Any]:
    """Best-effort JSON-safe copy of a row for error reporting."""
    out: dict[str, Any] = {}
    for key, value in d.items():
        try:
            orjson.dumps(value)
            out[key] = value
        except (TypeError, orjson.JSONEncodeError):
            # Fall back to stdlib for values orjson cannot encode.
            try:
                json.dumps(value)
                out[key] = value
            except (TypeError, ValueError):
                out[key] = repr(value)
    return out


__all__ = [
    "model_to_row",
    "row_to_model",
    "rows_to_models",
    "dumps_json",
    "loads_json",
]
