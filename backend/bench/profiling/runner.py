"""Stage profiler for the bench harness (Phase 28).

Coordinates py-spy, scalene and tracemalloc for a single bench stage
and writes the artefacts under ``output_dir/<stage>/``. Each stage
runs in a **subprocess** so the profilers can attach to a clean PID
without polluting the runner.

Output layout (per stage)::

    output_dir/<stage>/
        tracemalloc.txt        # top-50 allocation diffs (always)
        py-spy.svg             # flamegraph (when --py-spy and binary present)
        scalene.json           # line-level profile (when --scalene and binary present)
        wall_clock.txt         # wall-clock seconds for the stage

The ``run()`` entry point accepts a list of stage names and produces
all artefacts in a single call.
"""

from __future__ import annotations

import sys
import time
import tracemalloc
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from bench.profiling import _py_spy, _scalene

_DEFAULT_REPS = 3
_DEFAULT_WARMUP = 1


@dataclass(frozen=True)
class StageProfileResult:
    """Outcome of profiling a single stage."""

    stage: str
    output_dir: Path
    wall_clock_s: float
    py_spy_svg: Path | None
    scalene_json: Path | None
    tracemalloc_txt: Path
    returncode: int

    @property
    def ok(self) -> bool:
        return self.returncode == 0


def default_output_dir(root: Path | None = None) -> Path:
    """Return ``bench/profiles/<ISO timestamp>/`` under ``root`` (or CWD)."""
    base = root or Path.cwd()
    ts = time.strftime("%Y-%m-%dT%H-%M-%S", time.gmtime())
    return base / "bench" / "profiles" / ts


def _run_stage_subprocess(
    stage: str,
    *,
    reps: int,
    warmup: int,
    tracemalloc_top: int,
    output_dir: Path,
) -> tuple[float, Path, int]:
    """Run a single bench stage in-process; capture tracemalloc + wall clock.

    Returns ``(wall_clock_s, tracemalloc_path, returncode)``.

    The py-spy / scalene helpers launch this same function as a
    subprocess of themselves so they can attach. This helper itself
    is the "in-process" path used when neither external profiler is
    requested (or available).
    """
    stage_dir = output_dir / stage
    stage_dir.mkdir(parents=True, exist_ok=True)
    tracemalloc_txt = stage_dir / "tracemalloc.txt"
    wall_clock_txt = stage_dir / "wall_clock.txt"

    tracemalloc.start(25)
    snap_before = tracemalloc.take_snapshot()
    t0 = time.perf_counter()
    try:
        from bench.harness import BenchRunner  # local import: not at module scope

        runner = BenchRunner()
        runner.run(stages=[stage], reps=reps, warmup=warmup)
        returncode = 0
    except SystemExit as exc:
        returncode = int(exc.code or 0)
    except Exception as exc:  # pragma: no cover - defensive
        returncode = 1
        sys.stderr.write(f"stage {stage!r} failed: {type(exc).__name__}: {exc}\n")
    finally:
        wall_clock_s = time.perf_counter() - t0
        snap_after = tracemalloc.take_snapshot()
        top_stats = snap_after.compare_to(snap_before, "filename")[:tracemalloc_top]
        with tracemalloc_txt.open("w", encoding="utf-8") as fh:
            fh.write(f"top {tracemalloc_top} allocation diffs for stage {stage!r}\n")
            fh.write(f"wall_clock_s = {wall_clock_s:.3f}\n")
            fh.write("-" * 60 + "\n")
            for stat in top_stats:
                fh.write(str(stat) + "\n")
        with wall_clock_txt.open("w", encoding="utf-8") as fh:
            fh.write(f"{wall_clock_s:.3f}\n")
        tracemalloc.stop()
    return wall_clock_s, tracemalloc_txt, returncode


def profile_stage(
    stage: str,
    *,
    reps: int = _DEFAULT_REPS,
    warmup: int = _DEFAULT_WARMUP,
    output_dir: Path,
    run_py_spy: bool = True,
    run_scalene: bool = True,
    tracemalloc_top: int = 50,
) -> StageProfileResult:
    """Profile a single bench stage and write artefacts under ``output_dir``.

    Strategy:

    1. Run the stage under py-spy (if available and ``run_py_spy``).
       The py-spy subprocess invokes ``_run_stage_subprocess`` so the
       flamegraph and the tracemalloc are captured together.
    2. If py-spy was unavailable, fall back to the in-process
       ``_run_stage_subprocess`` (still produces tracemalloc.txt).
    3. If ``run_scalene`` and the binary is on PATH, run scalene in a
       **separate** subprocess (it cannot share with py-spy).
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    stage_dir = output_dir / stage
    stage_dir.mkdir(parents=True, exist_ok=True)

    py_spy_svg: Path | None = None
    wall_clock_s = 0.0
    tracemalloc_txt = stage_dir / "tracemalloc.txt"
    returncode = 0

    if run_py_spy and _py_spy.is_available():
        py_spy_svg = stage_dir / "py-spy.svg"
        # py-spy record will spawn our subprocess; we must keep the
        # working directory so the bench finds its fixtures.
        cmd: list[str] = [
            sys.executable,
            "-m",
            "bench.profiling._stage_runner",
            stage,
            "--reps",
            str(reps),
            "--warmup",
            str(warmup),
            "--output-dir",
            str(output_dir),
            "--tracemalloc-top",
            str(tracemalloc_top),
        ]
        try:
            result = _py_spy.record(cmd, output_svg=py_spy_svg)
            returncode = result.returncode
        except RuntimeError as exc:
            # py-spy failed (e.g. macOS without root, or attach denied).
            # Fall back to the in-process path so the user still gets
            # tracemalloc; report the failure to stderr.
            sys.stderr.write(f"bench.profiling: {exc}\n")
            if py_spy_svg.exists():
                py_spy_svg.unlink()
            py_spy_svg = None
            wall_clock_s, tracemalloc_txt, returncode = _run_stage_subprocess(
                stage,
                reps=reps,
                warmup=warmup,
                tracemalloc_top=tracemalloc_top,
                output_dir=output_dir,
            )
        else:
            # The stage runner wrote tracemalloc.txt and wall_clock.txt;
            # read the wall clock back so the caller has a number.
            wall_clock_path = stage_dir / "wall_clock.txt"
            if wall_clock_path.exists():
                try:
                    wall_clock_s = float(wall_clock_path.read_text(encoding="utf-8").strip())
                except ValueError:
                    wall_clock_s = 0.0
            if not tracemalloc_txt.exists():
                # py-spy's child died before writing tracemalloc; fall back
                # to running the stage in-process to get at least the memory
                # snapshot.
                wall_clock_s, tracemalloc_txt, returncode = _run_stage_subprocess(
                    stage,
                    reps=reps,
                    warmup=warmup,
                    tracemalloc_top=tracemalloc_top,
                    output_dir=output_dir,
                )
    else:
        # In-process fallback: tracemalloc only.
        wall_clock_s, tracemalloc_txt, returncode = _run_stage_subprocess(
            stage,
            reps=reps,
            warmup=warmup,
            tracemalloc_top=tracemalloc_top,
            output_dir=output_dir,
        )

    scalene_json: Path | None = None
    if run_scalene and _scalene.is_available():
        scalene_json = stage_dir / "scalene.json"
        bench_args: list[str] = [
            "run",
            "--stages",
            stage,
            "--reps",
            str(reps),
            "--warmup",
            str(warmup),
        ]
        result = _scalene.profile(bench_args, output_json=scalene_json)
        # scalene's exit code is independent of the bench's; we keep
        # the earlier ``returncode`` from py-spy or the in-process run.
        # scalene 2.x occasionally fails to initialize (e.g. it tries to
        # read its own source as text on some Python builds). When that
        # happens we drop the empty artefact and log a hint.
        if not scalene_json.exists() or scalene_json.stat().st_size == 0:
            sys.stderr.write(
                f"bench.profiling: scalene failed to initialize for stage {stage!r} "
                f"(rc={result.returncode}); run with --skip-scalene to silence\n"
            )
            if scalene_json.exists():
                scalene_json.unlink()
            scalene_json = None
        _ = result  # captured for completeness

    return StageProfileResult(
        stage=stage,
        output_dir=stage_dir,
        wall_clock_s=wall_clock_s,
        py_spy_svg=py_spy_svg,
        scalene_json=scalene_json,
        tracemalloc_txt=tracemalloc_txt,
        returncode=returncode,
    )


def profile_stages(
    stages: Sequence[str],
    *,
    output_dir: Path,
    reps: int = _DEFAULT_REPS,
    warmup: int = _DEFAULT_WARMUP,
    run_py_spy: bool = True,
    run_scalene: bool = True,
    tracemalloc_top: int = 50,
) -> list[StageProfileResult]:
    """Profile each stage in ``stages`` sequentially and return the results."""
    results: list[StageProfileResult] = []
    for stage in stages:
        result = profile_stage(
            stage,
            reps=reps,
            warmup=warmup,
            output_dir=output_dir,
            run_py_spy=run_py_spy,
            run_scalene=run_scalene,
            tracemalloc_top=tracemalloc_top,
        )
        results.append(result)
    return results


__all__ = [
    "StageProfileResult",
    "default_output_dir",
    "profile_stage",
    "profile_stages",
    "_DEFAULT_REPS",
    "_DEFAULT_WARMUP",
]


# Note: we deliberately do **not** emit warnings at import time when
# py-spy or scalene are missing — the bench profile subcommand will
# report the right hint at the point of use. Importing the package
# must stay silent so test collection is clean.
