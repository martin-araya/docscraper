from __future__ import annotations

from pathlib import Path

import pytest

from docscraper.crawl.recorder import CrawlRecorder, PageOutcome
from docscraper.discover.file_links import ParsedLink
from docscraper.pipeline import enqueue_adhoc_run
from docscraper.store import Store
from docscraper.tui import data
from docscraper.tui.workspace import choose_workspace

SEED = "https://docs.example.com/guide"


@pytest.fixture
def out(tmp_path: Path) -> Path:
    folder = tmp_path / "out"
    folder.mkdir()
    return folder


@pytest.fixture
def db(tmp_path: Path, out: Path) -> Path:
    path = tmp_path / "store.sqlite"
    root = out / "example"
    root.mkdir()
    (root / "index.md").write_text("# Hola\n")
    rec = CrawlRecorder.start(
        path, tech="example", seed_url=SEED, root_dir=root, urls=[SEED, f"{SEED}/x"]
    )
    assert rec is not None
    rec.page_done(PageOutcome(url=SEED, ok=True, target_file="index.md", title="Hola"))
    rec.page_done(PageOutcome(url=f"{SEED}/x", ok=False, error="HTTP 500"))
    rec.finish()
    return path


def test_history_mixes_kinds(db: Path) -> None:
    store = Store.open(db)
    link = ParsedLink(url="https://a.dev/1", line_number=1, raw_url="https://a.dev/1")
    enqueue_adhoc_run(store, [link], tech="adhoc", name="urls.txt", source_type="file")
    store.close()
    rows = data.list_runs(db)
    assert [(r.kind, r.title, r.status, r.active) for r in rows] == [
        ("Lista", "urls.txt", "en cola", True),
        ("Rastreo", SEED, "con fallos", False),
    ]
    assert (rows[1].done, rows[1].total, rows[1].failed) == (2, 2, 1)
    assert data.has_active_pipeline(db) is False


def test_detail_has_errors_and_log(db: Path, out: Path) -> None:
    detail = data.run_detail(db, out, data.list_runs(db)[0].id)
    assert detail is not None
    assert detail.failures == [(f"{SEED}/x", "HTTP 500")]
    assert detail.log_path == out / "example" / "crawl.log"
    assert data.run_detail(db, out, "nope") is None


def test_corpora_from_store_and_disk(db: Path, out: Path) -> None:
    (out / "viejo" / "sub").mkdir(parents=True)
    (out / "viejo" / "sub" / "a.md").write_text("x")
    (out / "runs").mkdir()
    (out / "runs" / "b.md").write_text("x")
    corpora = data.list_corpora(db, out)
    assert [(c.name, c.version, c.pages, c.tracked) for c in corpora] == [
        ("example", "crawl", 1, True),
        ("viejo", None, 1, False),
    ]
    assert [p.title for p in data.corpus_pages(db, out, corpora[0])] == ["Hola"]
    assert [p.title for p in data.corpus_pages(db, out, corpora[1])] == ["sub/a.md"]


def test_tail_starts_at_a_line(tmp_path: Path) -> None:
    log = tmp_path / "log.txt"
    log.write_text("".join(f"línea {i}\n" for i in range(100)))
    assert data.tail(log, 40).splitlines()[-1] == "línea 99"
    assert data.tail(log, 40).startswith("línea")
    assert data.tail(tmp_path / "missing") == ""


def test_workspace(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    for name in ("DB_PATH", "OUTPUT_DIR", "DATA_DIR"):
        monkeypatch.delenv(f"DOCSCRAPER_{name}", raising=False)
    project = tmp_path / "project"
    (project / ".data").mkdir(parents=True)
    empty = tmp_path / "empty"
    empty.mkdir()
    assert choose_workspace(project, tmp_path) == project
    assert choose_workspace(empty, tmp_path) == tmp_path / "docscraper"
    monkeypatch.setenv("DOCSCRAPER_DB_PATH", "x")
    assert choose_workspace(empty, tmp_path) == empty
