"""Single-pass HTML → Markdown converter over selectolax lexbor (Phase 10).

The public entry point is :func:`convert`. The internal walker dispatches
on tag name to a small table of emitters defined in
:mod:`docscraper.convert.emitters`. The state machine is implemented in
:mod:`docscraper.convert.state`.
"""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field
from typing import Any

from docscraper.convert.context import ConvertContext
from docscraper.convert.errors import ConvertError
from docscraper.convert.state import ConvertState


@dataclass
class ConvertStats:
    """Counters and helper maps produced by a single conversion."""

    code_blocks: int = 0
    code_blocks_unfenced: int = 0
    tables: int = 0
    images: int = 0
    footnotes: int = 0
    anchors: int = 0
    anchor_map: dict[str, str] = field(default_factory=dict)

    @property
    def unfenced_ratio(self) -> float:
        return self.code_blocks_unfenced / self.code_blocks if self.code_blocks else 0.0

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["unfenced_ratio"] = self.unfenced_ratio
        return d


@dataclass
class ConvertResult:
    """The output of :func:`convert`."""

    markdown: str
    stats: ConvertStats
    backend: str = "python"


_LANG_FROM_DATA_LANG = re.compile(
    r"data-(?:language|highlight-language)=[\"']([^\"']+)[\"']",
    re.IGNORECASE,
)


def convert(html: str, *, ctx: ConvertContext | None = None) -> ConvertResult:
    """Convert ``html`` to Markdown in a single pass over the lexbor tree.

    ``ctx`` is optional; defaults are safe for most documentation pages.
    The function is sync and side-effect free: it does not touch the
    filesystem, the network, or any global state.
    """
    from selectolax.lexbor import LexborHTMLParser

    if html is None:
        raise ConvertError("html must be a string, got None")
    effective_ctx = ctx or ConvertContext()
    state = ConvertState(effective_ctx)
    try:
        parser = LexborHTMLParser(html)
    except Exception as exc:  # pragma: no cover - very defensive
        raise ConvertError(f"failed to parse HTML: {exc}") from exc
    try:
        from docscraper.convert.walker import walk

        walk(parser.root, state)
    except ConvertError:
        raise
    except Exception as exc:  # pragma: no cover - defensive
        raise ConvertError(f"conversion failed: {exc}") from exc
    md = state.flush()
    stats = ConvertStats(
        code_blocks=state.code_blocks,
        code_blocks_unfenced=state.code_blocks_unfenced,
        tables=state.tables,
        images=state.images,
        footnotes=state.footnotes,
        anchors=state.anchors,
        anchor_map=dict(state.anchor_map),
    )
    return ConvertResult(markdown=md, stats=stats)


__all__ = ["convert", "ConvertResult", "ConvertStats"]
