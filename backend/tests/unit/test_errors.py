"""Tests for the error hierarchy (Fase 2 acceptance)."""

from __future__ import annotations

import pytest

from docscraper.core.errors import (
    ConfigError,
    ConflictError,
    ConvertError,
    DocscraperError,
    DomainValidationError,
    ExtractError,
    InternalError,
    LinkError,
    NetworkError,
    NotFoundError,
    NotImplementedDocscraper,
    NotionError,
    QualityError,
    RateLimitedError,
    RenderError,
    RobotsBlocked,
    TimeoutError,
    UpstreamError,
    UpstreamTimeoutError,
)

_CASES = [
    (ConfigError, "config", 500),
    (DomainValidationError, "validation", 422),
    (NotFoundError, "not_found", 404),
    (ConflictError, "conflict", 409),
    (RateLimitedError, "rate_limited", 429),
    (NetworkError, "network", 502),
    (UpstreamError, "upstream", 502),
    (TimeoutError, "timeout", 504),
    (RobotsBlocked, "robots", 403),
    (RenderError, "render", 502),
    (ExtractError, "extract", 500),
    (ConvertError, "convert", 500),
    (QualityError, "quality", 500),
    (LinkError, "link", 500),
    (NotionError, "notion", 502),
    (InternalError, "internal", 500),
    (NotImplementedDocscraper, "not_implemented", 501),
]


@pytest.mark.parametrize(("cls", "code", "status"), _CASES)
def test_each_subclass_has_code_and_status(
    cls: type[DocscraperError], code: str, status: int
) -> None:
    assert cls.code == code
    assert cls.status == status
    assert issubclass(cls, DocscraperError)


def test_subclass_alias_upstream_timeout_error() -> None:
    assert UpstreamTimeoutError is TimeoutError


def test_message_and_context_default() -> None:
    err = DocscraperError("boom")
    assert str(err) == "boom"
    assert err.message == "boom"
    assert err.context == {}
    problem = err.to_problem()
    assert problem["status"] == 500
    assert problem["code"] == "internal"
    assert problem["detail"] == "boom"
    assert problem["context"] == {}


def test_context_passed_in_constructor() -> None:
    err = NotFoundError("missing", context={"resource": "page", "id": "abc"})
    assert err.context == {"resource": "page", "id": "abc"}
    assert err.to_problem()["context"] == {"resource": "page", "id": "abc"}


def test_with_context_merges_in_place() -> None:
    err = NetworkError("conn refused").with_context(host="example.com", port=443)
    assert err.context == {"host": "example.com", "port": 443}
    err.with_context(attempt=2)
    assert err.context == {"host": "example.com", "port": 443, "attempt": 2}


def test_subclass_catchable_as_root() -> None:
    with pytest.raises(DocscraperError) as excinfo:
        raise DomainValidationError("bad input")
    assert excinfo.value.status == 422
    assert excinfo.value.code == "validation"


def test_problem_shape() -> None:
    err = RateLimitedError("slow down", context={"retry_after": 30})
    problem = err.to_problem()
    assert set(problem.keys()) >= {"title", "status", "detail", "code", "context"}
    assert problem["title"] == "RateLimitedError"
    assert problem["status"] == 429
    assert problem["detail"] == "slow down"
    assert problem["code"] == "rate_limited"
    assert problem["context"] == {"retry_after": 30}
