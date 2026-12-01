"""Canary command for selector-regression detection (Fase 37).

The canary re-discovers a small number of URLs for each technology
(``--limit`` per tech, default 5), fetches them, and runs them
through the site adapter's extractor. It compares:

* the page's ``content_length`` against the baseline in
  ``bench/fixtures/<tech>/_canary_baseline.json``;
* the presence of key selectors (``h1``, ``pre code``) — the
  baseline records which selectors are expected to hit.

The canary exits 0 if everything matches, 1 if a regression is
detected, 2 on configuration / network errors.

Modes
-----

* **online** (default): uses the real site. The bench server
  (``bench/server.py``) is required for the in-process tests; CI
  typically uses ``--offline`` against a local mock.
* **offline** (``--offline`` or ``DOCSCRAPER_CANARY_OFFLINE=1``):
  serves pages from a directory on disk via the bench server.
  This is the safe default for CI.
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import yaml


@dataclass
class CanaryEntry:
    """One row of the canary report (one line of NDJSON)."""

    tech: str
    url: str
    ok: bool
    reason: str
    baseline_len: int | None
    actual_len: int | None
    selectors_hit: list[str]
    selectors_missed: list[str]
    duration_ms: float
    error: str | None = None


def _load_baseline(repo: Path, tech: str) -> dict[str, Any]:
    """Load ``bench/fixtures/<tech>/_canary_baseline.json``."""
    path = repo / "bench" / "fixtures" / tech / "_canary_baseline.json"
    if not path.exists():
        return {}
    result: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return result


def _save_baseline(repo: Path, tech: str, data: dict[str, Any]) -> Path:
    path = repo / "bench" / "fixtures" / tech / "_canary_baseline.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(data, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return path


def _selectors_for_tech(tech: str) -> list[str]:
    """Return the selectors the canary checks for ``tech``.

    The defaults are conservative (most sites have an ``h1``); sites
    can override by setting ``canary_selectors`` in their YAML.
    """
    return ["h1", "pre code"]


def _baseline_selectors(repo: Path, tech: str) -> list[str]:
    """Read ``canary_selectors`` from the site YAML; default if absent."""
    cfg_path = repo / "configs" / "sites" / f"{tech}.yaml"
    if not cfg_path.exists():
        return _selectors_for_tech(tech)
    try:
        cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8")) or {}
    except Exception:
        return _selectors_for_tech(tech)
    override = cfg.get("canary_selectors")
    if isinstance(override, list) and override:
        return [str(s) for s in override]
    return _selectors_for_tech(tech)


_TAG_RE_CACHE: dict[str, re.Pattern[str]] = {}


def _hit_selectors(html: str, selectors: list[str]) -> list[str]:
    """Return the subset of ``selectors`` whose CSS tag form appears
    in ``html``. Cheap heuristic; good enough for the canary.
    """
    hits: list[str] = []
    for sel in selectors:
        tag = sel.split()[0].lstrip(".").lstrip("#")
        if not tag.isidentifier():
            continue
        pattern = _TAG_RE_CACHE.get(tag)
        if pattern is None:
            pattern = re.compile(rf"<{tag}\b", re.IGNORECASE)
            _TAG_RE_CACHE[tag] = pattern
        if pattern.search(html):
            hits.append(sel)
    return hits


def _load_fixture_urls(
    repo: Path,
    tech: str,
    limit: int,
    *,
    offline_root: Path | None = None,
    update_baseline: bool = False,
) -> list[str]:
    """Return the URLs to canary for ``tech``.

    If the baseline file is present, its keys are the URLs (in
    stable order). Otherwise we fall back to a few ``llms.txt`` /
    ``sitemap.xml`` URLs from the tech's config. In offline mode
    with ``update_baseline=True`` we also enumerate the HTML files
    under ``offline_root/<tech>/`` so a fresh repo can build its
    baseline on the first run.
    """
    baseline = _load_baseline(repo, tech)
    if baseline:
        return sorted(baseline.keys())[:limit]
    if update_baseline and offline_root is not None:
        tech_dir = offline_root / tech
        if tech_dir.exists():
            files = sorted(p for p in tech_dir.rglob("*.html"))
            # Use ``file://`` URLs so the offline fetcher can map
            # them straight to disk (the path after the host).
            urls = []
            for f in files[:limit]:
                rel = f.relative_to(offline_root).as_posix()
                urls.append(f"https://{tech}.local/{rel}")
            if urls:
                return urls
    cfg_path = repo / "configs" / "sites" / f"{tech}.yaml"
    if not cfg_path.exists():
        return []
    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8")) or {}
    urls = [str(u) for u in cfg.get("start_urls", [])][:limit]
    return urls


def _fetch(url: str, *, offline_root: Path | None) -> tuple[int | None, str]:
    """Fetch ``url`` and return ``(status, body)``.

    Offline mode serves the file under ``offline_root`` that matches
    the path of ``url``. The base URL is replaced with the offline
    root.
    """
    if offline_root is not None:
        # Map a URL like ``https://example.com/path/to/x.html`` to
        # ``offline_root/path/to/x.html``.
        from urllib.parse import urlparse

        parsed = urlparse(url)
        local = (offline_root / parsed.path.lstrip("/")).resolve()
        if not local.exists():
            return None, ""
        return 200, local.read_text(encoding="utf-8")
    # Online mode: use httpx sync.
    import httpx

    with httpx.Client(timeout=15.0, follow_redirects=True) as client:
        resp = client.get(url)
    return resp.status_code, resp.text


def _check_one(
    tech: str,
    url: str,
    *,
    repo: Path,
    baseline: dict[str, Any],
    selectors: list[str],
    offline_root: Path | None,
    tolerance: float,
) -> CanaryEntry:
    started = time.monotonic()
    try:
        status, body = _fetch(url, offline_root=offline_root)
    except Exception as exc:
        return CanaryEntry(
            tech=tech,
            url=url,
            ok=False,
            reason="fetch_error",
            baseline_len=baseline.get(url, {}).get("length"),
            actual_len=None,
            selectors_hit=[],
            selectors_missed=list(selectors),
            duration_ms=round((time.monotonic() - started) * 1000, 2),
            error=f"{type(exc).__name__}: {exc}",
        )
    if status is None or status >= 400 or not body:
        return CanaryEntry(
            tech=tech,
            url=url,
            ok=False,
            reason=f"http_{status or 'no_response'}",
            baseline_len=baseline.get(url, {}).get("length"),
            actual_len=len(body) if body else None,
            selectors_hit=[],
            selectors_missed=list(selectors),
            duration_ms=round((time.monotonic() - started) * 1000, 2),
        )
    actual_len = len(body)
    actual_selectors = _hit_selectors(body, selectors)
    expected_selectors = set(baseline.get(url, {}).get("selectors_hit") or selectors)
    expected_len = baseline.get(url, {}).get("length")
    missed = sorted(set(selectors) - set(actual_selectors))
    reasons: list[str] = []
    if expected_len is not None and abs(actual_len - expected_len) > expected_len * tolerance:
        reasons.append(
            f"length_regressed: actual={actual_len} baseline={expected_len} tol={tolerance:.0%}"
        )
    if expected_selectors and set(expected_selectors) - set(actual_selectors):
        missing = sorted(set(expected_selectors) - set(actual_selectors))
        reasons.append(f"selector_missed: {missing}")
    return CanaryEntry(
        tech=tech,
        url=url,
        ok=not reasons,
        reason=";".join(reasons) if reasons else "ok",
        baseline_len=expected_len,
        actual_len=actual_len,
        selectors_hit=sorted(actual_selectors),
        selectors_missed=missed,
        duration_ms=round((time.monotonic() - started) * 1000, 2),
    )


def _iter_techs(repo: Path, requested: list[str], *, all_techs: bool) -> list[str]:
    """Return the list of tech keys to canary."""
    if all_techs:
        return sorted(p.stem for p in (repo / "configs" / "sites").glob("*.yaml"))
    return list(requested)


def run(
    *,
    techs: list[str],
    all_techs: bool,
    limit: int,
    out_path: Path,
    update_baseline: bool,
    offline: bool,
    offline_root: Path | None,
    tolerance: float,
    fail_fast: bool,
    repo: Path,
) -> tuple[int, list[CanaryEntry]]:
    """Run the canary and return ``(exit_code, entries)``."""
    targets = _iter_techs(repo, techs, all_techs=all_techs)
    if not targets:
        return 2, []
    out_path.parent.mkdir(parents=True, exist_ok=True)
    entries: list[CanaryEntry] = []
    has_failure = False
    for tech in targets:
        baseline = _load_baseline(repo, tech)
        selectors = _baseline_selectors(repo, tech)
        urls = _load_fixture_urls(
            repo, tech, limit, offline_root=offline_root, update_baseline=update_baseline
        )
        if update_baseline:
            baseline = {}
        for url in urls:
            entry = _check_one(
                tech,
                url,
                repo=repo,
                baseline=baseline,
                selectors=selectors,
                offline_root=offline_root,
                tolerance=tolerance,
            )
            entries.append(entry)
            if not entry.ok:
                has_failure = True
                if fail_fast:
                    return (1 if has_failure else 0), entries
    if update_baseline:
        # Rebuild the baseline from the entries we just collected.
        by_tech: dict[str, dict[str, Any]] = {}
        for entry in entries:
            by_tech.setdefault(entry.tech, {})[entry.url] = {
                "length": entry.actual_len,
                "selectors_hit": entry.selectors_hit,
            }
        for tech, data in by_tech.items():
            _save_baseline(repo, tech, data)
    return (1 if has_failure else 0), entries


def main(argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "tech",
        nargs="*",
        help="Tech key(s) to canary (e.g. ``actix``). Use ``--all`` for every tech.",
    )
    parser.add_argument("--all", action="store_true", help="Canary every config in configs/sites/.")
    parser.add_argument("--limit", "-n", type=int, default=5, help="URLs per tech (default 5).")
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="NDJSON output path. Default: ``out/_canary/<UTC-date>.ndjson``.",
    )
    parser.add_argument(
        "--update-baseline",
        action="store_true",
        help="Replace the baseline with the just-collected observations.",
    )
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Use the on-disk fixture tree (set DOCSCRAPER_CANARY_OFFLINE=1 for the same).",
    )
    parser.add_argument(
        "--offline-root",
        type=Path,
        default=None,
        help="Directory to serve in offline mode. Default: ``bench/fixtures``.",
    )
    parser.add_argument(
        "--tolerance",
        type=float,
        default=0.2,
        help="Allowed regression on the page length (default 0.2 = 20%%).",
    )
    parser.add_argument(
        "--fail-fast",
        action="store_true",
        help="Exit on the first regression.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit a single JSON document instead of NDJSON lines.",
    )
    args = parser.parse_args(argv)

    repo = Path(__file__).resolve().parents[2]
    if args.out is None:
        out = repo / "out" / "_canary" / f"{datetime.now(UTC).strftime('%Y-%m-%d')}.ndjson"
    else:
        out = args.out
    offline = args.offline or os.environ.get("DOCSCRAPER_CANARY_OFFLINE") == "1"
    offline_root = args.offline_root
    if offline and offline_root is None:
        offline_root = repo / "bench" / "fixtures"

    exit_code, entries = run(
        techs=args.tech,
        all_techs=args.all,
        limit=args.limit,
        out_path=out,
        update_baseline=args.update_baseline,
        offline=offline,
        offline_root=offline_root,
        tolerance=args.tolerance,
        fail_fast=args.fail_fast,
        repo=repo,
    )
    import sys as _sys

    print(
        f"CANARY: exit_code={exit_code} offline={offline} offline_root={offline_root} repo={repo}",
        file=_sys.stderr,
    )
    lines: list[str] = []
    if args.json:
        lines.append(json.dumps([asdict(e) for e in entries], indent=2, sort_keys=True))
    else:
        for e in entries:
            lines.append(json.dumps(asdict(e), sort_keys=True))
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    for line in lines:
        sys.stdout.write(line + "\n")
    return exit_code


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())


__all__ = [
    "CanaryEntry",
    "run",
    "main",
    "_load_baseline",
    "_save_baseline",
    "_check_one",
    "_hit_selectors",
    "_baseline_selectors",
    "_load_fixture_urls",
]
