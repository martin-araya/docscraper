"""py-spy helper for the bench profiler.

Lazily detects py-spy availability and runs it in a subprocess so it can
sample the bench stage without polluting the parent process. py-spy
attaches to a running PID; here we spawn the stage as a subprocess of
``sys.executable`` and let py-spy record it.

The helper is intentionally small: it does **not** parse the SVG
(that's the summarizer's job). It just owns the subprocess mechanics
and the artefact paths.

**macOS caveat:** py-spy uses ``ptrace`` to attach, which requires
``root`` (or the ``SECURITY_GETENTITLEMENTS`` entitlement that
``sudo`` grants) on macOS. We probe ``$EUID`` and short-circuit when
non-root on Darwin so the bench continues to work (with tracemalloc
only). On Linux, py-spy attaches unprivileged.
"""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
from collections.abc import Sequence
from pathlib import Path

PY_SPY_BIN = shutil.which("py-spy")
_LAST_RECORD_ERROR: str | None = None


def is_available() -> bool:
    """Return True if ``py-spy`` is on ``PATH`` and can attach on this OS."""
    if PY_SPY_BIN is None:
        return False
    # macOS requires elevated privileges for ptrace; non-root users
    # would get a "This program requires root on OSX" error from
    # py-spy. We treat that as "not available" so the bench
    # continues with tracemalloc only.
    return not (platform.system() == "Darwin" and os.geteuid() != 0)


def last_error() -> str | None:
    """Return the stderr of the most recent ``record()`` attempt, or ``None``."""
    return _LAST_RECORD_ERROR


def record(
    cmd: Sequence[str],
    *,
    output_svg: Path,
    duration_s: float | None = None,
    rate_hz: int = 250,
) -> subprocess.CompletedProcess[str]:
    """Run ``cmd`` under ``py-spy record`` and write the SVG to ``output_svg``.

    ``duration_s`` bounds the recording when the stage wall-clock exceeds
    it; pass ``None`` to record for the full duration. ``rate_hz`` is the
    sampling rate (default 250 Hz, safe for production usage).
    """
    global _LAST_RECORD_ERROR
    if not PY_SPY_BIN:
        raise RuntimeError("py-spy is not installed; skip with --skip-py-spy")
    if not is_available():
        raise RuntimeError(
            "py-spy cannot attach on this host "
            "(macOS non-root or binary missing); skip with --skip-py-spy"
        )
    output_svg.parent.mkdir(parents=True, exist_ok=True)
    py_spy_cmd: list[str] = [
        PY_SPY_BIN,
        "record",
        "-o",
        str(output_svg),
        "--format",
        "flamegraph",
        "--rate",
        str(rate_hz),
    ]
    if duration_s is not None:
        py_spy_cmd.extend(["--duration", str(duration_s)])
    py_spy_cmd.append("--")
    py_spy_cmd.extend(cmd)
    proc = subprocess.run(
        py_spy_cmd,
        capture_output=True,
        text=True,
        check=False,
    )
    _LAST_RECORD_ERROR = proc.stderr if proc.returncode != 0 else None
    if proc.returncode != 0 and not output_svg.exists():
        # Treat the failure as "py-spy unavailable" so callers can fall
        # back to the in-process tracemalloc-only path.
        raise RuntimeError(
            f"py-spy record failed (rc={proc.returncode}): {(proc.stderr or '').strip()[:300]}"
        )
    return proc


__all__ = ["is_available", "record", "last_error", "PY_SPY_BIN"]
