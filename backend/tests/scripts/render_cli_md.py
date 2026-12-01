"""Generate ``docs/cli.md`` from the Typer application.

Run with ``uv run python tests/scripts/render_cli_md.py``.
``--check`` exits 1 when the checked-in file is stale.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

os.environ.setdefault("DOCSCRAPER_SKIP_LOG_CONFIG", "1")

import typer
from typer.core import TyperGroup

from docscraper.cli import app

ROOT = Path(__file__).resolve().parents[2]
TARGET = ROOT / "docs" / "cli.md"

PANEL_ORDER = (
    "🚀 Scraping & Rastreo Principal",
    "⚙️ Pipeline & Conversión",
    "📊 Gestión de Corridas",
    "🌐 API & Infraestructura",
    "💻 Interactivo & Utilidades",
)

COMMAND_NOTES = {
    "validate": '`--version` es obligatorio; sin él devuelve `{"ok": false, '
    '"error": "--version is required"}`.',
    "fetch": "`--version` es obligatorio; sin él devuelve un error JSON.",
    "convert": "`--version` es obligatorio; sin él devuelve un error JSON.",
    "run": "`--version` es obligatorio; sin él devuelve un error JSON.",
}


def _panel_by_command() -> dict[str, str]:
    panels: dict[str, str] = {}
    for info in app.registered_commands:
        name = info.name or (info.callback.__name__ if info.callback else "")
        if name:
            panels[name] = info.rich_help_panel or "Otros"
    return panels


def _fmt_default(param: object) -> str:
    default = getattr(param, "default", None)
    if callable(default) or default is None:
        return "—"
    if isinstance(default, bool):
        return "true" if default else "false"
    if isinstance(default, (list, tuple)):
        return ", ".join(str(item) for item in default) or "—"
    return str(default)


def _fmt_type(param: object) -> str:
    type_name = getattr(getattr(param, "type", None), "name", "text")
    if getattr(param, "param_type_name", None) == "argument" and getattr(param, "nargs", 1) == -1:
        return f"{type_name}…"
    return str(type_name)


def _clean_help(value: str | None) -> str:
    if not value:
        return ""
    lines = [line.strip() for line in value.strip().splitlines()]
    return " ".join(line for line in lines if line)


def _render_command(name: str, command: TyperGroup) -> list[str]:
    lines = [f"### `docscraper {name}`", ""]
    help_text = _clean_help(command.help or command.short_help)
    if help_text:
        lines.extend([help_text, ""])

    arguments = [p for p in command.params if getattr(p, "param_type_name", None) == "argument"]
    options = [p for p in command.params if getattr(p, "param_type_name", None) == "option"]
    if arguments:
        lines.extend(
            [
                "**Argumentos**",
                "",
                "| Nombre | Tipo | Requerido | Descripción |",
                "|---|---|---|---|",
            ]
        )
        for arg in arguments:
            help_value = _clean_help(getattr(arg, "help", None)) or "—"
            required = "sí" if arg.required else "no"
            lines.append(f"| `{arg.name}` | `{_fmt_type(arg)}` | {required} | {help_value} |")
        lines.append("")
    if options:
        lines.extend(
            [
                "**Opciones**",
                "",
                "| Flags | Tipo | Default | Requerido | Descripción |",
                "|---|---|---|---|---|",
            ]
        )
        for opt in options:
            flags = ", ".join([*opt.opts, *opt.secondary_opts])
            help_value = _clean_help(getattr(opt, "help", None)) or "—"
            required = "sí" if opt.required else "no"
            lines.append(
                f"| `{flags}` | `{_fmt_type(opt)}` | `{_fmt_default(opt)}` | "
                f"{required} | {help_value} |"
            )
        lines.append("")
    note = COMMAND_NOTES.get(name)
    if note:
        lines.extend([f"> {note}", ""])
    return lines


def build_markdown() -> str:
    panels = _panel_by_command()
    group = typer.main.get_command(app)
    assert isinstance(group, TyperGroup)
    commands = group.commands

    ordered: list[tuple[str, str, TyperGroup]] = []
    for name, command in commands.items():
        ordered.append((panels.get(name, "Otros"), name, command))
    ordered.sort(
        key=lambda item: (
            PANEL_ORDER.index(item[0]) if item[0] in PANEL_ORDER else len(PANEL_ORDER),
            item[1],
        )
    )

    lines = [
        "# docscraper CLI",
        "",
        "<!-- GENERATED FILE: edit the Typer app, then run `just docs`. -->",
        "",
        "Referencia completa de comandos, argumentos y opciones. Para las rutas de",
        "salida y artefactos, ver [`paths.md`](paths.md). Para la semántica de los",
        "veredictos de calidad, ver [`quality.md`](quality.md).",
        "",
        "## Índice",
        "",
    ]
    current_panel = None
    for panel, name, _ in ordered:
        if panel != current_panel:
            lines.extend(["", f"## {panel}", ""])
            current_panel = panel
        lines.append(f"- [`docscraper {name}`](#docscraper-{name})")
    lines.append("")

    current_panel = None
    for panel, name, command in ordered:
        if panel != current_panel:
            lines.extend(["", f"## {panel}", ""])
            current_panel = panel
        lines.extend(_render_command(name, command))

    lines.extend(
        [
            "## Notas de rutas",
            "",
            "- `run-links` con `--tech adhoc` (default) escribe en "
            "`<output_dir>/adhoc/<run_id>/`; con un tech concreto usa "
            "`<output_dir>/<tech>/adhoc/<ruta-url>/index.md`.",
            "- `crawl-links` escribe en `<output_dir>/<root_folder_name>/`.",
            "- `-o/--output-dir` cambia solo la salida; `--db-path`/`DOCSCRAPER_DB_PATH` cambia la DB.",
            "- `docscraper paths --json` muestra los valores resueltos.",
            "",
        ]
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    content = build_markdown()
    if args.check:
        existing = TARGET.read_text(encoding="utf-8") if TARGET.is_file() else ""
        if existing != content:
            print(f"{TARGET} is stale; run `just docs`.", file=sys.stderr)
            return 1
        return 0
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(content, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
