"""Mode 2: scan any website into one Markdown file."""

from __future__ import annotations

import asyncio
from pathlib import Path

from textual import on, work
from textual.app import ComposeResult
from textual.containers import Horizontal
from textual.content import Content
from textual.widgets import Button, Input, Label, Select, Static

from docscraper.crawl.web import WEB_FOLDER
from docscraper.tui.commands import (
    FormError,
    WebForm,
    check_slug,
    extract_json,
    normalize_doc_url,
    parse_count,
)
from docscraper.tui.tasks import Task, TaskState
from docscraper.tui.widgets import Field, Pane, RunTracker, plural

_SITE = "site"
_PAGE = "page"


class WebPane(Pane):
    """Form, live progress and a button to read the result."""

    def __init__(self, id: str) -> None:
        super().__init__(id=id)
        self._file: Path | None = None

    def compose(self) -> ComposeResult:
        yield Label("Web a un solo .md", classes="pane-title")
        yield Static(
            "Escanea cualquier sitio web y deja todo en un único archivo Markdown.",
            classes="hint",
        )
        yield Field("URL del sitio", Input(placeholder="https://ejemplo.com", id="web-url"))
        with Horizontal(classes="row"):
            yield Field(
                "Qué escanear",
                Select(
                    (("Todo el sitio", _SITE), ("Solo esta página", _PAGE)),
                    value=_SITE,
                    allow_blank=False,
                    id="web-scope",
                ),
            )
            yield Field("Máx. páginas", Input(placeholder="todas", id="web-limit"))
            yield Field("En paralelo", Input("4", id="web-concurrency"))
        yield Field("Nombre del archivo", Input(placeholder="según el sitio", id="web-name"))
        with Horizontal(classes="buttons"):
            yield Button("Escanear", id="web-start", variant="primary")
        yield RunTracker()
        yield Static("", id="web-result")
        with Horizontal(classes="buttons", id="web-actions"):
            yield Button("Leer el archivo", id="web-read")

    def on_mount(self) -> None:
        self._show_result("")

    def _show_result(self, text: str, file: Path | None = None) -> None:
        self._file = file
        result = self.query_one("#web-result", Static)
        result.update(Content(text))
        result.display = bool(text)
        self.query_one("#web-actions").display = file is not None

    def _read_form(self) -> WebForm:
        name = self.value("#web-name").strip()
        only_page = self.query_one("#web-scope", Select).value == _PAGE
        return WebForm(
            url=normalize_doc_url(self.value("#web-url")),
            only_page=only_page,
            name=check_slug("web-name", "Nombre del archivo", name) if name else "",
            limit=None
            if only_page
            else parse_count("web-limit", "Máx. páginas", self.value("#web-limit"), optional=True),
            concurrency=parse_count(
                "web-concurrency", "En paralelo", self.value("#web-concurrency")
            )
            or 1,
        )

    @on(Select.Changed, "#web-scope")
    def _scope_changed(self, event: Select.Changed) -> None:
        for field in ("#web-limit", "#web-concurrency"):
            self.query_one(field).disabled = event.value == _PAGE

    @on(Button.Pressed, "#web-start")
    @on(Input.Submitted, "#web-url")
    def _start(self) -> None:
        try:
            form = self._read_form()
        except FormError as error:
            # Forms name the field of the first mode.
            field = "web-url" if error.field == "url" else error.field
            self.show_form_error(FormError(field, str(error)))
            return
        app = self.docscraper
        title = f"{form.url} → {form.file_name}"
        if any(t.kind == "web" and t.title.endswith(f"→ {form.file_name}") for t in app.busy()):
            self.notify(f"Ya hay un escaneo escribiendo {form.file_name}.", severity="warning")
            return
        self._show_result("")
        task = app.start_task("web", title, form.start_args(app.output_dir / WEB_FOLDER))
        self.query_one(RunTracker).follow(task)
        self._wait(task)

    @work(exclusive=True, group="result")
    async def _wait(self, task: Task) -> None:
        while task.running:
            await asyncio.sleep(0.2)
        if task.state is TaskState.CANCELLED:
            self._show_result("Escaneo cancelado: no se ha escrito ningún archivo.")
            return
        try:
            result = extract_json(task.stdout())
            file = Path(result["file"])
        except (ValueError, KeyError):
            return  # the tracker already shows the error
        lines = [
            f"✓ {plural(int(result['pages']), 'página', 'páginas')} en un solo archivo "
            f"({_size(int(result['bytes']))}):",
            str(file),
        ]
        if result.get("failed"):
            lines.append(
                f"{plural(int(result['failed']), 'página no se pudo', 'páginas no se pudieron')} "
                "leer. El motivo está al final del archivo."
            )
        if result.get("needs_browser"):
            lines.append(
                "Este sitio funciona con JavaScript y casi no salió texto: instala el "
                "navegador en Sistema y repite el escaneo."
            )
        if result.get("truncated"):
            lines.append("El sitio tiene más páginas: se alcanzó el máximo.")
        self._show_result("\n".join(lines), file)
        self.query_one("#web-actions").scroll_visible()

    @on(Button.Pressed, "#web-read")
    def _read(self) -> None:
        if self._file is not None:
            self.docscraper.show_file(self._file)


def _size(size: int) -> str:
    return f"{size / 1_000_000:.1f} MB" if size >= 1_000_000 else f"{max(1, size // 1000)} KB"


__all__ = ["WebPane"]
