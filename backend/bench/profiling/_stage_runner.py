"""Subprocess entry point that runs a single bench stage under tracemalloc.

This module exists so py-spy can spawn a clean Python process to
profile. The flow is:

1. ``py-spy record`` (in :mod:`bench.profiling._py_spy`) launches::

       python -m bench.profiling._stage_runner <stage> --reps N --warmup N --output-dir X ...

2. This module starts ``tracemalloc``, takes a snapshot, invokes the
   bench stage through :class:`bench.harness.BenchRunner`, takes a
   second snapshot and writes the diff to ``output_dir/<stage>/tracemalloc.txt``.

The output artefacts (tracemalloc.txt and wall_clock.txt) are read
back by :mod:`bench.profiling.runner` so the caller can report
metrics even when py-spy's own run is opaque.
"""

from __future__ import annotations

import argparse
import sys
import time
import tracemalloc
from pathlib import Path

from bench.harness import BenchRunner


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="bench.profiling._stage_runner")
    parser.add_argument("stage", help="Bench stage to run (e.g. convert_prop).")
    parser.add_argument("--reps", type=int, default=3)
    parser.add_argument("--warmup", type=int, default=1)
    parser.add_argument(
        "--output-dir",
        type=Path,
        required=True,
        help="Parent output directory; tracemalloc.txt goes under <output-dir>/<stage>/.",
    )
    parser.add_argument("--tracemalloc-top", type=int, default=50)
    args = parser.parse_args(argv)

    stage_dir: Path = args.output_dir / args.stage
    stage_dir.mkdir(parents=True, exist_ok=True)
    tracemalloc_txt = stage_dir / "tracemalloc.txt"
    wall_clock_txt = stage_dir / "wall_clock.txt"

    tracemalloc.start(25)
    snap_before = tracemalloc.take_snapshot()
    t0 = time.perf_counter()
    returncode = 0
    try:
        runner = BenchRunner()
        runner.run(stages=[args.stage], reps=args.reps, warmup=args.warmup)
    except SystemExit as exc:
        returncode = int(exc.code or 0)
    except Exception as exc:
        returncode = 1
        sys.stderr.write(f"stage {args.stage!r} failed: {type(exc).__name__}: {exc}\n")
    finally:
        wall_clock_s = time.perf_counter() - t0
        snap_after = tracemalloc.take_snapshot()
        top_stats = snap_after.compare_to(snap_before, "filename")[: args.tracemalloc_top]
        with tracemalloc_txt.open("w", encoding="utf-8") as fh:
            fh.write(f"top {args.tracemalloc_top} allocation diffs for stage {args.stage!r}\n")
            fh.write(f"wall_clock_s = {wall_clock_s:.3f}\n")
            fh.write("-" * 60 + "\n")
            for stat in top_stats:
                fh.write(str(stat) + "\n")
        with wall_clock_txt.open("w", encoding="utf-8") as fh:
            fh.write(f"{wall_clock_s:.3f}\n")
        tracemalloc.stop()
    return returncode


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
