"""Mode 1: crawl a whole documentation site."""

from __future__ import annotations

import asyncio

from textual import on, work
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.content import Content
from textual.suggester import SuggestFromList
from textual.widgets import Button, Checkbox, Collapsible, Input, Label, Select, Static

from docscraper.core.sites import load_site_configs
from docscraper.crawl.runner import load_site_config
from docscraper.tui.commands import (
    LAYOUTS,
    CrawlForm,
    FormError,
    Preview,
    check_slug,
    normalize_doc_url,
    parse_count,
    parse_preview,
)
from docscraper.tui.tasks import Task, TaskState
from docscraper.tui.widgets import Field, Pane, RunTracker, plural

_MAX_SECTIONS = 6


class CrawlPane(Pane):
    """Form, optional preview and live progress."""

    def __init__(self, id: str) -> None:
        super().__init__(id=id)
        self._preview: tuple[CrawlForm, Preview] | None = None
        self._discovery: Task | None = None

    def compose(self) -> ComposeResult:
        techs = [site.tech for site in load_site_configs()]
        yield Label("Rastrear un sitio", classes="pane-title")
        yield Static(
            "Busca todas las páginas de una documentación y las guarda en Markdown.",
            classes="hint",
        )
        yield Field(
            "URL de la documentación",
            Input(placeholder="https://docs.astral.sh/uv/", id="url"),
        )
        with Horizontal(classes="row"):
            yield Field("Orden de los archivos", _layout_select())
            yield Field("Máx. páginas", Input(placeholder="todas", id="limit"))
            yield Field("En paralelo", Input("4", id="concurrency"))
        with Collapsible(title="Opciones avanzadas", collapsed=True):
            with Horizontal(classes="row"):
                yield Field(
                    "Tecnología",
                    Input(
                        placeholder="automática",
                        id="tech",
                        suggester=SuggestFromList(techs, case_sensitive=False),
                    ),
                )
                yield Field("Carpeta", Input(placeholder="según el sitio", id="folder"))
            with Vertical(classes="checks"):
                yield Checkbox("Unir todo en un solo archivo (combined.md)", id="bundle")
                yield Checkbox("Tablas como diagramas Mermaid", True, id="mermaid")
                yield Checkbox("Quitar páginas repetidas", True, id="dedupe")
                yield Checkbox("Aceptar certificados no válidos", id="insecure")
        with Horizontal(classes="buttons"):
            yield Button("Descubrir", id="discover")
            yield Button("Iniciar", id="start", variant="primary")
        yield Static("", id="preview")
        yield RunTracker()

    def _read_form(self) -> CrawlForm:
        tech = self.value("#tech").strip().lower()
        folder = self.value("#folder").strip()
        layout = self.query_one("#layout", Select).value
        return CrawlForm(
            url=normalize_doc_url(self.value("#url")),
            tech=check_slug("tech", "Tecnología", tech) if tech else "",
            folder=check_slug("folder", "Carpeta", folder) if folder else "",
            layout=str(layout),
            limit=parse_count("limit", "Máx. páginas", self.value("#limit"), optional=True),
            concurrency=parse_count("concurrency", "En paralelo", self.value("#concurrency")) or 1,
            bundle=self.query_one("#bundle", Checkbox).value,
            mermaid=self.query_one("#mermaid", Checkbox).value,
            dedupe=self.query_one("#dedupe", Checkbox).value,
            insecure=self.query_one("#insecure", Checkbox).value,
        )

    def _set_preview_text(self, text: str) -> None:
        self.query_one("#preview", Static).update(Content(text))

    def _usable_preview(self, form: CrawlForm) -> Preview | None:
        """The last discovery, if it still answers the current form."""
        if self._preview is None:
            return None
        old, preview = self._preview
        same = (old.url, old.tech, old.insecure) == (form.url, form.tech, form.insecure)
        return preview if same else None

    @on(Button.Pressed, "#discover")
    def _on_discover(self) -> None:
        if self._discovery is not None and self._discovery.running:
            self.docscraper.cancel_task(self._discovery)
            return
        try:
            form = self._read_form()
        except FormError as error:
            self.show_form_error(error)
            return
        site = load_site_config(form.tech)
        if site is not None and site.adapter == "docc":
            self._set_preview_text(
                "Este sitio descubre sus páginas mientras las descarga: pulsa Iniciar."
            )
            return
        self._discover(form)

    @work(exclusive=True, group="discover")
    async def _discover(self, form: CrawlForm) -> None:
        app = self.docscraper
        number = len(app.manager.tasks)
        scratch = app.scratch / f"preview-{number}"
        task = app.start_task("discover", f"Descubrir {form.url}", form.preview_args(scratch))
        self._discovery = task
        button = self.query_one("#discover", Button)
        button.label = "Parar"
        self._set_preview_text("Buscando páginas...")
        try:
            while task.running:
                await asyncio.sleep(0.2)
        finally:
            button.label = "Descubrir"
        if task.state is TaskState.CANCELLED:
            self._set_preview_text("Descubrimiento cancelado.")
            return
        if task.state is TaskState.FAILED:
            self._set_preview_text(f"✗ {task.error_text()}")
            return
        try:
            preview = parse_preview(task.stdout(), scratch, form)
        except (ValueError, KeyError) as error:
            self._set_preview_text(f"✗ {error}")
            return
        self._preview = (form, preview)
        self._set_preview_text(_describe(preview))

    @on(Button.Pressed, "#start")
    @on(Input.Submitted, "#url")
    def _start(self) -> None:
        try:
            form = self._read_form()
        except FormError as error:
            self.show_form_error(error)
            return
        app = self.docscraper
        folder = app.output_dir / form.folder_name
        if any(t.kind == "crawl" and t.title.endswith(f"→ {folder.name}") for t in app.busy()):
            self.notify(f"Ya hay un rastreo escribiendo en {folder.name}.", severity="warning")
            return
        if self._discovery is not None and self._discovery.running:
            app.cancel_task(self._discovery)
        args = form.start_args(app.output_dir, self._usable_preview(form))
        task = app.start_task("crawl", f"{form.url} → {folder.name}", args)
        self.query_one(RunTracker).follow(task)


def _layout_select() -> Select[str]:
    return Select(LAYOUTS, value="hierarchical", allow_blank=False, id="layout")


def _describe(preview: Preview) -> str:
    pages = plural(preview.total, "página encontrada", "páginas encontradas")
    lines = [f"✓ {pages}" + (f" · tecnología {preview.tech}" if preview.tech else "")]
    ordered = sorted(preview.sections.items(), key=lambda item: -item[1])
    lines += [
        f"  {count:>5}  {'(raíz)' if name == '(root)' else name}"
        for name, count in ordered[:_MAX_SECTIONS]
    ]
    if len(ordered) > _MAX_SECTIONS:
        lines.append(f"  y {len(ordered) - _MAX_SECTIONS} secciones más")
    return "\n".join(lines)


__all__ = ["CrawlPane"]
