"""Per-stage result and runner types for the bench harness."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class FixtureRef:
    """Reference to a fixture file used by a stage."""

    name: str
    url_path: str  # path under the local server, e.g. "static_small/page.html"
    local_path: Path
    size_bytes: int

    @classmethod
    def from_path(cls, name: str, local_path: Path, url_path: str | None = None) -> FixtureRef:
        return cls(
            name=name,
            url_path=url_path or local_path.name,
            local_path=local_path,
            size_bytes=local_path.stat().st_size,
        )


@dataclass
class StageResult:
    """One stage's measured performance against a single fixture."""

    stage: str
    fixture: str
    items: int
    bytes: int
    duration_s: float
    p50_ms: float
    p95_ms: float
    p99_ms: float
    min_ms: float
    median_ms: float
    max_ms: float
    items_per_s: float
    mb_per_s: float
    rss_start_kb: int
    rss_end_kb: int
    rss_delta_kb: int
    extra: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class BenchReport:
    """The full result of a bench run."""

    started_at: str
    duration_s: float
    python_version: str
    platform: str
    cpu_count: int
    results: list[StageResult] = field(default_factory=list)

    def by_stage(self, stage: str) -> list[StageResult]:
        return [r for r in self.results if r.stage == stage]

    def to_dict(self) -> dict[str, Any]:
        return {
            "started_at": self.started_at,
            "duration_s": self.duration_s,
            "python_version": self.python_version,
            "platform": self.platform,
            "cpu_count": self.cpu_count,
            "results": [r.to_dict() for r in self.results],
        }


def discover_fixtures(fixtures_root: Path) -> list[FixtureRef]:
    """Return all HTML fixtures under ``fixtures_root``, in deterministic order.

    Each profile contributes one :class:`FixtureRef` per HTML file
    found recursively. The ``url_path`` is the path relative to the
    fixtures root so the local server can serve it at a stable URL.
    """
    out: list[FixtureRef] = []
    for profile_dir in sorted(p for p in fixtures_root.iterdir() if p.is_dir()):
        for html_path in sorted(profile_dir.rglob("*.html")):
            rel = html_path.relative_to(fixtures_root)
            out.append(
                FixtureRef(
                    name=rel.as_posix(),
                    url_path=rel.as_posix(),
                    local_path=html_path,
                    size_bytes=html_path.stat().st_size,
                )
            )
    return out


def aggregate_by_stage(
    results: Sequence[StageResult],
) -> Iterable[tuple[str, list[StageResult]]]:
    """Group results by stage name, preserving first-seen order."""
    seen: dict[str, list[StageResult]] = {}
    for r in results:
        seen.setdefault(r.stage, []).append(r)
    yield from seen.items()


__all__ = [
    "FixtureRef",
    "StageResult",
    "BenchReport",
    "discover_fixtures",
    "aggregate_by_stage",
]
