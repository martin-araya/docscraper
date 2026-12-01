"""Profiling helpers for the bench harness (Phase 28).

Public surface:

* :func:`bench.profiling.runner.profile_stages` — run py-spy, scalene
  and tracemalloc over a list of bench stages.
* :func:`bench.profiling.summary.main` — emit a Markdown summary of
  the artefacts under ``bench/profiles/<date>/``.

Submodules:

* :mod:`bench.profiling._py_spy` — py-spy subprocess wrapper.
* :mod:`bench.profiling._scalene` — scalene subprocess wrapper.
* :mod:`bench.profiling._stage_runner` — py-spy's child that runs
  one bench stage under ``tracemalloc``.
"""

from bench.profiling.runner import (
    StageProfileResult,
    default_output_dir,
    profile_stage,
    profile_stages,
)
from bench.profiling.summary import (
    StageSummary,
    latest_profile_dir,
    render_markdown,
    summarize,
)

__all__ = [
    "StageProfileResult",
    "StageSummary",
    "default_output_dir",
    "latest_profile_dir",
    "profile_stage",
    "profile_stages",
    "render_markdown",
    "summarize",
]
