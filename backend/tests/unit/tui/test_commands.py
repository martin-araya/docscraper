from __future__ import annotations

import inspect
from pathlib import Path

import pytest
from typer.main import get_command

from docscraper.cli import app
from docscraper.tui.commands import (
    CrawlForm,
    FormError,
    LinksForm,
    PipelineForm,
    Preview,
    WebForm,
    check_slug,
    export_args,
    extract_json,
    normalize_doc_url,
    parse_count,
    parse_preview,
    validate_args,
)


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("docs.astral.sh/uv", "https://docs.astral.sh/uv"),
        ("  https://react.dev/reference ", "https://react.dev/reference"),
        ("http://localhost:8000/docs", "http://localhost:8000/docs"),
    ],
)
def test_url_is_completed(raw: str, expected: str) -> None:
    assert normalize_doc_url(raw) == expected


@pytest.mark.parametrize(
    "raw", ["", "   ", "react", "ftp://x.com/a", "https://", "a b.com", "http://x.com:port/"]
)
def test_bad_url_is_explained(raw: str) -> None:
    with pytest.raises(FormError) as err:
        normalize_doc_url(raw)
    assert err.value.field == "url"


def test_counts() -> None:
    assert parse_count("limit", "Límite", "", optional=True) is None
    assert parse_count("limit", "Límite", " 12 ") == 12
    for bad in ("0", "-1", "abc", "1.5", ""):
        with pytest.raises(FormError):
            parse_count("limit", "Límite", bad)


def test_slug_cannot_escape_the_output_folder() -> None:
    assert check_slug("folder", "Carpeta", "uv-docs") == "uv-docs"
    for bad in ("../x", "a/b", "", ".hidden", "~"):
        with pytest.raises(FormError):
            check_slug("folder", "Carpeta", bad)


def test_every_command_line_is_accepted_by_the_cli(tmp_path: Path) -> None:
    """The forms must never produce options the real commands reject."""
    crawl = CrawlForm("https://x.dev/docs", limit=5, insecure=True)
    preview = Preview(3, {}, "uv", tmp_path / "l.txt")
    lines = [
        crawl.preview_args(tmp_path),
        crawl.start_args(tmp_path),
        crawl.start_args(tmp_path, preview),
        WebForm("https://e.com", only_page=True, limit=3).start_args(tmp_path),
        LinksForm("urls.txt", limit=3, render_js=True, associated=True).start_args(),
        PipelineForm("uv", "latest", limit=2, force=True).start_args(),
        validate_args("uv", "crawl"),
        *(
            export_args("uv", "crawl", target, vault="~/v", download_images=True)
            for target in ("notion-zip", "notion", "obsidian", "appflowy")
        ),
        ["serve", "--port", "8080"],
        ["worker"],
    ]
    root = get_command(app)
    for line in lines:
        command = root.commands[line[0]]  # type: ignore[attr-defined]
        with command.make_context(line[0], list(line[1:])) as ctx:
            assert inspect.signature(ctx.command.callback)


def test_start_reuses_the_preview(tmp_path: Path) -> None:
    form = CrawlForm("https://docs.astral.sh/uv/")
    args = form.start_args(tmp_path / "out", Preview(3, {}, "uv", tmp_path / "links.txt"))
    assert args[args.index("-o") + 1] == str(tmp_path / "out" / "docs-astral")
    assert args[args.index("-t") + 1] == "uv"
    assert args[args.index("--discovered-list") + 1] == str(tmp_path / "links.txt")


def test_preview_never_writes_to_the_corpus(tmp_path: Path) -> None:
    args = CrawlForm("https://x.dev/", folder="x").preview_args(tmp_path)
    assert args[args.index("-o") + 1] == str(tmp_path / "x")
    assert "--no-scrape" in args


def test_extract_json_after_progress_lines() -> None:
    assert extract_json('Hola {x}\n{\n  "a": {\n    "b": 1\n  }\n}\n') == {"a": {"b": 1}}
    assert extract_json('ruido\n{"ok": true}\n') == {"ok": True}
    with pytest.raises(ValueError):
        extract_json("nada")


def test_parse_preview(tmp_path: Path) -> None:
    form = CrawlForm("https://x.dev/docs")
    out = '{"tech": "adhoc", "plans": [{"total_urls": 9, "sections": {"docs": 9}}]}'
    preview = parse_preview(out, tmp_path, form)
    assert (preview.total, preview.sections, preview.tech) == (9, {"docs": 9}, "")


def test_pipeline_needs_a_stage() -> None:
    with pytest.raises(FormError):
        PipelineForm("uv", "latest", stages=()).start_args()


@pytest.mark.parametrize(
    ("form", "name"),
    [
        (WebForm("https://e.com/docs"), "e.com-docs.md"),
        (WebForm("https://e.com", only_page=True), "e.com-pagina.md"),
        (WebForm("https://e.com", name="notas.md"), "notas.md"),
        (WebForm("https://e.com", name="notas"), "notas.md"),
    ],
)
def test_web_scan_file_name(form: WebForm, name: str) -> None:
    assert form.file_name == name
    assert form.start_args(Path("/x"))[3] == f"/x/{name}"
