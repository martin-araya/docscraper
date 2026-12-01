"""Table to Mermaid conversion module.

Transforms tabular HTML and Markdown data into clean, valid Mermaid diagrams
(such as Mermaid block-beta grid diagrams and flowcharts) for rendering
in Markdown viewers, Notion, Obsidian, and web interfaces.
"""

from __future__ import annotations

import re
from collections.abc import Sequence


def _sanitize_cell(text: str) -> str:
    """Sanitize text inside a Mermaid node label to prevent syntax errors."""
    if not text:
        return "-"
    # Replace newlines with spaces
    cleaned = text.replace("\r\n", " ").replace("\n", " ").strip()
    # Normalize double quotes to single quotes
    cleaned = cleaned.replace('"', "'")
    # Simplify markdown links [label](url) -> label
    cleaned = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", cleaned)
    # Strip HTML tags
    cleaned = re.sub(r"<[^>]+>", "", cleaned)
    # Replace brackets and braces that could interfere with node delimiters
    cleaned = cleaned.replace("[", "(").replace("]", ")").replace("{", "(").replace("}", ")")
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    if len(cleaned) > 120:
        cleaned = cleaned[:117] + "..."
    return cleaned or "-"


def table_to_mermaid_block(
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
    caption: str | None = None,
) -> str:
    """Convert table headers and rows into a Mermaid block-beta grid diagram."""
    ncols = len(headers)
    if ncols == 0:
        if rows and len(rows[0]) > 0:
            ncols = max(len(r) for r in rows)
            headers = [f"Col {i + 1}" for i in range(ncols)]
        else:
            return ""

    lines: list[str] = ["```mermaid", "block-beta", f"columns {ncols}"]

    if caption:
        safe_caption = _sanitize_cell(caption)
        lines.append(f'  title["<b>{safe_caption}</b>"]')
        # Span across all columns if needed
        if ncols > 1:
            lines.append(f"  space:{ncols - 1}")

    # Emit headers
    for idx, h in enumerate(headers):
        safe_h = _sanitize_cell(h)
        lines.append(f'  h_{idx}["<b>{safe_h}</b>"]')

    # Emit rows
    for r_idx, row in enumerate(rows):
        for c_idx in range(ncols):
            val = row[c_idx] if c_idx < len(row) else "-"
            safe_val = _sanitize_cell(val)
            lines.append(f'  c_{r_idx}_{c_idx}["{safe_val}"]')

    lines.append("```")
    return "\n".join(lines)


def table_to_mermaid_flowchart(
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
    caption: str | None = None,
) -> str:
    """Convert a 2-column or mapping table into a Mermaid flowchart."""
    lines: list[str] = ["```mermaid", "flowchart LR"]
    if caption:
        safe_cap = _sanitize_cell(caption)
        lines.append(f'  subgraph Table ["{safe_cap}"]')
    else:
        lines.append('  subgraph Table ["Data Table"]')

    for r_idx, row in enumerate(rows):
        if len(row) >= 2:
            left = _sanitize_cell(row[0])
            right = _sanitize_cell(row[1])
            lines.append(f'    node_{r_idx}_a["{left}"] --> node_{r_idx}_b["{right}"]')
        elif len(row) == 1:
            left = _sanitize_cell(row[0])
            lines.append(f'    node_{r_idx}["{left}"]')

    lines.append("  end")
    lines.append("```")
    return "\n".join(lines)


def convert_table_to_mermaid(
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
    caption: str | None = None,
) -> str:
    """Universal converter: chooses optimal Mermaid representation for the table."""
    return table_to_mermaid_block(headers, rows, caption=caption)


def parse_and_convert_markdown_tables(markdown: str) -> str:
    """Find GFM markdown tables in text and prepend/augment them with Mermaid diagrams."""
    lines = markdown.splitlines()
    output: list[str] = []
    i = 0

    while i < len(lines):
        line = lines[i]
        # Check if line looks like a table header: starts and ends with |
        if (
            line.strip().startswith("|")
            and line.strip().endswith("|")
            and i + 1 < len(lines)
            and re.match(r"^\s*\|(?:\s*:?-+:?\s*\|)+\s*$", lines[i + 1])
        ):
            # Check if this table is already preceded by a mermaid block
            already_has_mermaid = False
            for lookback in range(len(output) - 1, -1, -1):
                prev = output[lookback].strip()
                if not prev:
                    continue
                if prev == "```":
                    # Check if this code block was a mermaid block
                    for inner in range(lookback - 1, max(-1, lookback - 100), -1):
                        if output[inner].strip() == "```mermaid":
                            already_has_mermaid = True
                            break
                        if output[inner].strip().startswith("```"):
                            break
                break

            # Parse header
            header_line = line.strip()
            headers = [c.strip() for c in header_line.strip("|").split("|")]
            i += 2  # skip header and separator line

            rows: list[list[str]] = []
            while (
                i < len(lines)
                and lines[i].strip().startswith("|")
                and lines[i].strip().endswith("|")
            ):
                row_cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(row_cells)
                i += 1

            if not already_has_mermaid:
                # Convert to Mermaid
                mermaid_block = convert_table_to_mermaid(headers, rows)
                if mermaid_block:
                    output.append(mermaid_block)
                    output.append("")

            # Also output the original markdown table
            output.append(header_line)
            output.append("|" + "|".join("---" for _ in headers) + "|")
            for r in rows:
                output.append("| " + " | ".join(r) + " |")
            output.append("")
        else:
            output.append(line)
            i += 1

    return "\n".join(output)


__all__ = [
    "table_to_mermaid_block",
    "table_to_mermaid_flowchart",
    "convert_table_to_mermaid",
    "parse_and_convert_markdown_tables",
]
