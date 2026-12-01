"""Run-to-run diff for the corpus.

The diff is computed against the ``pages`` table, comparing the rows
associated with two runs by their natural key
``(tech, version, source_url)``. It produces:

* ``added`` — pages that exist for ``run_b`` but not ``run_a``
* ``removed`` — pages that exist for ``run_a`` but not ``run_b``
  (the corpus is not deleted; only the per-run row is missing)
* ``modified`` — pairs whose ``content_hash`` differs
* ``unchanged_count`` — number of pages that match in both runs
"""

from __future__ import annotations

import sqlite3
from collections.abc import Iterable
from dataclasses import dataclass, field

from docscraper.core.models import Page
from docscraper.store.connection import Store
from docscraper.store.pages import _row_to_page


def _rows_to_pages(rows: Iterable[sqlite3.Row]) -> list[Page]:
    return [_row_to_page(r) for r in rows]


@dataclass
class RunDiff:
    """Diff result between two runs."""

    run_a: str
    run_b: str
    added: list[Page] = field(default_factory=list)
    removed: list[Page] = field(default_factory=list)
    modified: list[tuple[Page, Page]] = field(default_factory=list)
    unchanged_count: int = 0

    @property
    def changed_count(self) -> int:
        return len(self.added) + len(self.removed) + len(self.modified)


def diff_runs(store: Store, run_a: str, run_b: str) -> RunDiff:
    """Return the per-page diff between ``run_a`` and ``run_b``.

    Requires SQLite >= 3.39 for ``FULL OUTER JOIN``. The docscraper
    runtime (Python 3.12) ships SQLite >= 3.50, so this is always
    available.
    """
    diff = RunDiff(run_a=run_a, run_b=run_b)
    rows = store.fetchall(
        "SELECT * FROM pages WHERE run_id IN (?, ?)",
        (run_a, run_b),
    )
    a_by_key: dict[tuple[str, str, str], Page] = {}
    b_by_key: dict[tuple[str, str, str], Page] = {}
    for page in _rows_to_pages(rows):
        key = (page.tech, page.version, str(page.source_url))
        if page.run_id == run_a:
            a_by_key[key] = page
        elif page.run_id == run_b:
            b_by_key[key] = page
    keys = set(a_by_key) | set(b_by_key)
    for key in keys:
        a = a_by_key.get(key)
        b = b_by_key.get(key)
        if a is None and b is not None:
            diff.added.append(b)
        elif a is not None and b is None:
            diff.removed.append(a)
        elif a is not None and b is not None:
            if a.content_hash != b.content_hash:
                diff.modified.append((a, b))
            else:
                diff.unchanged_count += 1
    diff.added.sort(key=lambda p: (p.order, str(p.source_url)))
    diff.removed.sort(key=lambda p: (p.order, str(p.source_url)))
    diff.modified.sort(key=lambda pair: (pair[0].order, str(pair[0].source_url)))
    return diff


__all__ = ["RunDiff", "diff_runs"]
