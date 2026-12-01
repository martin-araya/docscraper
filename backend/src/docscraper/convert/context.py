"""Runtime context for :func:`docscraper.convert.convert`."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class ConvertContext(BaseModel):
    """Configuration carried through a single conversion call.

    The context is intentionally small so the same object can flow
    through the worker, the API, and the CLI. Future knobs (custom
    code-fence style, code-language extra whitelist, etc.) go here.
    """

    model_config = ConfigDict(extra="forbid")

    source_url: str | None = Field(default=None, description="Diagnostic only.")
    default_language: str | None = Field(
        default=None,
        description="Fallback language for <pre><code> with no class hint.",
    )
    keep_data_urls: bool = Field(
        default=True,
        description="If False, <img src='data:...'> is replaced with an alt placeholder.",
    )
    footnote_strategy: Literal["gfm"] = Field(
        default="gfm",
        description="Only GFM-style footnotes are emitted in Phase 10.",
    )
    tables_as_mermaid: bool = Field(
        default=False,
        description="If True, HTML tables are converted to Mermaid diagrams in markdown.",
    )
