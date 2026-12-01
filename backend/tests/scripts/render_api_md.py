"""Render ``docs/api.md`` from ``tests/snapshots/openapi.json``.

Generates a Markdown table of the API routes (path, method, summary,
auth) plus a "Quickstart" section with example ``curl`` commands for
the most-used endpoints. Run via ``just docs``.

The snapshot is the source of truth (Fase 26); this script just
re-formats it for human consumption.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _render_endpoint(method: str, path: str, op: dict, public: bool) -> str:
    summary = op.get("summary") or f"{method.upper()} {path}"
    tags = ", ".join(op.get("tags") or [])
    tag_block = f"  - **Tags:** {tags}\n" if tags else ""
    auth = "no" if public else "yes"
    return (
        f"### `{method.upper()} {path}`\n"
        f"\n"
        f"- **Summary:** {summary}\n"
        f"{tag_block}"
        f"- **Auth required:** {auth}\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--stdout",
        action="store_true",
        help="Print to stdout instead of writing docs/api.md",
    )
    args = parser.parse_args()

    repo = Path(__file__).resolve().parent.parent.parent
    snap = repo / "tests" / "snapshots" / "openapi.json"
    if not snap.exists():
        print(
            f"missing {snap}; regenerate with DOCSCRAPER_UPDATE_OPENAPI_SNAPSHOT=1", file=sys.stderr
        )
        return 1
    spec = json.loads(snap.read_text())
    info = spec.get("info", {})
    paths = spec.get("paths", {})

    public_paths = {"/health", "/ready", "/docs", "/openapi.json", "/favicon.ico"}

    lines: list[str] = []
    lines.append(f"# {info.get('title', 'docscraper API')}")
    lines.append("")
    if info.get("description"):
        lines.append(info["description"])
        lines.append("")
    if info.get("version"):
        lines.append(f"**Version:** `{info['version']}`")
        lines.append("")

    lines.append("## Endpoints")
    lines.append("")
    lines.append("| Method | Path | Auth |")
    lines.append("|--------|------|------|")
    for path in sorted(paths):
        for method, op in sorted(paths[path].items()):
            public = path in public_paths
            auth = "no" if public else "yes"
            op.get("summary") or ""
            lines.append(f"| `{method.upper()}` | `{path}` | {auth} |")
    lines.append("")

    lines.append("## Detailed reference")
    lines.append("")
    for path in sorted(paths):
        for method, op in sorted(paths[path].items()):
            public = path in public_paths
            lines.append(_render_endpoint(method, path, op, public))
            lines.append("")

    lines.append("## Quickstart")
    lines.append("")
    lines.append("```bash")
    lines.append("# Create a run (idempotent via Idempotency-Key).")
    lines.append("curl -X POST http://127.0.0.1:8080/v1/runs \\")
    lines.append('  -H "Authorization: Bearer $DOCSCRAPER_API_TOKEN" \\')
    lines.append('  -H "Content-Type: application/json" \\')
    lines.append('  -d \'{"tech": "actix", "version": "4.0"}\'')
    lines.append("")
    lines.append("# Watch the events (SSE).")
    lines.append("curl -N http://127.0.0.1:8080/v1/runs/<run_id>/events \\")
    lines.append('  -H "Authorization: Bearer $DOCSCRAPER_API_TOKEN"')
    lines.append("")
    lines.append("# Download the corpus as a ZIP.")
    lines.append("curl -OJ http://127.0.0.1:8080/v1/corpus/actix/4.0 \\")
    lines.append('  -H "Authorization: Bearer $DOCSCRAPER_API_TOKEN"')
    lines.append("```")
    lines.append("")

    output = "\n".join(lines)
    if args.stdout:
        print(output)
        return 0
    target = repo / "docs" / "api.md"
    target.write_text(output, encoding="utf-8")
    print(f"wrote {target} ({len(paths)} paths)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
