"""Tests for the bench profiling helpers (Phase 28)."""

from __future__ import annotations

import shutil
import subprocess
import sys
from collections.abc import Iterator
from pathlib import Path

import pytest


@pytest.fixture
def tiny_parse_corpus(tmp_path: Path) -> Iterator[Path]:
    """Write a single tiny HTML file under ``tmp_path`` so ``parse`` runs fast."""
    from bench.fixtures.build import build_static_small

    build_static_small(tmp_path)
    yield tmp_path


def test_tracemalloc_artifact_always_written(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, tiny_parse_corpus: Path
) -> None:
    """profile_stage must always write tracemalloc.txt under <out>/<stage>/."""
    from bench.harness import FIXTURES_ROOT as real_root
    from bench.profiling import profile_stage

    monkeypatch.setattr("bench.harness.FIXTURES_ROOT", tiny_parse_corpus)
    # Force in-process fallback: pretend py-spy and scalene are missing
    # *and* the binary is missing (covers Linux + macOS).
    monkeypatch.setattr("bench.profiling._py_spy.is_available", lambda: False)
    monkeypatch.setattr("bench.profiling._scalene.is_available", lambda: False)
    out_dir = tmp_path / "profiles"
    result = profile_stage(
        "parse",
        reps=1,
        warmup=0,
        output_dir=out_dir,
        run_py_spy=False,
        run_scalene=False,
    )
    assert (result.output_dir / "tracemalloc.txt").exists()
    assert (result.output_dir / "wall_clock.txt").exists()
    assert result.py_spy_svg is None
    assert result.scalene_json is None
    monkeypatch.setattr("bench.harness.FIXTURES_ROOT", real_root)


def test_skip_py_spy_when_missing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, tiny_parse_corpus: Path
) -> None:
    """When py-spy is absent, profile_stage falls back to the in-process path."""
    from bench.harness import FIXTURES_ROOT as real_root
    from bench.profiling import profile_stage

    monkeypatch.setattr("bench.harness.FIXTURES_ROOT", tiny_parse_corpus)
    monkeypatch.setattr("bench.profiling._py_spy.is_available", lambda: False)
    out_dir = tmp_path / "profiles"
    result = profile_stage(
        "parse",
        reps=1,
        warmup=0,
        output_dir=out_dir,
        run_py_spy=True,  # requested, but the binary is missing
        run_scalene=False,
    )
    assert result.py_spy_svg is None
    assert result.returncode == 0
    monkeypatch.setattr("bench.harness.FIXTURES_ROOT", real_root)


def test_skip_scalene_when_missing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, tiny_parse_corpus: Path
) -> None:
    """When scalene is absent, profile_stage does not write a JSON artefact."""
    from bench.harness import FIXTURES_ROOT as real_root
    from bench.profiling import profile_stage

    monkeypatch.setattr("bench.harness.FIXTURES_ROOT", tiny_parse_corpus)
    monkeypatch.setattr("bench.profiling._scalene.is_available", lambda: False)
    out_dir = tmp_path / "profiles"
    result = profile_stage(
        "parse",
        reps=1,
        warmup=0,
        output_dir=out_dir,
        run_py_spy=False,
        run_scalene=True,  # requested, but the binary is missing
    )
    assert result.scalene_json is None
    monkeypatch.setattr("bench.harness.FIXTURES_ROOT", real_root)


def test_default_output_dir_uses_iso_timestamp(tmp_path: Path) -> None:
    from bench.profiling import default_output_dir

    out = default_output_dir(tmp_path)
    assert out.parent == tmp_path / "bench" / "profiles"
    # YYYY-MM-DDTHH-MM-SS
    assert len(out.name) == 19
    assert out.name[4] == "-"
    assert out.name[10] == "T"
    assert out.name[13] == "-"


def test_bench_check_suggests_profile_on_regression(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """check_against_baseline must hint at the profile subcommand on regression."""
    from bench import harness
    from bench.harness import BenchRunner
    from bench.thresholds import StageThreshold

    latest = tmp_path / "latest.json"
    baseline = tmp_path / "baseline.json"
    monkeypatch.setattr(harness, "LATEST_JSON", latest)
    monkeypatch.setattr(harness, "BASELINE_JSON", baseline)
    # One stage with baseline=100 ips and current=50 ips.
    latest.write_text(
        '{"results":[{"stage":"parse","items":10,"bytes":1000,"duration_s":0.2}]}',
        encoding="utf-8",
    )
    baseline.write_text(
        '{"results":[{"stage":"parse","items":10,"bytes":1000,"duration_s":0.1}]}',
        encoding="utf-8",
    )
    runner = BenchRunner()
    runner.thresholds["parse"] = StageThreshold(
        name="parse",
        status="active",
        phase=None,
        baseline_items_per_s=100.0,
        baseline_mb_per_s=0.0,
        regression_pct=20.0,
        min_samples=1,
    )
    regressions = runner.check_against_baseline()
    assert regressions, "expected a regression"
    assert any("python -m bench profile --stages parse" in msg for msg in regressions)


def test_py_spy_helper_is_available_smoke() -> None:
    """Sanity check: the helper exposes an availability probe."""
    from bench.profiling import _py_spy

    assert hasattr(_py_spy, "is_available")
    # In a fresh venv the binary is on PATH (it is in [dependency-groups].bench);
    # the test does not require it but the call must not raise.
    _py_spy.is_available()


def test_scalene_helper_is_available_smoke() -> None:
    from bench.profiling import _scalene

    assert hasattr(_scalene, "is_available")
    _scalene.is_available()


def test_stage_runner_subprocess_writes_artefacts(tmp_path: Path, tiny_parse_corpus: Path) -> None:
    """Running the stage runner as a subprocess produces tracemalloc.txt + wall_clock.txt."""
    out_dir = tmp_path / "profiles"
    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "bench.profiling._stage_runner",
            "parse",
            "--reps",
            "1",
            "--warmup",
            "0",
            "--output-dir",
            str(out_dir),
            "--tracemalloc-top",
            "5",
        ],
        capture_output=True,
        text=True,
        check=False,
        env={
            **__import__("os").environ,
            "PYTHONPATH": str(Path.cwd()),
        },
        cwd=str(tiny_parse_corpus),
    )
    assert proc.returncode == 0, proc.stderr
    stage_dir = out_dir / "parse"
    assert (stage_dir / "tracemalloc.txt").exists()
    assert (stage_dir / "wall_clock.txt").exists()
    text = (stage_dir / "tracemalloc.txt").read_text(encoding="utf-8")
    assert "wall_clock_s" in text


def test_summary_module_renders_markdown(tmp_path: Path) -> None:
    from bench.profiling.summary import render_markdown, summarize

    stage_dir = tmp_path / "parse"
    stage_dir.mkdir(parents=True)
    (stage_dir / "wall_clock.txt").write_text("1.234\n", encoding="utf-8")
    (stage_dir / "tracemalloc.txt").write_text(
        "top 5 diffs\nwall_clock_s = 1.234\n"
        "----------------------------------------\n"
        "bench/stages/parse.py:42: size=1024 B (+512 B)\n",
        encoding="utf-8",
    )
    summaries = summarize(tmp_path)
    assert len(summaries) == 1
    body = render_markdown(summaries, source_dir=tmp_path)
    assert "### parse" in body
    assert "1.234" in body


def test_py_spy_helper_present_in_dev_venv() -> None:
    """The bench dependency-group ships py-spy; ensure it is on PATH in this env."""
    if shutil.which("py-spy") is None:
        pytest.skip("py-spy not installed (only present in [dependency-groups].bench)")
