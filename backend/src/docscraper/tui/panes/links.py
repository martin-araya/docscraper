"""Mode 3: process an explicit list of URLs."""

from __future__ import annotations

from pathlib import Path

from textual import on
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Button, Checkbox, Input, Label, Static, TextArea

from docscraper.discover.file_links import combine_link_sources
from docscraper.tui.commands import FormError, LinksForm, check_slug, parse_count
from docscraper.tui.widgets import Field, Pane, RunTracker, plural


class LinksPane(Pane):
    """Paste URLs or point to a file."""

    def compose(self) -> ComposeResult:
        yield Label("Lista de URLs", classes="pane-title")
        yield Static("Convierte solo las páginas que indiques.", classes="hint")
        yield Label("Pega las URLs, una por línea", classes="field-label")
        yield TextArea(id="urls", tab_behavior="focus")
        yield Field("O la ruta de un archivo .txt o .md", Input(id="file"))
        with Horizontal(classes="row"):
            yield Field("Nombre", Input("adhoc", id="links-tech"))
            yield Field("Máx. páginas", Input(placeholder="todas", id="links-limit"))
            yield Field("En paralelo", Input("2", id="links-concurrency"))
        with Vertical(classes="checks"):
            yield Checkbox("Incluir también las páginas relacionadas", id="associated")
            yield Checkbox("Abrir con navegador (sitios con JavaScript)", id="render-js")
            yield Checkbox("Tablas como diagramas Mermaid", True, id="links-mermaid")
            yield Checkbox("Quitar páginas repetidas", True, id="links-dedupe")
        with Horizontal(classes="buttons"):
            yield Button("Iniciar", id="links-start", variant="primary")
        yield RunTracker()

    def _source(self) -> tuple[Path, str]:
        """Return the file to process and a short title."""
        pasted = self.query_one("#urls", TextArea).text.strip()
        typed = self.value("#file").strip()
        app = self.docscraper
        if pasted:
            path = app.scratch / f"urls-{len(app.manager.tasks)}.txt"
            path.write_text(pasted + "\n", encoding="utf-8")
            return path, "URLs pegadas"
        if not typed:
            raise FormError("urls", "Pega al menos una URL o indica un archivo.")
        # Relative paths mean "from where the user opened the app".
        path = app.origin / Path(typed).expanduser()
        if not path.is_file():
            raise FormError("file", f"No existe el archivo {typed}")
        return path, path.name

    @on(Button.Pressed, "#links-start")
    def _start(self) -> None:
        try:
            path, name = self._source()
            count = len(combine_link_sources([str(path)]).links)
            if not count:
                raise FormError("urls", f"No hay URLs válidas en {name}.")
            form = LinksForm(
                source=str(path),
                tech=check_slug("links-tech", "Nombre", self.value("#links-tech")).lower(),
                limit=parse_count(
                    "links-limit", "Máx. páginas", self.value("#links-limit"), optional=True
                ),
                concurrency=parse_count(
                    "links-concurrency", "En paralelo", self.value("#links-concurrency")
                )
                or 1,
                render_js=self.query_one("#render-js", Checkbox).value,
                associated=self.query_one("#associated", Checkbox).value,
                mermaid=self.query_one("#links-mermaid", Checkbox).value,
                dedupe=self.query_one("#links-dedupe", Checkbox).value,
            )
        except FormError as error:
            self.show_form_error(error)
            return
        except (OSError, UnicodeDecodeError) as error:
            self.show_form_error(FormError("file", f"No se puede leer el archivo: {error}"))
            return
        title = f"{name} ({plural(count, 'URL', 'URLs')})"
        task = self.docscraper.start_task("links", title, form.start_args())
        self.query_one(RunTracker).follow(task)


__all__ = ["LinksPane"]
