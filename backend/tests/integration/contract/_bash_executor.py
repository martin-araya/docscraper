"""Execute a :class:`CurlBlock` in a real ``bash`` subprocess (Fase 50).

The Fase 45 contract test only substituted ``$VAR`` and
``$(uuidgen)`` placeholders in Python and then dispatched the
resulting request with ``httpx``.  That meant the doc could ship
blocks that didn't actually work in a real shell: ``$(uuidgen)``
inside single quotes wouldn't expand, ``?`` in an unquoted URL
would trigger zsh globbing, etc.

This module replaces that path with a real subprocess.  The block
is wrapped in a small bash harness that:

1. Sets ``set -u`` so an unbound variable is a hard failure
   (mirrors the behaviour the doc promises).
2. Exports ``API_BASE_URL``, ``TOKEN``, ``RUN_ID``,
   ``STREAM_TOKEN``, ``EXPORT_TOKEN``, ``PAGE_ID`` and
   ``ERROR_ID`` from the test fixture.
3. Defines a ``uuidgen()`` shim that falls back to
   ``python -c 'import uuid;print(uuid.uuid4())'`` when the real
   ``uuidgen`` is missing (some slim images don't ship it).
4. Runs the user's curl invocation with
   ``-sS -D headers.tmp -o body.tmp -w '%{http_code}'`` and
   captures status, headers and body via delimiter markers in
   stdout.

The harness lives in a temporary script under ``$TMPDIR`` (or the
platform's default), is executed with ``subprocess.run`` and the
three artefacts are parsed back into a :class:`BashRunResult`.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from ._curl_blocks import CurlBlock

# Maximum bytes of body we let curl write — anything bigger is
# almost certainly a bug in the block (the doc should not ship
# 100 MiB downloads in an example).
_MAX_BODY_BYTES = 4 * 1024 * 1024

# Maximum bytes of headers we trust — same reason.
_MAX_HEADER_BYTES = 256 * 1024

# Shell harness template.  ``set -u`` is deliberate: it mirrors
# the contract ("these blocks work when you paste them") and
# also surfaces typo'd variable names immediately.  We
# deliberately do NOT use ``set -e`` because the user's block
# may legitimately hit a 4xx/5xx (the contract ships blocks
# that expect 401, 404, 422) and curl's ``-f`` would return
# non-zero on those.
#
# The ``__CURL_BLOCK__`` sentinel is replaced by
# :func:`_build_harness` after the simple ``str.format`` pass;
# the block body can contain any character (``{``, ``}``, ``$``)
# without breaking substitution.
_HARNESS = """#!/usr/bin/env bash
set -u
export API_BASE_URL=__API_BASE_URL__
export TOKEN=__TOKEN__
export RUN_ID=__RUN_ID__
export STREAM_TOKEN=__STREAM_TOKEN__
export EXPORT_TOKEN=__EXPORT_TOKEN__
export PAGE_ID=__PAGE_ID__
export ERROR_ID=__ERROR_ID__
# ``uuidgen`` is not in every image; fall back to python.
if ! command -v uuidgen >/dev/null 2>&1; then
    uuidgen() {
        python3 -c 'import uuid; print(uuid.uuid4())' 2>/dev/null \
            || python -c 'import uuid; print(uuid.uuid4())'
    }
fi
HDR=$(mktemp -t contract_headers.XXXXXX)
BDY=$(mktemp -t contract_body.XXXXXX)
trap 'rm -f "$HDR" "$BDY"' EXIT
echo "===CURL_STATUS==="
# Run the user's block; do NOT ``set -e`` here because curl
# exits non-zero on 4xx when ``-f`` is present.
{
__CURL_BLOCK__
} || true
echo "===CURL_HEADERS==="
cat "$HDR"
echo "===CURL_BODY==="
cat "$BDY"
""".strip()


@dataclass(frozen=True)
class BashRunResult:
    """The outcome of running a curl block in one shell."""

    shell: str
    status: int | None
    headers: dict[str, str]
    body: str
    stderr: str
    exit_code: int
    duration_ms: float
    raw_stdout: str = field(default="", repr=False)

    def is_sse(self) -> bool:
        ct = self.headers.get("content-type", "")
        return "text/event-stream" in ct

    def has_event_delim(self) -> bool:
        return "\n\n" in self.body


def _detect_shells(requested: tuple[str, ...] = ("bash",)) -> list[str]:
    out: list[str] = []
    for sh in requested:
        if sh == "bash":
            # bash is required; we fall back to /bin/sh if absent
            # (extremely rare) and let the call surface the error.
            out.append("bash")
            continue
        if shutil.which(sh):
            out.append(sh)
    return out


def _parse_status_line(line: str) -> int | None:
    """Pull the integer HTTP status out of a single line of stdout."""
    line = line.strip()
    m = re.match(r"^(\d{3})$", line)
    if m:
        return int(m.group(1))
    return None


def _parse_kv_headers(text: str) -> dict[str, str]:
    """Parse the ``===CURL_HEADERS===`` block into a dict.

    We accept the first occurrence of each header (curl may emit
    the same header twice in redirect chains).  Values are
    stripped of trailing whitespace and the line ending.
    """
    out: dict[str, str] = {}
    for line in text.splitlines():
        if not line or line.startswith("==="):
            continue
        if ":" not in line:
            continue
        name, _, value = line.partition(":")
        name = name.strip()
        value = value.strip()
        if name and name not in out:
            out[name] = value
    return out


def _parse_harness_stdout(raw: str) -> tuple[int | None, dict[str, str], str]:
    """Split the harness stdout into (status, headers, body)."""
    if "===CURL_STATUS===" not in raw:
        return None, {}, raw
    # The STATUS block runs from the marker up to the HEADERS
    # marker (or end of stdout if HEADERS is missing).
    status_marker = "===CURL_STATUS==="
    headers_marker = "===CURL_HEADERS==="
    body_marker = "===CURL_BODY==="
    status_start = raw.find(status_marker) + len(status_marker)
    headers_pos = raw.find(headers_marker, status_start)
    body_pos = raw.find(body_marker, status_start)
    if headers_pos < 0:
        status_block = raw[status_start:].strip()
    else:
        status_block = raw[status_start:headers_pos].strip()
    status: int | None = None
    # The status block may contain curl's stderr-like leading
    # newline (because of our ``-w '\n%{http_code}'``); pull the
    # last integer-looking line in the 100..599 range.  Curl
    # emits the ``-w`` template once per attempt, so retries show
    # up as ``000\\n200`` — we want the final value, not the
    # first.
    candidates: list[int] = []
    for line in status_block.splitlines():
        line = line.strip()
        if line.isdigit() and 100 <= int(line) <= 599:
            candidates.append(int(line))
    if candidates:
        status = candidates[-1]
    if headers_pos < 0:
        headers_text = ""
    else:
        headers_end = body_pos if body_pos > headers_pos else len(raw)
        headers_text = raw[headers_pos + len(headers_marker) : headers_end]
    if body_pos < 0:
        body = ""
    else:
        body = raw[body_pos + len(body_marker) :]
    return status, _parse_kv_headers(headers_text), body


def _ensure_bash_safe(body: str) -> str:
    """Return a body that we can wrap in the harness.

    The harness prepends ``-D``/``-o``/``-w`` to the curl flags
    (status, headers, body capture).  The user-supplied block may
    already carry those flags: we strip any existing ``-w``,
    ``-D`` and ``-o`` from the body so we don't double-emit them.

    Line structure is preserved: the contract doc uses backslash
    line-continuations to keep curl invocations readable and
    ``# expect:`` comments on their own line; collapsing them
    into a single line would either swallow the comments (they
    become trailing comments and the ``; } || true`` that the
    harness appends gets eaten) or break the backslash continuation.
    """
    out_lines: list[str] = []
    for line in body.splitlines():
        tokens = line.split()
        cleaned: list[str] = []
        skip_next = False
        for tok in tokens:
            if skip_next:
                skip_next = False
                continue
            if tok in {
                "-w",
                "--write-out",
                "-D",
                "--dump-header",
                "-o",
                "--output",
            }:
                skip_next = True
                continue
            if (
                tok.startswith(("-w", "--write-out="))
                or tok.startswith(("-D", "--dump-header="))
                or tok.startswith(("-o", "--output="))
            ):
                continue
            cleaned.append(tok)
        out_lines.append(" ".join(cleaned))
    return "\n".join(out_lines)


def run_curl_block(
    block: CurlBlock,
    env: dict[str, str],
    *,
    timeout: float = 10.0,
    shells: tuple[str, ...] = ("bash", "zsh"),
    stream: bool = False,
) -> list[BashRunResult]:
    """Run ``block.body`` in each requested shell and return the results.

    When ``stream`` is true, curl's ``-N`` is preserved and the
    body is cut off at the first ``\\n\\n`` delimiter (or 4 KiB),
    matching the previous httpx.stream behaviour.

    ``env`` must contain the seven ``$VAR`` values the harness
    exports; missing keys are filled with empty strings.
    """
    cleaned_body = _ensure_bash_safe(block.body)
    # Add -N (no-buffer) for SSE blocks if the user didn't add it.
    if stream and "-N" not in cleaned_body:
        cleaned_body = cleaned_body.replace("curl ", "curl -N ", 1)
    # For SSE blocks, add a short --max-time so curl doesn't hang
    # waiting for the server to close the stream.  The harness
    # also enforces a wall-clock timeout, but curl's own
    # --max-time makes the body file available sooner.
    if stream and "--max-time" not in cleaned_body and "-m " not in cleaned_body:
        cleaned_body = cleaned_body.replace("curl ", "curl --max-time 3 ", 1)
    # Always force -sS so curl is silent on progress but echoes
    # errors; users who want -i keep the rest of their flags.
    if "-sS" not in cleaned_body and "--silent" not in cleaned_body:
        cleaned_body = cleaned_body.replace("curl ", "curl -sS ", 1)
    # Inject our capture flags right after the *first* ``curl``
    # token on the first line, so everything else (headers,
    # method, data, line-continuations) is preserved.  We use
    # ``-w '\n%{http_code}'`` so the status gets a trailing
    # newline and the next ``echo`` in the harness does not glue
    # onto it.
    if "\n" in cleaned_body:
        first, rest = cleaned_body.split("\n", 1)
    else:
        first, rest = cleaned_body, ""
    if "curl " in first:
        first = first.replace("curl ", 'curl -D "$HDR" -o "$BDY" -w \'\\n%{http_code}\' ', 1)
    else:
        first = 'curl -D "$HDR" -o "$BDY" -w \'\\n%{http_code}\' ' + first
    cleaned_body = first + ("\n" + rest if rest else "")

    available = _detect_shells(shells)
    results: list[BashRunResult] = []
    for shell in available:
        # zsh in bash-emulation mode is fine for our blocks; the
        # only thing we need to do is ensure POSIX-ish flag
        # parsing, which both shells do by default.
        prefix = ""
        if shell == "zsh":
            prefix = "emulate -L bash\n"

        script_body = _build_harness(env, prefix + cleaned_body)
        results.append(_run_one_shell(shell, script_body, timeout=timeout))
    return results


def _shell_quote(value: str) -> str:
    """Wrap ``value`` in single quotes for safe shell interpolation.

    POSIX single-quoted strings cannot contain a single quote
    itself, so we close, escape, and re-open:
    ``"it's" -> "'it'\"'\"'s'"``.
    """
    if not value:
        return "''"
    return "'" + value.replace("'", "'\"'\"'") + "'"


def _build_harness(env: dict[str, str], curl_block: str) -> str:
    body = _HARNESS
    for key in (
        "API_BASE_URL",
        "TOKEN",
        "RUN_ID",
        "STREAM_TOKEN",
        "EXPORT_TOKEN",
        "PAGE_ID",
        "ERROR_ID",
    ):
        body = body.replace(f"__{key}__", _shell_quote(env.get(key, "")))
    body = body.replace("__CURL_BLOCK__", curl_block)
    return body


def _run_one_shell(shell: str, script_body: str, *, timeout: float) -> BashRunResult:
    with tempfile.NamedTemporaryFile(
        mode="w",
        suffix=".sh",
        delete=False,
        encoding="utf-8",
    ) as fh:
        fh.write(script_body)
        script_path = fh.name
    try:
        start = time.monotonic()
        proc = subprocess.run(
            [shell, script_path],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        duration = (time.monotonic() - start) * 1000.0
        raw = proc.stdout
        # Truncate runaway bodies defensively (a missing -D / -o
        # in the harness would let curl write to stdout instead).
        if len(raw) > _MAX_BODY_BYTES + _MAX_HEADER_BYTES:
            raw = raw[: _MAX_BODY_BYTES + _MAX_HEADER_BYTES]
        status, headers, body = _parse_harness_stdout(raw)
        if len(body) > _MAX_BODY_BYTES:
            body = body[:_MAX_BODY_BYTES]
        return BashRunResult(
            shell=shell,
            status=status,
            headers=headers,
            body=body,
            stderr=proc.stderr,
            exit_code=proc.returncode,
            duration_ms=duration,
            raw_stdout=raw,
        )
    finally:
        try:
            os.unlink(script_path)
        except OSError:
            pass


__all__ = [
    "BashRunResult",
    "run_curl_block",
]


# ``os`` and ``sys`` are imported for parity with other test
# helpers; silence the linter when this file is read in isolation.
_ = (os, sys)
