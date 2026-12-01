# Profiling docscraper (Phase 28)

> How to find out *where* the time is going when `just bench-check` flags a
> regression, or when you want to validate a Phase 29 optimization with hard
> numbers.

## TL;DR

```bash
# 1. Reproduce the regression
uv run python -m bench run --stages parse,convert_prop,link

# 2. Profile the stages that regressed
uv run python -m bench profile --stages convert_prop --reps 3

# 3. Read the report
uv run python -m bench profile-report | less

# 4. Open the flamegraph in a browser
open bench/profiles/<date>/convert_prop/py-spy.svg
```

## What the profiler produces

`python -m bench profile --stages <list>` runs each stage in a **separate
process** and writes, per stage, to `bench/profiles/<ISO>/<stage>/`:

| Artefact | Tool | When | How to read |
|---|---|---|---|
| `tracemalloc.txt` | stdlib `tracemalloc` | **always** | top-50 allocation diffs. Lines starting with `path:lineno: size=N KiB` are the candidates. |
| `py-spy.svg` | py-spy 0.4.x | when py-spy can attach | Flamegraph. Width = CPU time. Open in a browser; the widest frames are the bottlenecks. |
| `scalene.json` | scalene 2.x | when scalene initializes OK | Line-level CPU profile. Open with `scalene view bench/profiles/<date>/<stage>/scalene.json`. |
| `wall_clock.txt` | `time.perf_counter` | always | Total wall-clock seconds for the stage run. |

If py-spy or scalene fail (binary missing, attach denied), the missing
artefact is silently skipped and the bench continues with tracemalloc.
The CLI prints a one-line message so you know which tool to install or
how to silence the warning.

## When to run which profiler

| Symptom | Best tool |
|---|---|
| Slowdown in `parse` or `convert_prop` (CPU-bound) | py-spy first, scalene second |
| Memory growth across runs (`rss_delta_kb` jumps) | tracemalloc first, scalene `--no-cpu-only` second |
| Latency spikes in `fetch` or `e2e` (I/O-bound) | py-spy is misleading; use `httpx` logging or strace |
| Regression only on macOS / only on Linux | run the bench on the affected OS, then profile locally |
| Suspect function in a specific module | scalene (line-level attribution) |

**Cost note:** `tracemalloc` adds a significant overhead (typically
20-100× slowdown) because it intercepts every Python frame allocation.
This is by design — the goal is to attribute memory, not to measure
throughput. Use `python -m bench run` for accurate numbers and
`python -m bench profile` only when you need the per-line attribution.

## Profiler availability matrix

| Tool | Linux | macOS | Windows | Why it might be missing |
|---|---|---|---|---|
| `tracemalloc` | ✅ | ✅ | ✅ | stdlib; always present |
| `py-spy` | ✅ | ✅ **with root** | ✅ (recent builds) | On macOS, ptrace requires `sudo`. The bench treats non-root as "unavailable" rather than failing. |
| `scalene` | ✅ | ✅ (sometimes) | partial | scalene 2.x occasionally fails to initialize on Python 3.12 (upstream bug). The bench logs the failure and continues. |

## Recipes

```bash
# Default: profile the CPU-bound stages, 3 reps
just bench-profile

# Profile a single stage, more reps
uv run python -m bench profile --stages convert_prop --reps 10

# Profile with no external profilers (CI without py-spy/scalene)
uv run python -m bench profile --stages convert_prop --skip-py-spy --skip-scalene

# Just the Markdown summary of the most recent run
just bench-profile-report

# Custom output directory
uv run python -m bench profile --stages link --output-dir /tmp/bench-link
```

## How py-spy works under the hood

1. `python -m bench profile` builds a `py-spy record -o <svg> -- <cmd>` invocation.
2. `cmd` is `python -m bench.profiling._stage_runner <stage> --reps N ...` — a
   small entry point that:
   - Starts `tracemalloc(25)`.
   - Takes a snapshot.
   - Calls `BenchRunner().run(stages=[<stage>], reps=N, warmup=W)`.
   - Takes a second snapshot and writes the top-50 diffs.
3. py-spy attaches to the child PID and samples the call stack at
   `--rate=250 Hz`. Each sample is one vertical bar in the SVG.
4. When the child exits, the SVG and the tracemalloc report end up
   side by side under `bench/profiles/<ISO>/<stage>/`.

This indirection means py-spy measures *only* the bench stage (not the
runner), and the tracemalloc snapshot is the exact same code path that
runs in production.

## Adding a new profiler

Implement a helper in `bench/profiling/_<name>.py` with:

```python
def is_available() -> bool: ...
def profile(cmd: list[str], *, output_dir: Path) -> subprocess.CompletedProcess: ...
```

Then wire it into `bench/profiling/runner.py:profile_stage` behind a
`run_<name>: bool = True` flag and surface the flag in the CLI
(`--skip-<name>`). The pattern is documented in
`tests/unit/bench/test_profile.py`.

## Artefacts are not committed

`bench/profiles/` and `docs/perf-report.md` are gitignored. They are
local artefacts that you regenerate as needed. CI never uploads them.

## Verifying the profiler works

```bash
uv run pytest tests/unit/bench/test_profile.py -q
```

The test suite runs py-spy/scalene/monkeypatched paths and asserts the
artefact layout. If you change the layout, update both the tests and
this doc.
