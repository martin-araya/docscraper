"""Tests for the canary command (Fase 37)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

from docscraper import canary

REPO = Path(__file__).resolve().parents[2]


def _write_index(root: Path, tech: str, html: str) -> Path:
    """Write a single fixture HTML at the URL-mapped path.

    For ``https://demo.local/demo/index.html`` the file lives at
    ``<root>/demo/index.html`` (the ``offline_root`` mapping).
    """
    d = root / tech
    d.mkdir(parents=True, exist_ok=True)
    p = d / "index.html"
    p.write_text(html, encoding="utf-8")
    return p


def _write_baseline(root: Path, tech: str, data: dict) -> Path:
    """Write the baseline file at ``<root>/bench/fixtures/<tech>/_canary_baseline.json``
    (the location the canary looks at for the repo)."""
    d = root / "bench" / "fixtures" / tech
    d.mkdir(parents=True, exist_ok=True)
    p = d / "_canary_baseline.json"
    p.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return p


def test_load_baseline_missing_returns_empty(tmp_path: Path) -> None:
    assert canary._load_baseline(tmp_path, "nope") == {}


def test_save_then_load_roundtrip(tmp_path: Path) -> None:
    data = {"https://example.com/x/": {"length": 123, "selectors_hit": ["h1"]}}
    canary._save_baseline(tmp_path, "x", data)
    assert canary._load_baseline(tmp_path, "x") == data


def test_hit_selectors_basic() -> None:
    html = "<html><body><h1>Hi</h1><pre><code>x</code></pre></body></html>"
    assert canary._hit_selectors(html, ["h1", "pre code"]) == ["h1", "pre code"]


def test_hit_selectors_miss() -> None:
    html = "<html><body></body></html>"
    assert canary._hit_selectors(html, ["h1", "pre code"]) == []


def test_check_one_offline_match(tmp_path: Path) -> None:
    html = "<html><body><h1>Title</h1><pre><code>x</code></pre></body></html>"
    _write_index(tmp_path, "demo", html)
    url = "https://demo.local/demo/index.html"
    baseline = {
        url: {
            "length": len(html),
            "selectors_hit": ["h1", "pre code"],
        }
    }
    entry = canary._check_one(
        "demo",
        url,
        repo=tmp_path,
        baseline=baseline,
        selectors=["h1", "pre code"],
        offline_root=tmp_path,
        tolerance=0.2,
    )
    assert entry.ok, entry.reason
    assert entry.reason == "ok"
    assert entry.actual_len == len(html)


def test_check_one_offline_regression(tmp_path: Path) -> None:
    html = "<html><body><h1>Title</h1></body></html>"  # missing <pre><code>
    _write_index(tmp_path, "demo", html)
    baseline = {
        "https://demo.local/demo/index.html": {
            "length": len(html),
            "selectors_hit": ["h1", "pre code"],  # selector now missing
        }
    }
    entry = canary._check_one(
        "demo",
        "https://demo.local/demo/index.html",
        repo=tmp_path,
        baseline=baseline,
        selectors=["h1", "pre code"],
        offline_root=tmp_path,
        tolerance=0.2,
    )
    assert not entry.ok
    assert "selector_missed" in entry.reason


def test_check_one_offline_length_regression(tmp_path: Path) -> None:
    html = "<html><body><h1>Title</h1><pre><code>x</code></pre></body></html>"
    _write_index(tmp_path, "demo", html)
    baseline = {
        "https://demo.local/demo/index.html": {
            "length": len(html) * 4,  # baseline claims 4x the real size
            "selectors_hit": ["h1", "pre code"],
        }
    }
    entry = canary._check_one(
        "demo",
        "https://demo.local/demo/index.html",
        repo=tmp_path,
        baseline=baseline,
        selectors=["h1", "pre code"],
        offline_root=tmp_path,
        tolerance=0.2,
    )
    assert not entry.ok
    assert "length_regressed" in entry.reason


def test_check_one_offline_missing_file(tmp_path: Path) -> None:
    entry = canary._check_one(
        "demo",
        "https://demo.local/missing.html",
        repo=tmp_path,
        baseline={},
        selectors=["h1"],
        offline_root=tmp_path,
        tolerance=0.2,
    )
    assert not entry.ok
    assert "no_response" in entry.reason or "http_None" in entry.reason


def test_run_with_no_targets(tmp_path: Path) -> None:
    exit_code, entries = canary.run(
        techs=[],
        all_techs=False,
        limit=5,
        out_path=tmp_path / "out.ndjson",
        update_baseline=False,
        offline=True,
        offline_root=tmp_path,
        tolerance=0.2,
        fail_fast=False,
        repo=tmp_path,
    )
    assert exit_code == 2
    assert entries == []


def test_run_offline_updates_baseline(tmp_path: Path) -> None:
    html = "<html><body><h1>Hello</h1><pre><code>code</code></pre></body></html>"
    _write_index(tmp_path, "demo", html)
    # No baseline yet.
    exit_code, _entries = canary.run(
        techs=["demo"],
        all_techs=False,
        limit=5,
        out_path=tmp_path / "out.ndjson",
        update_baseline=True,
        offline=True,
        offline_root=tmp_path,
        tolerance=0.2,
        fail_fast=False,
        repo=tmp_path,
    )
    assert exit_code == 0
    # Baseline should be written.
    baseline = canary._load_baseline(tmp_path, "demo")
    assert "https://demo.local/demo/index.html" in baseline


def test_main_cli_invocation(tmp_path: Path) -> None:
    """The CLI subcommand exits 0 when nothing regresses.

    Writes the baseline and the offline HTML to the real repo's
    ``bench/fixtures/_canary_test/`` tree (under a unique tech name
    so it doesn't collide with real fixtures), then runs the canary
    with ``--offline`` pointing at the test's own HTML.
    """
    repo = Path(__file__).resolve().parents[2]
    test_tech = "_canary_test_match"
    html = "<html><body><h1>Hello</h1></body></html>"
    # Offline HTML (under the URL-mapped path).
    offline_dir = tmp_path / test_tech
    offline_dir.mkdir(parents=True, exist_ok=True)
    (offline_dir / "index.html").write_text(html, encoding="utf-8")
    # Baseline at the repo's bench/fixtures path.
    bd = repo / "bench" / "fixtures" / test_tech
    bd.mkdir(parents=True, exist_ok=True)
    baseline = {
        f"https://{test_tech}.local/{test_tech}/index.html": {
            "length": len(html),
            "selectors_hit": ["h1"],
        }
    }
    (bd / "_canary_baseline.json").write_text(json.dumps(baseline, indent=2), encoding="utf-8")
    try:
        rc = canary.main(
            [
                test_tech,
                "--offline",
                "--offline-root",
                str(tmp_path),
                "--out",
                str(tmp_path / "out.ndjson"),
            ]
        )
        assert rc == 0
    finally:
        # Clean up so the test doesn't leave debris in the repo.
        (bd / "_canary_baseline.json").unlink(missing_ok=True)
        try:
            bd.rmdir()
        except OSError:
            pass


def test_main_cli_regression_exit_code(tmp_path: Path) -> None:
    repo = Path(__file__).resolve().parents[2]
    test_tech = "_canary_test_regress"
    html = "<html><body><h1>Hello</h1></body></html>"
    offline_dir = tmp_path / test_tech
    offline_dir.mkdir(parents=True, exist_ok=True)
    (offline_dir / "index.html").write_text(html, encoding="utf-8")
    bd = repo / "bench" / "fixtures" / test_tech
    bd.mkdir(parents=True, exist_ok=True)
    # Baseline claims 4x the real size - should trigger a regression.
    baseline = {
        f"https://{test_tech}.local/{test_tech}/index.html": {
            "length": len(html) * 4,
            "selectors_hit": ["h1"],
        }
    }
    (bd / "_canary_baseline.json").write_text(json.dumps(baseline, indent=2), encoding="utf-8")
    try:
        rc = canary.main(
            [
                test_tech,
                "--offline",
                "--offline-root",
                str(tmp_path),
            ]
        )
        assert rc == 1
    finally:
        (bd / "_canary_baseline.json").unlink(missing_ok=True)
        try:
            bd.rmdir()
        except OSError:
            pass


class _FakePath(type(canary.Path)):  # type: ignore[misc]
    """A subclass of :class:`pathlib.Path` whose ``parents[2]``
    returns the test's ``tmp_path`` instead of the real repo."""

    def __init__(self, *args: object, **kwargs: object) -> None:
        super().__init__(*args, **kwargs)


def _make_path_class(fake_repo: Path, real: type) -> type:
    return _FakePath
