"""Mintlify / OpenRouter OpenAPI reference markdown cleanup."""

from __future__ import annotations

import re

_TAB_LABEL_LANGUAGES: dict[str, str] = {
    "curl": "bash",
    "shell": "bash",
    "bash": "bash",
    "python": "python",
    "javascript": "javascript",
    "js": "javascript",
    "typescript": "typescript",
    "ts": "typescript",
    "json": "json",
    "php": "php",
    "go": "go",
    "golang": "go",
    "ruby": "ruby",
    "java": "java",
}


def infer_language_from_content(
    lines: list[str],
    *,
    tab_label: str | None = None,
) -> str | None:
    """Best-effort fence language when Mintlify omits ``language-*`` classes."""
    if tab_label:
        label = tab_label.strip().lower()
        for key, lang in _TAB_LABEL_LANGUAGES.items():
            if key in label:
                return lang

    sample = "\n".join(lines[:25]).strip()
    if not sample:
        return None
    first = lines[0].strip() if lines else ""
    if first.startswith("curl ") or sample.startswith("curl "):
        return "bash"
    if first.startswith("from ") and " import " in sample[:200]:
        return "python"
    if first.startswith("import ") and not first.startswith(("import {", "import type")):
        return "python"
    if first.startswith("import {"):
        return "javascript"
    if first.startswith("import type"):
        return "typescript"
    if first.startswith(
        (
            "export ",
            "npm ",
            "pnpm ",
            "yarn ",
            "npx ",
            "uv ",
            "pip ",
            "brew ",
            "sudo ",
            "git ",
            "docker ",
            "kubectl ",
        )
    ):
        return "bash"
    if first.startswith("await polar."):
        return "javascript"
    if re.match(r"^[A-Za-z_]\w*\s*=\s*polar\.", first) or first.startswith("polar."):
        return "python"
    if (
        first.startswith("use Illuminate")
        or "Route::" in sample[:300]
        or "$request->" in sample[:300]
        or re.match(r"^\$[A-Za-z_]\w*\s*=", first)
    ):
        return "php"
    if first.startswith(("echo ", "polar ", "claude ", "bun ")) or ">>" in first:
        return "bash"
    if re.match(r"^[a-z][\w.-]*\s+.*\s--[A-Za-z]", first):
        return "bash"
    if first.startswith("for await ("):
        return "javascript"
    if re.match(r"^for\s+.+\s+in\s+.+:\s*$", first):
        return "python"
    if first.startswith("<?php") or "<?php" in sample[:50]:
        return "php"
    if (
        first.startswith("use Illuminate")
        or "Route::" in sample[:300]
        or "$request->" in sample[:300]
        or re.match(r"^\$[A-Za-z_]\w*\s*=", first)
        or ("$" in sample[:200] and "->" in sample[:200])
        or first.startswith(("if ($", "foreach ($"))
    ):
        return "php"
    if "curl " in sample[:200]:
        return "bash"
    if first.startswith("import requests") or "import requests" in sample[:200]:
        return "python"
    if first.startswith("const ") or "fetch(" in sample or "JSON.stringify" in sample:
        return "javascript"
    if first.startswith("package main") or "func main()" in sample:
        return "go"
    if first.startswith("require ") and ("net/http" in sample or "URI(" in sample):
        return "ruby"
    if "Unirest.post" in sample or "HttpResponse" in sample:
        return "java"
    stripped = sample.lstrip()
    if stripped.startswith("{"):
        # JSON keys are quoted; JS/TS object keys are usually bare.
        if re.search(r'^\s*[\{\[]?\s*"[^"]+"\s*:', sample, re.MULTILINE):
            return "json"
        return "javascript"
    if stripped.startswith("["):
        return "json"
    return None


def postprocess_mintlify_markdown(md: str) -> str:
    """Fix common Mintlify OpenAPI reference conversion artifacts."""
    if not md.strip():
        return md

    lines = md.splitlines()
    title = lines[0].strip() if lines else ""
    cutoff = _find_openapi_duplicate_cutoff(lines, title)
    if cutoff is not None:
        lines = lines[:cutoff]

    out = "\n".join(lines)
    out = re.sub(r"^(#{1,6})\s+\[\]\([^)]*\)\s*", r"\1 ", out, flags=re.MULTILINE)
    out = _retag_generic_code_fences(out)
    return out.rstrip() + "\n"


def _retag_generic_code_fences(md: str) -> str:
    """Upgrade `` ```text `` blocks when body matches a known language."""
    out_lines: list[str] = []
    i = 0
    raw_lines = md.splitlines()
    fence_re = re.compile(r"^```(\w*)\s*$")
    in_fence = False
    while i < len(raw_lines):
        line = raw_lines[i]
        m = fence_re.match(line)
        if not m:
            out_lines.append(line)
            i += 1
            continue
        if in_fence:
            # Closing fence for a block we already copied verbatim.
            out_lines.append(line)
            in_fence = False
            i += 1
            continue
        lang = m.group(1)
        if lang not in ("", "text", "plaintext"):
            out_lines.append(line)
            in_fence = True
            i += 1
            continue
        body: list[str] = []
        i += 1
        while i < len(raw_lines) and not fence_re.match(raw_lines[i]):
            body.append(raw_lines[i])
            i += 1
        inferred = infer_language_from_content(body) or lang or "text"
        if inferred in ("", "plaintext"):
            inferred = "text"
        out_lines.append(f"```{inferred}")
        out_lines.extend(body)
        if i < len(raw_lines):
            out_lines.append(raw_lines[i])
            i += 1
        in_fence = False
    return "\n".join(out_lines)


def _find_openapi_duplicate_cutoff(lines: list[str], title: str) -> int | None:
    """Drop the second copy of an OpenAPI playground (after HTTP error samples)."""
    if not title or len(lines) < 15:
        return None
    min_pos = max(5, len(lines) // 6)
    for i in range(min_pos, len(lines) - 6):
        if lines[i].strip() != "POST" or lines[i + 1].strip() != "/":
            continue
        tail = "\n".join(lines[i : i + 15])
        if title in tail:
            return i
    return None


__all__ = ["infer_language_from_content", "postprocess_mintlify_markdown"]
