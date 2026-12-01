"""scalene helper for the bench profiler.

scalene must be the entrypoint (it uses ``sys.settrace``), so we
spawn a fresh Python process running the bench stage under scalene
and capture its JSON output. The helper owns the subprocess mechanics
and the artefact paths; it does **not** parse the report.

**scalene 2.x CLI:** the modern interface is ``scalene run -o OUTFILE
prog.py --- args``. Older 1.x releases exposed a flat ``scalene
--cli --json --outfile ... -- prog.py`` syntax; this helper targets
the 2.x interface (the version pinned in ``[dependency-groups].bench``).
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from collections.abc import Sequence
from pathlib import Path

SCALENE_BIN = shutil.which("scalene")


def is_available() -> bool:
    """Return True if the ``scalene`` binary is on ``PATH``."""
    return SCALENE_BIN is not None


def profile(
    bench_args: Sequence[str],
    *,
    output_json: Path,
    cpu_only: bool = True,
) -> subprocess.CompletedProcess[str]:
    """Run the bench ``bench_args`` under scalene and write JSON to ``output_json``.

    The ``bench_args`` is forwarded to ``python -m bench`` after the
    ``---`` separator expected by ``scalene run``::

        scalene.profile(
            ["run", "--stages", "convert_prop", "--reps", "3"],
            output_json=Path("bench/profiles/.../convert_prop/scalene.json"),
        )

    ``cpu_only`` defaults to True: the bench already measures memory via
    tracemalloc, and disabling scalene's memory profiler makes the run
    ~2x faster (scalene's alloc-sampling overhead is non-trivial).
    """
    if not is_available():
        raise RuntimeError("scalene is not installed; skip with --skip-scalene")
    output_json.parent.mkdir(parents=True, exist_ok=True)
    cmd: list[str] = [
        SCALENE_BIN or "scalene",
        "run",
        "-o",
        str(output_json),
    ]
    if cpu_only:
        cmd.append("--cpu-only")
    cmd.append(sys.executable)
    cmd.append("-m")
    cmd.append("bench")
    cmd.extend(bench_args)
    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        check=False,
    )


__all__ = ["is_available", "profile", "SCALENE_BIN"]
