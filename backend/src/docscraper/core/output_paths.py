"""Resolve stored page paths against the configured output directory.

The ``pages.markdown_path``/``file_path`` columns are written by
different code paths over time:

* relative to the process CWD, including the ``out/`` prefix
  (``out/emdash/adhoc/guides/index.md``) — the real worker/CLI path;
* relative to ``settings.output_dir`` (``emdash/adhoc/guides/index.md``);
* absolute.

Exporters and ZIP builders must accept all three. These helpers try
the candidates in a deterministic order and return the first file that
exists, plus its path relative to ``output_dir``.
"""

from __future__ import annotations

import contextlib
from pathlib import Path


def resolve_output_file(output_dir: Path, raw: str | Path | None) -> Path | None:
    """Return the on-disk file for a stored path, or ``None`` if missing."""
    if raw is None:
        return None
    raw_str = str(raw).strip()
    if not raw_str:
        return None
    path = Path(raw_str)
    candidates: list[Path] = []
    if path.is_absolute():
        candidates.append(path)
    else:
        candidates.append(path)
        candidates.append(output_dir / path)
        with contextlib.suppress(OSError, ValueError):
            candidates.append(output_dir / path.resolve().relative_to(output_dir.resolve()))
    seen: set[str] = set()
    for candidate in candidates:
        key = str(candidate)
        if key in seen:
            continue
        seen.add(key)
        try:
            if candidate.is_file():
                return candidate
        except OSError:
            continue
    return None


def output_relative(output_dir: Path, raw: str | Path | None) -> Path | None:
    """Return ``raw`` relative to ``output_dir``, or ``None`` if outside it."""
    if raw is None:
        return None
    raw_str = str(raw).strip()
    if not raw_str:
        return None
    path = Path(raw_str)
    resolved_out = output_dir.resolve()
    candidates = [path] if path.is_absolute() else [path, resolved_out / path]
    for candidate in candidates:
        try:
            return Path(candidate.resolve().relative_to(resolved_out).as_posix())
        except (OSError, ValueError):
            continue
    return None


def corpus_relative(
    output_dir: Path,
    raw: str | Path | None,
    tech: str,
    version: str,
) -> Path | None:
    """Return ``raw`` relative to ``output_dir/{tech}/{version}`` when possible."""
    rel = output_relative(output_dir, raw)
    if rel is None:
        return None
    prefix = Path(tech) / version
    try:
        return rel.relative_to(prefix)
    except ValueError:
        return rel


__all__ = ["corpus_relative", "output_relative", "resolve_output_file"]
