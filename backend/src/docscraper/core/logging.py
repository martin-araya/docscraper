"""Structured JSON logging for docscraper.

This module is part of the ``core`` package and must not import Robyn,
httpx, selectolax, playwright or any other heavy runtime dependency.

The formatter emits one JSON object per log record. The set of fields is:

* ``ts`` — ISO-8601 UTC timestamp with microseconds
* ``level`` — uppercase level name
* ``logger`` — logger name
* ``message`` — the formatted message
* ``context`` — extra fields passed via ``logger.info(..., extra={"context": {...}})``
  or via :func:`log_event`
* ``run_id``, ``job_id``, ``request_id`` — context variables set with
  :func:`bind_context` and consumed by the formatter
"""

from __future__ import annotations

import json
import logging
import sys
from contextvars import ContextVar
from datetime import UTC, datetime
from typing import Any

from docscraper.core.config import LogFormat, Settings

# Context variables flow across async tasks and threads within the same
# logical request/worker/job. They are populated by the API middleware, the
# worker entry points, and the CLI.
run_id_var: ContextVar[str | None] = ContextVar("docscraper_run_id", default=None)
job_id_var: ContextVar[str | None] = ContextVar("docscraper_job_id", default=None)
request_id_var: ContextVar[str | None] = ContextVar("docscraper_request_id", default=None)


# Standard LogRecord attributes. Anything else on a record is treated as
# extra context that the JSON formatter should include.
_RESERVED_LOGRECORD_ATTRS = frozenset(
    {
        "name",
        "msg",
        "args",
        "levelname",
        "levelno",
        "pathname",
        "filename",
        "module",
        "exc_info",
        "exc_text",
        "stack_info",
        "lineno",
        "funcName",
        "created",
        "msecs",
        "relativeCreated",
        "thread",
        "threadName",
        "processName",
        "process",
        "asctime",
        "message",
        "taskName",
    },
)


def _context_snapshot() -> dict[str, str]:
    snapshot: dict[str, str] = {}
    run_id = run_id_var.get()
    if run_id is not None:
        snapshot["run_id"] = run_id
    job_id = job_id_var.get()
    if job_id is not None:
        snapshot["job_id"] = job_id
    request_id = request_id_var.get()
    if request_id is not None:
        snapshot["request_id"] = request_id
    return snapshot


def bind_context(
    *,
    run_id: str | None = None,
    job_id: str | None = None,
    request_id: str | None = None,
) -> None:
    """Set one or more logging context variables (pass ``None`` to leave unchanged)."""
    if run_id is not None:
        run_id_var.set(run_id)
    if job_id is not None:
        job_id_var.set(job_id)
    if request_id is not None:
        request_id_var.set(request_id)


def clear_context() -> None:
    """Reset all logging context variables to ``None`` (test helper)."""
    run_id_var.set(None)
    job_id_var.set(None)
    request_id_var.set(None)


class JsonFormatter(logging.Formatter):
    """Formatter that emits one JSON object per :class:`logging.LogRecord`."""

    def format(self, record: logging.LogRecord) -> str:
        ts = datetime.fromtimestamp(record.created, tz=UTC).isoformat()
        payload: dict[str, Any] = {
            "ts": ts,
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        ctx = _context_snapshot()
        if ctx:
            payload["context"] = ctx

        extra_context = record.__dict__.get("context")
        if isinstance(extra_context, dict) and extra_context:
            payload.setdefault("context", {}).update(extra_context)

        for key, value in record.__dict__.items():
            if key in _RESERVED_LOGRECORD_ATTRS or key in payload or key == "context":
                continue
            if key.startswith("_"):
                continue
            try:
                json.dumps(value)
                payload[key] = value
            except (TypeError, ValueError):
                payload[key] = repr(value)

        if record.exc_info:
            payload["exc_info"] = self.formatException(record.exc_info)
        if record.stack_info:
            payload["stack_info"] = self.formatStack(record.stack_info)

        return json.dumps(payload, ensure_ascii=False, separators=(",", ":"))


class ConsoleFormatter(logging.Formatter):
    """Simple colored console formatter used when ``log_format=console``."""

    _LEVEL_COLORS = {
        "DEBUG": "\033[37m",
        "INFO": "\033[36m",
        "WARNING": "\033[33m",
        "ERROR": "\033[31m",
        "CRITICAL": "\033[1;31m",
    }
    _RESET = "\033[0m"

    def format(self, record: logging.LogRecord) -> str:
        ts = datetime.fromtimestamp(record.created, tz=UTC).isoformat()
        ctx = _context_snapshot()
        ctx_part = ""
        if ctx:
            ctx_part = " " + " ".join(f"{k}={v}" for k, v in ctx.items())
        color = self._LEVEL_COLORS.get(record.levelname, "")
        line = (
            f"{ts} {color}{record.levelname:<8}{self._RESET} "
            f"{record.name}: {record.getMessage()}{ctx_part}"
        )
        if record.exc_info:
            line = f"{line}\n{self.formatException(record.exc_info)}"
        return line


def _build_handler(settings: Settings) -> logging.Handler:
    handler = logging.StreamHandler(stream=sys.stderr)
    if settings.log_format == LogFormat.JSON:
        handler.setFormatter(JsonFormatter())
    else:
        handler.setFormatter(ConsoleFormatter())
    return handler


_NOISY_LOGGERS = ("httpx", "httpcore", "asyncio", "selectolax", "playwright")


def configure_logging(settings: Settings) -> None:
    """Install the project's logging handlers on the root logger.

    Idempotent: if a handler named ``"docscraper"`` is already installed
    it is replaced instead of duplicated.
    """
    root = logging.getLogger()
    for handler in list(root.handlers):
        if getattr(handler, "_docscraper_owned", False):
            root.removeHandler(handler)

    handler = _build_handler(settings)
    handler._docscraper_owned = True  # type: ignore[attr-defined]

    try:
        level = logging.getLevelName(settings.log_level.upper())
        if not isinstance(level, int):
            level = logging.INFO
    except ValueError:
        level = logging.INFO

    root.addHandler(handler)
    root.setLevel(level)

    for name in _NOISY_LOGGERS:
        logging.getLogger(name).setLevel(max(level, logging.WARNING))


def get_logger(name: str) -> logging.Logger:
    """Return a logger under the ``docscraper.*`` namespace."""
    if not name.startswith("docscraper"):
        name = f"docscraper.{name}" if name else "docscraper"
    return logging.getLogger(name)


def log_event(
    logger: logging.Logger,
    level: int,
    type: str,
    message: str,
    *,
    exc_info: bool = False,
    **context: Any,
) -> None:
    """Emit a structured log record with a ``type`` and ``context`` payload."""
    extra: dict[str, Any] = {"type": type, "context": context}
    logger.log(level, message, extra=extra, exc_info=exc_info)


__all__ = [
    "run_id_var",
    "job_id_var",
    "request_id_var",
    "bind_context",
    "clear_context",
    "JsonFormatter",
    "ConsoleFormatter",
    "configure_logging",
    "get_logger",
    "log_event",
]
