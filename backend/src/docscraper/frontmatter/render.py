"""Render the frontmatter to a YAML block and prepend it to Markdown (Phase 11)."""

from __future__ import annotations

from typing import Any

import yaml

from docscraper.frontmatter.model import Frontmatter


def _to_yamlable(obj: Any) -> Any:
    """Recursively convert Pydantic / dataclass objects to plain Python types
    that ``yaml.safe_dump`` understands. ``datetime`` is left to PyYAML
    which emits ``isoformat()`` for it.
    """
    if obj is None or isinstance(obj, (str, int, float, bool)):
        return obj
    if isinstance(obj, dict):
        return {str(k): _to_yamlable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_to_yamlable(v) for v in obj]
    if hasattr(obj, "isoformat"):
        return obj
    if hasattr(obj, "model_dump"):
        return _to_yamlable(obj.model_dump(mode="json"))
    if hasattr(obj, "__dict__"):
        return _to_yamlable(vars(obj))
    return str(obj)


def render_frontmatter(fm: Frontmatter) -> str:
    """Render the frontmatter as ``---\\n{yaml}\\n---\\n``.

    PyYAML is configured with ``default_flow_style=False`` (block style),
    ``sort_keys=False`` (preserve declaration order) and
    ``allow_unicode=True`` so non-ASCII content round-trips losslessly.
    """
    payload: dict[str, Any] = fm.model_dump(mode="json", exclude={"extra"})
    if fm.extra:
        payload.update(fm.extra)
    payload = _to_yamlable(payload)
    body = yaml.safe_dump(
        payload,
        sort_keys=False,
        allow_unicode=True,
        default_flow_style=False,
    ).rstrip()
    return f"---\n{body}\n---\n"


def prepend(markdown: str, fm: Frontmatter) -> str:
    """Prepend a rendered frontmatter block to a Markdown body.

    The result is the canonical form written to disk: frontmatter
    block, one blank line, then the markdown body. Leading blank lines
    in the body are trimmed to keep the format stable.
    """
    body = markdown.lstrip("\n")
    if not body:
        body = ""
    block = render_frontmatter(fm)
    if not body:
        return block.rstrip("\n") + "\n"
    return f"{block}\n{body}"


def prepend_convert_result(result, fm: Frontmatter) -> str:  # type: ignore[no-untyped-def]
    """Convenience wrapper that accepts a :class:`ConvertResult` directly."""
    return prepend(result.markdown, fm)


__all__ = ["render_frontmatter", "prepend", "prepend_convert_result"]
