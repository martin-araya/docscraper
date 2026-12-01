"""Tests for the startup security check (Fase 48).

The :func:`docscraper.api.security.check_stream_signing_key`
helper must:

* return silently when a stable key is configured
  (``stream_token_secret`` or ``api_token``);
* raise :class:`StreamSigningKeyError` when neither is set and
  ``api_processes > 1``;
* emit a WARNING when neither is set and ``api_processes == 1``
  (dev single-process mode).

The CLI (``docscraper serve``) catches the error and exits with
code 1; the in-process ``create_app`` path simply emits the
WARNING.
"""

from __future__ import annotations

import logging
from pathlib import Path

import pytest

from docscraper.api.security import (
    StreamSigningKeyError,
    check_stream_signing_key,
    require_stream_token_in_multi_process,
)
from docscraper.core.config import Settings


def _settings(**overrides: object) -> Settings:
    base = dict(
        data_dir=Path("/tmp"),
        db_path=Path("/tmp/x.sqlite"),
        output_dir=Path("/tmp"),
    )
    base.update(overrides)
    return Settings(**base)  # type: ignore[arg-type]


def test_silent_when_stream_token_secret_set() -> None:
    check_stream_signing_key(_settings(stream_token_secret="k", api_processes=2))


def test_silent_when_api_token_set() -> None:
    check_stream_signing_key(_settings(api_token="k", api_processes=2))


def test_silent_when_both_set() -> None:
    check_stream_signing_key(_settings(api_token="k", stream_token_secret="k2", api_processes=2))


def test_raises_when_multi_proc_no_secret() -> None:
    s = _settings(api_token=None, stream_token_secret=None, api_processes=2)
    with pytest.raises(StreamSigningKeyError) as exc:
        check_stream_signing_key(s)
    msg = str(exc.value)
    assert "api_processes>1" in msg
    assert "DOCSCRAPER_STREAM_TOKEN_SECRET" in msg
    assert "DOCSCRAPER_API_TOKEN" in msg


def test_require_alias_raises() -> None:
    s = _settings(api_token=None, stream_token_secret=None, api_processes=3)
    with pytest.raises(StreamSigningKeyError):
        require_stream_token_in_multi_process(s)


def test_warns_when_single_proc_no_secret(caplog: pytest.LogCaptureFixture) -> None:
    s = _settings(api_token=None, stream_token_secret=None, api_processes=1)
    with caplog.at_level(logging.WARNING, logger="docscraper.api.security"):
        check_stream_signing_key(s)
    msgs = [r.getMessage() for r in caplog.records]
    assert any("per-process random" in m for m in msgs)
    assert any("DOCSCRAPER_STREAM_TOKEN_SECRET" in m for m in msgs)


def test_no_warning_when_secret_present(caplog: pytest.LogCaptureFixture) -> None:
    s = _settings(stream_token_secret="k", api_processes=1)
    with caplog.at_level(logging.WARNING, logger="docscraper.api.security"):
        check_stream_signing_key(s)
    assert caplog.records == []


def test_no_warning_when_api_token_present(caplog: pytest.LogCaptureFixture) -> None:
    s = _settings(api_token="k", api_processes=1)
    with caplog.at_level(logging.WARNING, logger="docscraper.api.security"):
        check_stream_signing_key(s)
    assert caplog.records == []
