"""Tests for the structured logging layer (Fase 2)."""

from __future__ import annotations

import io
import json
import logging

from docscraper.core.config import LogFormat, load_settings
from docscraper.core.logging import (
    ConsoleFormatter,
    JsonFormatter,
    bind_context,
    clear_context,
    configure_logging,
    get_logger,
    log_event,
)


def _make_record(
    level: int = logging.INFO,
    msg: str = "hello",
    logger_name: str = "docscraper.test",
    args: tuple = (),
    extra: dict | None = None,
) -> logging.LogRecord:
    record = logging.LogRecord(
        name=logger_name,
        level=level,
        pathname=__file__,
        lineno=0,
        msg=msg,
        args=args,
        exc_info=None,
    )
    if extra:
        for k, v in extra.items():
            setattr(record, k, v)
    return record


def test_json_formatter_basic_shape() -> None:
    fmt = JsonFormatter()
    line = fmt.format(_make_record(msg="hello world"))
    payload = json.loads(line)
    assert payload["level"] == "INFO"
    assert payload["logger"] == "docscraper.test"
    assert payload["message"] == "hello world"
    assert "T" in payload["ts"]


def test_json_formatter_includes_context() -> None:
    bind_context(run_id="r-1", request_id="req-7")
    try:
        line = JsonFormatter().format(_make_record())
        payload = json.loads(line)
        assert payload["context"] == {"run_id": "r-1", "request_id": "req-7"}
    finally:
        clear_context()


def test_json_formatter_includes_extra_context() -> None:
    line = JsonFormatter().format(
        _make_record(extra={"context": {"foo": "bar"}, "type": "page_scraped"})
    )
    payload = json.loads(line)
    assert payload["context"] == {"foo": "bar"}
    assert payload["type"] == "page_scraped"


def test_json_formatter_merges_contexts() -> None:
    bind_context(run_id="r-merge")
    try:
        line = JsonFormatter().format(_make_record(extra={"context": {"request_id": "req-merge"}}))
        payload = json.loads(line)
        assert payload["context"]["run_id"] == "r-merge"
        assert payload["context"]["request_id"] == "req-merge"
    finally:
        clear_context()


def test_clear_context_removes_all() -> None:
    bind_context(run_id="r1", job_id="j1", request_id="req1")
    clear_context()
    line = JsonFormatter().format(_make_record())
    payload = json.loads(line)
    assert "context" not in payload


def test_bind_context_only_sets_named_values() -> None:
    bind_context(run_id="r-set")
    try:
        line = JsonFormatter().format(_make_record())
        payload = json.loads(line)
        assert payload["context"] == {"run_id": "r-set"}
        assert "job_id" not in payload["context"]
    finally:
        clear_context()


def test_get_logger_normalizes_namespace() -> None:
    assert get_logger("foo").name == "docscraper.foo"
    assert get_logger("docscraper.bar").name == "docscraper.bar"
    assert get_logger("").name == "docscraper"


def test_configure_logging_installs_json_handler() -> None:
    settings = load_settings(log_format=LogFormat.JSON, log_level="INFO")
    root = logging.getLogger()
    previous_handlers = list(root.handlers)
    try:
        configure_logging(settings)
        handler = next(h for h in root.handlers if getattr(h, "_docscraper_owned", False))
        assert isinstance(handler.formatter, JsonFormatter)
        assert root.level == logging.INFO
    finally:
        for h in list(root.handlers):
            if h not in previous_handlers:
                root.removeHandler(h)
        for h in previous_handlers:
            if h not in root.handlers:
                root.addHandler(h)


def test_configure_logging_installs_console_handler() -> None:
    settings = load_settings(log_format=LogFormat.CONSOLE, log_level="DEBUG")
    root = logging.getLogger()
    previous_handlers = list(root.handlers)
    try:
        configure_logging(settings)
        handler = next(h for h in root.handlers if getattr(h, "_docscraper_owned", False))
        assert isinstance(handler.formatter, ConsoleFormatter)
        assert root.level == logging.DEBUG
    finally:
        for h in list(root.handlers):
            if h not in previous_handlers:
                root.removeHandler(h)
        for h in previous_handlers:
            if h not in root.handlers:
                root.addHandler(h)


def test_log_event_helper() -> None:
    logger = get_logger("event-helper")
    stream = io.StringIO()
    handler = logging.StreamHandler(stream)
    handler.setFormatter(JsonFormatter())
    handler._docscraper_owned = True  # type: ignore[attr-defined]
    logger.addHandler(handler)
    previous_level = logger.level
    logger.setLevel(logging.INFO)
    try:
        log_event(
            logger,
            logging.INFO,
            "page_scraped",
            "scraped react docs",
            url="https://react.dev/",
            count=1,
        )
        line = stream.getvalue().strip().splitlines()[-1]
        payload = json.loads(line)
        assert payload["message"] == "scraped react docs"
        assert payload["type"] == "page_scraped"
        assert payload["context"] == {"url": "https://react.dev/", "count": 1}
    finally:
        logger.removeHandler(handler)
        logger.setLevel(previous_level)
