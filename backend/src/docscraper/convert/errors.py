"""Errors raised by the conversion subsystem (Phase 10)."""

from __future__ import annotations

from typing import Any

from docscraper.core.errors import DocscraperError


class ConvertError(DocscraperError):
    """Raised when the converter cannot produce a usable Markdown output."""

    def __init__(self, message: str = "", *, context: dict[str, Any] | None = None) -> None:
        super().__init__(message, context=context)


__all__ = ["ConvertError"]
