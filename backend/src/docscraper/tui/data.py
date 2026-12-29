"""Read-only queries behind the TUI screens.

Every function opens and closes its own store, so screens can call them
from worker threads.
"""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from docscraper.core.models import Run, RunStatus, utcnow
from docscraper.core.output_paths import output_relative, resolve_output_file
from docscraper.core.progress import RunProgress, calculate_run_progress
from docscraper.crawl.recorder import crawl_info
from docscraper.store import Store

ACTIVE = (RunStatus.QUEUED, RunStatus.RUNNING)
_NOT_CORPUS = {"_errors", "runs", "discovered"}


@contextmanager
def open_store(db_path: Path) -> Iterator[Store]:
    store = Store.open(db_path)
    try:
        yield store
    finally:
        store.close()


@dataclass(frozen=True)
class RunRow:
    """One line of the run history."""

    id: str
    kind: str
    title: str
    status: str
    active: bool
    done: int
    total: int
    failed: int
    started: datetime
    seconds: float


def describe_run(run: Run) -> tuple[str, str]:
    """Return ``(kind, title)`` for a run."""
    info = crawl_info(run)
    if info is not None:
        return "Rastreo", info.seed_url
    if (run.config_ref or "").startswith("source_type="):
        name = (run.config_ref or "").partition(";name=")[2]
        return "Lista", name or run.tech
    return "Pipeline", f"{run.tech} {run.version}"


def status_label(status: RunStatus, ok: int) -> str:
    if status is RunStatus.FAILED:
        return "con fallos" if ok else "fallida"
    return {
        RunStatus.QUEUED: "en cola",
        RunStatus.RUNNING: "en curso",
        RunStatus.SUCCEEDED: "completada",
        RunStatus.CANCELLED: "cancelada",
    }[status]


def list_runs(db_path: Path, limit: int = 200) -> list[RunRow]:
    """Newest runs first, with their page counts."""
    with open_store(db_path) as store:
        runs = store.runs.list(limit=limit)
        if not runs:
            return []
        marks = ",".join("?" * len(runs))
        counts: dict[str, dict[str, int]] = {}
        for row in store.fetchall(
            f"SELECT run_id, status, COUNT(*) AS n FROM pages WHERE run_id IN ({marks}) "
            "GROUP BY run_id, status",
            tuple(run.id for run in runs),
        ):
            counts.setdefault(str(row["run_id"]), {})[str(row["status"])] = int(row["n"])
    rows: list[RunRow] = []
    for run in runs:
        pages = counts.get(run.id, {})
        total = sum(pages.values())
        begin = run.started_at or run.created_at
        end = run.finished_at or (utcnow() if run.status in ACTIVE else run.updated_at)
        kind, title = describe_run(run)
        rows.append(
            RunRow(
                id=run.id,
                kind=kind,
                title=title,
                status=status_label(run.status, pages.get("scraped", 0)),
                active=run.status in ACTIVE,
                done=total - pages.get("pending", 0) - pages.get("cancelled", 0),
                total=total,
                failed=pages.get("failed", 0),
                started=begin,
                seconds=max(0.0, (end - begin).total_seconds()),
            )
        )
    return rows


@dataclass(frozen=True)
class RunDetail:
    """Everything the run screen shows about one run."""

    row_title: str
    progress: RunProgress
    failures: list[tuple[str, str]]
    log_path: Path


def run_detail(db_path: Path, output_dir: Path, run_id: str) -> RunDetail | None:
    with open_store(db_path) as store:
        run = store.runs.find_by_id(run_id)
        if run is None:
            return None
        progress = calculate_run_progress(store, run_id)
        failures = [
            (str(row["source_url"]), str(row["error"] or "sin detalle"))
            for row in store.fetchall(
                "SELECT source_url, error FROM pages WHERE run_id = ? AND status = 'failed' "
                "ORDER BY order_idx, id LIMIT 500",
                (run_id,),
            )
        ]
    info = crawl_info(run)
    log_path = info.log_path if info else output_dir / "runs" / run.id / "log.txt"
    return RunDetail(describe_run(run)[1], progress, failures, log_path)


def has_active_pipeline(db_path: Path) -> bool:
    """Whether a queued or running run still needs workers."""
    with open_store(db_path) as store:
        for status in ACTIVE:
            for run in store.runs.list(status=status, limit=100):
                if describe_run(run)[0] == "Pipeline":
                    return True
    return False


def tail(path: Path, max_bytes: int = 64_000) -> str:
    """Return the end of a text file, starting at a line boundary."""
    try:
        with open(path, "rb") as handle:
            size = handle.seek(0, 2)
            handle.seek(max(0, size - max_bytes))
            data = handle.read()
    except OSError:
        return ""
    text = data.decode("utf-8", errors="replace")
    return text.partition("\n")[2] if size > max_bytes else text


@dataclass(frozen=True)
class Corpus:
    """Markdown produced for a technology, or a folder found on disk."""

    name: str
    version: str | None
    pages: int
    folder: Path | None = None

    @property
    def tracked(self) -> bool:
        """Tracked corpora can be validated and exported."""
        return self.version is not None


@dataclass(frozen=True)
class CorpusPage:
    title: str
    path: Path


def list_corpora(db_path: Path, output_dir: Path) -> list[Corpus]:
    """Corpora known to the store, then folders that only exist on disk."""
    found: list[Corpus] = []
    known_dirs: set[str] = set()
    with open_store(db_path) as store:
        rows = store.fetchall(
            "SELECT tech, version, COUNT(*) AS n, MIN(markdown_path) AS sample FROM pages "
            "WHERE markdown_path IS NOT NULL AND markdown_path != '' "
            "GROUP BY tech, version ORDER BY MAX(updated_at) DESC"
        )
        for row in rows:
            found.append(Corpus(str(row["tech"]), str(row["version"]), int(row["n"])))
            rel = output_relative(output_dir, row["sample"])
            if rel is not None and rel.parts:
                known_dirs.add(rel.parts[0])
    if output_dir.is_dir():
        for folder in sorted(output_dir.iterdir()):
            if (
                not folder.is_dir()
                or folder.name.startswith(".")
                or folder.name in _NOT_CORPUS | known_dirs
            ):
                continue
            count = sum(1 for _ in folder.rglob("*.md"))
            if count:
                found.append(Corpus(folder.name, None, count, folder))
    return found


def _short_name(relative: Path) -> str:
    """``guides/actions/index.md`` -> ``guides/actions``."""
    if relative.name == "index.md" and len(relative.parts) > 1:
        return relative.parent.as_posix()
    return relative.as_posix()


def corpus_pages(db_path: Path, output_dir: Path, corpus: Corpus) -> list[CorpusPage]:
    """Pages of ``corpus`` whose Markdown exists on disk."""
    if corpus.folder is not None:
        folder = corpus.folder
        return [
            CorpusPage(_short_name(path.relative_to(folder)), path)
            for path in sorted(folder.rglob("*.md"))
        ]
    pages: list[CorpusPage] = []
    with open_store(db_path) as store:
        for page in store.pages.list_for_tech_version(corpus.name, corpus.version or ""):
            path = resolve_output_file(output_dir, page.markdown_path)
            if path is not None:
                pages.append(CorpusPage(page.title or str(page.source_url), path))
    return pages


__all__ = [
    "Corpus",
    "CorpusPage",
    "RunDetail",
    "RunRow",
    "corpus_pages",
    "describe_run",
    "has_active_pipeline",
    "list_corpora",
    "list_runs",
    "open_store",
    "run_detail",
    "status_label",
    "tail",
]
