"""Mode 6: read, validate and export the generated Markdown."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from pathlib import Path

from rich.text import Text
from textual import on, work
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.content import Content
from textual.screen import ModalScreen
from textual.widgets import (
    Button,
    Checkbox,
    DataTable,
    Input,
    Label,
    Markdown,
    OptionList,
    Select,
    Static,
)
from textual.widgets.option_list import Option

from docscraper.crawl.web import WEB_FOLDER
from docscraper.tui import data
from docscraper.tui.commands import EXPORT_TARGETS, export_args, extract_json, validate_args
from docscraper.tui.tasks import Task, TaskState
from docscraper.tui.widgets import Field, Pane, plural

# Rendering is done by the interface itself, so huge files are cut.
MAX_PREVIEW_CHARS = 60_000
MAX_LISTED_PAGES = 1_000


@dataclass(frozen=True)
class ExportChoice:
    target: str
    vault: str
    download_images: bool


class ExportScreen(ModalScreen[ExportChoice | None]):
    """Ask where to export."""

    BINDINGS = [("escape", "dismiss(None)", "Volver")]

    def __init__(self, corpus: data.Corpus, vault: str) -> None:
        super().__init__()
        self._corpus = corpus
        self._vault = vault

    def compose(self) -> ComposeResult:
        with Vertical(classes="dialog"):
            yield Label(Content(f"Exportar {self._corpus.name}"), classes="dialog-title")
            yield Field(
                "Destino",
                Select(EXPORT_TARGETS, value="notion-zip", allow_blank=False, id="target"),
            )
            yield Field(
                "Carpeta del vault de Obsidian",
                Input(self._vault, placeholder="~/Obsidian/MiVault", id="vault"),
                id="vault-field",
            )
            yield Checkbox("Descargar las imágenes", id="images")
            yield Static("", id="target-hint", classes="hint")
            with Horizontal(classes="buttons"):
                yield Button("Volver", id="back")
                yield Button("Exportar", id="do-export", variant="primary")

    def on_mount(self) -> None:
        self._adapt()

    @on(Select.Changed, "#target")
    def _adapt(self) -> None:
        target = self.query_one("#target", Select).value
        self.query_one("#vault-field").display = target == "obsidian"
        self.query_one("#images").display = target in {"obsidian", "appflowy"}
        self.query_one("#target-hint", Static).update(
            {
                "notion-zip": "Se importa en Notion con Importar > ZIP.",
                "notion": "Necesita DOCSCRAPER_NOTION_TOKEN y una página de destino.",
                "obsidian": "Escribe las notas dentro del vault.",
                "appflowy": "Se importa en AppFlowy con Importar > Markdown.",
            }[str(target)]
        )

    @on(Button.Pressed, "#back")
    def _back(self) -> None:
        self.dismiss(None)

    @on(Button.Pressed, "#do-export")
    def _export(self) -> None:
        target = str(self.query_one("#target", Select).value)
        vault = self.query_one("#vault", Input).value
        if target == "obsidian" and not vault.strip():
            self.notify("Indica la carpeta del vault.", severity="error")
            self.query_one("#vault").focus()
            return
        self.dismiss(ExportChoice(target, vault, self.query_one("#images", Checkbox).value))


class CorpusPane(Pane):
    """Corpora, their pages and a reader."""

    BINDINGS = [("r", "reload", "Recargar")]

    def __init__(self, id: str) -> None:
        super().__init__(id=id)
        self._corpora: list[data.Corpus] = []
        self._pages: list[data.CorpusPage] = []
        self._shown: list[data.CorpusPage] = []
        self._wanted: Path | None = None

    def compose(self) -> ComposeResult:
        with Horizontal(classes="toolbar"):
            yield Label("Corpus", classes="pane-title")
            yield Button("Validar", id="validate", disabled=True)
            yield Button("Exportar", id="export", variant="primary", disabled=True)
        yield Static("", id="corpus-status", classes="hint")
        with Horizontal(id="corpus-body"):
            with Vertical(id="corpus-lists"):
                yield DataTable(id="corpora", cursor_type="row")
                yield Input(placeholder="Filtrar páginas", id="page-filter")
                yield OptionList(id="pages")
            with VerticalScroll(id="reader"):
                yield Markdown("", id="markdown")

    def on_mount(self) -> None:
        self.query_one("#corpora", DataTable).add_columns("Corpus", "Págs.", "Versión")

    def on_show(self) -> None:
        self.action_reload()

    def show_file(self, path: Path) -> None:
        """Select ``path`` as soon as its corpus and page are loaded."""
        self._wanted = path
        self.query_one("#page-filter", Input).value = ""
        self.action_reload()

    @property
    def current(self) -> data.Corpus | None:
        row = self.query_one("#corpora", DataTable).cursor_row
        return self._corpora[row] if 0 <= row < len(self._corpora) else None

    def _status(self, text: str) -> None:
        self.query_one("#corpus-status", Static).update(Content(text))

    @work(exclusive=True, group="corpora")
    async def action_reload(self) -> None:
        app = self.docscraper
        corpora = await asyncio.to_thread(data.list_corpora, app.db_path, app.output_dir)
        table = self.query_one("#corpora", DataTable)
        if corpora == self._corpora:
            self._find_wanted(table)
            return
        previous = self.current
        self._corpora = corpora
        table.clear()
        for corpus in corpora:
            table.add_row(
                Text(corpus.name),
                Text(str(corpus.pages), justify="right"),
                Text(corpus.version or "-", style="" if corpus.tracked else "dim"),
            )
        names = [(c.name, c.version) for c in corpora]
        if previous is not None and (previous.name, previous.version) in names:
            table.move_cursor(row=names.index((previous.name, previous.version)))
        if not corpora:
            self._status(f"Todavía no hay Markdown en {app.output_dir}.")
            self._load_pages()
        self._find_wanted(table)

    def _find_wanted(self, table: DataTable[Text]) -> None:
        if self._wanted is None:
            return
        for row, corpus in enumerate(self._corpora):
            if corpus.folder is not None and corpus.folder in self._wanted.parents:
                if row != table.cursor_row:
                    table.move_cursor(row=row)  # loads its pages
                else:
                    self._load_pages()
                return

    @on(DataTable.RowHighlighted, "#corpora")
    @work(exclusive=True, group="pages")
    async def _load_pages(self) -> None:
        corpus = self.current
        tracked = corpus is not None and corpus.tracked
        self.query_one("#validate").disabled = not tracked
        self.query_one("#export").disabled = not tracked
        if corpus is None:
            self._pages = []
        else:
            if corpus.folder is not None and corpus.folder.name == WEB_FOLDER:
                self._status(f"Cada archivo es un sitio completo. Están en {corpus.folder}")
            elif not tracked:
                self._status(
                    "Solo lectura: esta carpeta no está en el historial. Para validarla o "
                    "exportarla, vuelve a rastrearla."
                )
            else:
                self._status("")
            app = self.docscraper
            self._pages = await asyncio.to_thread(
                data.corpus_pages, app.db_path, app.output_dir, corpus
            )
        self._filter()

    @on(Input.Changed, "#page-filter")
    def _filter(self) -> None:
        needle = self.value("#page-filter").strip().casefold()
        matches = [p for p in self._pages if needle in p.title.casefold()]
        self._shown = matches[:MAX_LISTED_PAGES]
        options = self.query_one("#pages", OptionList)
        options.clear_options()
        # Content, not str: titles like "[...slug]" are not markup.
        options.add_options([Option(Content(page.title)) for page in self._shown])
        hidden = len(matches) - len(self._shown)
        if hidden:
            options.add_option(Option(f"... y {hidden} más: usa el filtro", disabled=True))
        for index, page in enumerate(self._shown):
            if page.path == self._wanted:
                self._wanted = None
                options.highlighted = index
                break

    @on(OptionList.OptionHighlighted, "#pages")
    @work(exclusive=True, group="reader")
    async def _open(self, event: OptionList.OptionHighlighted) -> None:
        if event.option_index >= len(self._shown):
            return
        path = self._shown[event.option_index].path
        try:
            text = await asyncio.to_thread(path.read_text, "utf-8", "replace")
        except OSError as error:
            text = f"No se puede leer el archivo: {error}"
        if len(text) > MAX_PREVIEW_CHARS:
            text = text[:MAX_PREVIEW_CHARS] + f"\n\n---\n\nVista recortada. Completo en {path}"
        await self.query_one("#markdown", Markdown).update(text)
        self.query_one("#reader").scroll_home(animate=False)

    @on(Button.Pressed, "#validate")
    def _validate(self) -> None:
        corpus = self.current
        if corpus is not None and corpus.version is not None:
            args = validate_args(corpus.name, corpus.version)
            self._run(self.docscraper.start_task("validate", f"Validar {corpus.name}", args))

    @on(Button.Pressed, "#export")
    def _export(self) -> None:
        corpus = self.current
        if corpus is None or corpus.version is None:
            return
        version = corpus.version

        def chosen(choice: ExportChoice | None) -> None:
            if choice is None:
                return
            args = export_args(
                corpus.name,
                version,
                choice.target,
                vault=str(self.docscraper.origin / Path(choice.vault.strip()).expanduser()),
                download_images=choice.download_images,
            )
            self._run(self.docscraper.start_task("export", f"Exportar {corpus.name}", args))

        vault = self.docscraper.settings.obsidian_vault_path
        self.app.push_screen(ExportScreen(corpus, str(vault or "")), chosen)

    @work(group="commands")
    async def _run(self, task: Task) -> None:
        """Wait for a one-shot command and say how it went."""
        self._status(f"{task.title}...")
        while task.running:
            await asyncio.sleep(0.2)
        if task.state is TaskState.CANCELLED:
            self._status(f"{task.title}: cancelado.")
            return
        try:
            result = extract_json(task.stdout())
        except ValueError:
            result = {}
        if task.kind == "validate" and "total" in result:
            self._status(
                f"Validación: {result['ok']} bien · {result['suspicious']} dudosas · "
                f"{result['failed']} con errores · {result['duplicates']} duplicadas"
            )
        elif task.kind == "export" and result.get("ok"):
            where = result.get("out") or result.get("root") or "Notion"
            pages = int(result.get("pages") or result.get("succeeded") or 0)
            self._status(f"✓ Exportadas {plural(pages, 'página', 'páginas')} a {where}")
        elif task.kind == "export" and "succeeded" in result:
            self._status(
                f"✗ Notion: {result['succeeded']} exportadas, {result['failed']} con errores. "
                f"{task.error_text()}"
            )
        else:
            self._status(f"✗ {task.error_text()}")


__all__ = ["CorpusPane", "ExportChoice", "ExportScreen"]
