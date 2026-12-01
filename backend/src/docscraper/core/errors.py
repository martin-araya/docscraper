"""Domain error hierarchy for docscraper.

This module is intentionally pure-Python and depends only on the standard
library. It must not import Robyn, httpx, selectolax, playwright, pydantic
or any heavy runtime dependency. The shape of :meth:`DocscraperError.to_problem`
is compatible with the ``application/problem+json`` envelope that Fase 39
will serialize for the HTTP API.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, ClassVar


class DocscraperError(Exception):
    """Root of the docscraper exception hierarchy."""

    code: ClassVar[str] = "internal"
    status: int = 500

    def __init__(
        self,
        message: str = "",
        *,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        super().__init__(message or self.__class__.__name__)
        self.message: str = message or self.__class__.__name__
        self.context: dict[str, Any] = dict(context) if context else {}

    def to_problem(self) -> dict[str, Any]:
        """Return a problem-detail shaped dict (RFC 9457 compatible).

        Fase 39 will add ``type``, ``instance`` and ``request_id`` keys
        when it serializes this for the HTTP API.
        """
        return {
            "title": self.__class__.__name__,
            "status": self.status,
            "detail": self.message,
            "code": self.code,
            "context": dict(self.context),
        }

    def with_context(self, **extra: Any) -> DocscraperError:
        """Return ``self`` with additional context merged in (mutates ``self``)."""
        self.context.update(extra)
        return self


class ConfigError(DocscraperError):
    code = "config"
    status = 500


class DomainValidationError(DocscraperError):
    code = "validation"
    status = 422


class NotFoundError(DocscraperError):
    code = "not_found"
    status = 404


class ConflictError(DocscraperError):
    code = "conflict"
    status = 409


class RateLimitedError(DocscraperError):
    code = "rate_limited"
    status = 429


class NetworkError(DocscraperError):
    code = "network"
    status = 502


class UpstreamError(DocscraperError):
    code = "upstream"
    status = 502


class TimeoutError(DocscraperError):
    code = "timeout"
    status = 504


# Convenience alias for the public name used in adapters/workers.
UpstreamTimeoutError = TimeoutError


class RobotsBlocked(DocscraperError):
    code = "robots"
    status = 403


class RenderError(DocscraperError):
    code = "render"
    status = 502


class ExtractError(DocscraperError):
    code = "extract"
    status = 500


class ConvertError(DocscraperError):
    code = "convert"
    status = 500


class QualityError(DocscraperError):
    code = "quality"
    status = 500


class LinkError(DocscraperError):
    code = "link"
    status = 500


class NotionError(DocscraperError):
    code = "notion"
    status = 502


class InternalError(DocscraperError):
    code = "internal"
    status = 500


class NotImplementedDocscraper(DocscraperError):
    code = "not_implemented"
    status = 501


__all__ = [
    "DocscraperError",
    "ConfigError",
    "DomainValidationError",
    "NotFoundError",
    "ConflictError",
    "RateLimitedError",
    "NetworkError",
    "UpstreamError",
    "TimeoutError",
    "UpstreamTimeoutError",
    "RobotsBlocked",
    "RenderError",
    "ExtractError",
    "ConvertError",
    "QualityError",
    "LinkError",
    "NotionError",
    "InternalError",
    "NotImplementedDocscraper",
]
