"""Render ``docs/api-tuning.md`` from ``bench/results/latest.json``.

This is the helper for ``just docs``. The script is intentionally
simple — it reads the JSON the bench stage writes and emits a
Markdown table that can be pasted into ``docs/api-tuning.md``.

The doc itself is hand-curated (with conclusions, hardware info,
risk register) and the table is the only part that is regenerated.
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path


def main() -> int:
    repo = Path(__file__).resolve().parent.parent.parent
    src = repo / "bench" / "results" / "latest.json"
    if not src.exists():
        print(f"missing {src}; run `just bench-api` first", file=sys.stderr)
        return 1
    data = json.loads(src.read_text())
    by_stage: dict[str, list[dict]] = defaultdict(list)
    for r in data["results"]:
        by_stage[r["stage"]].append(r)
    for stage in sorted(by_stage):
        print(f"### {stage}")
        print()
        print("| combo | rps | p50 ms | p95 ms | p99 ms | err % |")
        print("|-------|----:|-------:|-------:|-------:|------:|")
        for r in sorted(by_stage[stage], key=lambda x: x["fixture"]):
            extra = r.get("extra", {})
            print(
                f"| {r['fixture']} | {r['items_per_s']:.0f} | "
                f"{r['p50_ms']:.2f} | {r['p95_ms']:.2f} | {r['p99_ms']:.2f} | "
                f"{extra.get('error_rate', 0):.1f} |"
            )
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
