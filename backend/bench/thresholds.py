"""Thresholds and regression detection for the bench harness.

Loaded from ``bench/thresholds.toml``. Each stage has a ``status`` of
``active`` (the harness enforces the regression) or ``pending`` (the
harness records the value but does not enforce anything).
"""

from __future__ import annotations

import tomllib  # type: ignore[no-redef]
from dataclasses import dataclass
from pathlib import Path
from typing import Any

DEFAULT_THRESHOLDS_PATH = Path(__file__).resolve().parent / "thresholds.toml"


@dataclass
class StageThreshold:
    name: str
    status: str  # "active" | "pending"
    phase: int | None
    baseline_items_per_s: float
    baseline_mb_per_s: float
    regression_pct: float
    min_samples: int
    metric: str = "items_per_s"  # "items_per_s" | "mb_per_s"


def load_thresholds(path: Path = DEFAULT_THRESHOLDS_PATH) -> dict[str, StageThreshold]:
    """Load thresholds from a TOML file. Missing file returns ``{}``."""
    if not path.exists():
        return {}
    with path.open("rb") as f:
        data = tomllib.load(f)
    out: dict[str, StageThreshold] = {}
    for stage, raw in data.items():
        if not isinstance(raw, dict):
            continue
        out[stage] = StageThreshold(
            name=stage,
            status=str(raw.get("status", "active")),
            phase=raw.get("phase"),
            baseline_items_per_s=float(raw.get("baseline_items_per_s", 0.0)),
            baseline_mb_per_s=float(raw.get("baseline_mb_per_s", 0.0)),
            regression_pct=float(raw.get("regression_pct", 20.0)),
            min_samples=int(raw.get("min_samples", 3)),
            metric=str(raw.get("metric", "items_per_s" if stage != "parse" else "mb_per_s")),
        )
    return out


def write_thresholds(
    thresholds: dict[str, StageThreshold], path: Path = DEFAULT_THRESHOLDS_PATH
) -> None:
    """Write a thresholds dict back to TOML."""
    lines: list[str] = []
    for stage, t in thresholds.items():
        lines.append(f"[{stage}]")
        lines.append(f"status = {t.status!r}")
        if t.phase is not None:
            lines.append(f"phase = {t.phase}")
        lines.append(f"metric = {t.metric!r}")
        lines.append(f"baseline_items_per_s = {t.baseline_items_per_s:.4f}")
        lines.append(f"baseline_mb_per_s = {t.baseline_mb_per_s:.4f}")
        lines.append(f"regression_pct = {t.regression_pct}")
        lines.append(f"min_samples = {t.min_samples}")
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def check_regression(
    threshold: StageThreshold,
    measured_items_per_s: float,
    measured_mb_per_s: float,
) -> str | None:
    """Return a human-readable regression message, or ``None`` if within budget.

    For ``parse`` the metric is ``mb_per_s``; for every other active
    stage it is ``items_per_s``. A run whose metric is below
    ``baseline * (1 - regression_pct/100)`` is a regression.
    """
    if threshold.status != "active":
        return None
    if threshold.metric == "mb_per_s":
        if threshold.baseline_mb_per_s <= 0:
            return None
        baseline = threshold.baseline_mb_per_s
        measured = measured_mb_per_s
    else:
        if threshold.baseline_items_per_s <= 0:
            return None
        baseline = threshold.baseline_items_per_s
        measured = measured_items_per_s
    floor = baseline * (1.0 - threshold.regression_pct / 100.0)
    if measured < floor:
        return (
            f"stage {threshold.name!r}: {threshold.metric}={measured:.2f} "
            f"< floor={floor:.2f} (baseline={baseline:.2f}, "
            f"regression_pct={threshold.regression_pct})"
        )
    return None


def stage_metric_value(result: dict[str, Any]) -> float:
    """Pick the canonical metric for a stage from a :class:`StageResult` dict.

    For fetch / write / e2e we use items_per_s. For parse we use mb_per_s.
    """
    stage = result.get("stage")
    if stage == "parse":
        return float(result.get("mb_per_s", 0.0))
    return float(result.get("items_per_s", 0.0))


def aggregate_stage_results(results: list[dict[str, Any]]) -> dict[str, dict[str, float]]:
    """Aggregate per-fixture results into per-stage totals.

    Returns a dict ``{stage: {items, bytes, duration_s, items_per_s, mb_per_s}}``
    where ``items_per_s`` and ``mb_per_s`` are computed from the totals
    (not the average of per-fixture rates).
    """
    out: dict[str, dict[str, float]] = {}
    for r in results:
        stage = r["stage"]
        cur = out.setdefault(
            stage,
            {"items": 0, "bytes": 0, "duration_s": 0.0, "items_per_s": 0.0, "mb_per_s": 0.0},
        )
        cur["items"] += int(r.get("items", 0))
        cur["bytes"] += int(r.get("bytes", 0))
        cur["duration_s"] += float(r.get("duration_s", 0.0))
    for _stage, cur in out.items():
        if cur["duration_s"] > 0:
            cur["items_per_s"] = cur["items"] / cur["duration_s"]
            cur["mb_per_s"] = (cur["bytes"] / (1024 * 1024)) / cur["duration_s"]
    return out


__all__ = [
    "StageThreshold",
    "load_thresholds",
    "write_thresholds",
    "check_regression",
    "stage_metric_value",
    "DEFAULT_THRESHOLDS_PATH",
]
