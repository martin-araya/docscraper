"""Interactive TUI menu for docscraper.

Provides an intuitive, colorized terminal assistant for crawling, scraping,
discovering, converting, inspecting logs, checking runs, and system diagnostics.
"""

from __future__ import annotations

import contextlib
import sys
from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm, IntPrompt, Prompt
from rich.table import Table
from rich.text import Text

from docscraper import __version__

console = Console()

BANNER_ART = (
    r"   ____                                                       " + "\n"
    r"  |  _ \  ___   ___ ___  ___ _ __ __ _ _ __   ___ _ __        " + "\n"
    r"  | | | |/ _ \ / __/ __|/ __| '__/ _` | '_ \ / _ \ '__|       " + "\n"
    r"  | |_| | (_) | (__\__ \ (__| | | (_| | |_) |  __/ |          " + "\n"
    r"  |____/ \___/ \___|___/\___|_|  \__,_| .__/ \___|_|          " + "\n"
    r"                                      |_|                     "
)


def print_banner() -> None:
    """Print the stylized welcome banner with version and tagline."""
    grid = Table.grid(expand=True)
    grid.add_column(justify="center")
    grid.add_row(Text(BANNER_ART, style="bold cyan"))
    grid.add_row(
        Text(
            f"Documentation to Markdown & Notion Pipeline  •  v{__version__}",
            style="bold white on blue",
        )
    )
    console.print(Panel(grid, border_style="cyan", padding=(0, 2)))


def menu_crawl_docs() -> None:
    """Interactive wizard to crawl and scrape a documentation website."""
    console.print("\n[bold cyan]🌐 Rastrear Sitio de Documentación (Crawl)[/bold cyan]")
    console.print(
        "[dim]Descubre todos los enlaces asociados a una documentación y los convierte a Markdown.[/dim]\n"
    )

    seed_url = Prompt.ask(
        "[bold green]URL o semilla de documentación[/bold green] (ej. https://actix.rs/docs/, https://react.dev/reference)"
    )
    if not seed_url.strip():
        console.print("[yellow]Operación cancelada (URL vacía).[/yellow]")
        return

    tech = Prompt.ask(
        "[bold green]Slug de tecnología[/bold green] (opcional, ej. actix, react, mdn) [dejar vacío para auto]",
        default="",
    )
    tech_val = tech.strip() or None

    console.print("\n[bold yellow]Modos de Organización de Archivos:[/bold yellow]")
    console.print(
        "  [bold cyan]1[/bold cyan]) [bold]Flat[/bold] (todos los archivos en una sola carpeta raíz, sin subcarpetas)"
    )
    console.print(
        "  [bold cyan]2[/bold cyan]) [bold]Hierarchical[/bold] (árbol anidado según las URLs del sitio)"
    )
    console.print(
        "  [bold cyan]3[/bold cyan]) [bold]By Section[/bold] (carpetas por sección principal, plano adentro)"
    )
    console.print(
        "  [bold cyan]4[/bold cyan]) [bold]Numbered[/bold] (archivos planos ordenados 001-..., 002-...)"
    )
    console.print(
        "  [bold cyan]5[/bold cyan]) [bold]Nested[/bold] (cada página en su carpeta con index.md para Notion)"
    )

    layout_choice = Prompt.ask(
        "[bold green]Selecciona el modo de organización[/bold green]",
        choices=["1", "2", "3", "4", "5"],
        default="1",
    )
    layout_map = {
        "1": "flat",
        "2": "hierarchical",
        "3": "by-section",
        "4": "numbered",
        "5": "nested",
    }
    chosen_layout = layout_map.get(layout_choice, "flat")

    bundle = Confirm.ask(
        "[bold green]¿Generar libro/bundle consolidado único (combined.md) con Tabla de Contenidos?[/bold green]",
        default=True,
    )
    concurrency = IntPrompt.ask(
        "[bold green]Concurrencia de descarga simultánea[/bold green]", default=4
    )
    out_dir_str = Prompt.ask("[bold green]Directorio de salida base[/bold green]", default="out")
    mermaid = Confirm.ask(
        "[bold green]¿Convertir tablas a diagramas Mermaid?[/bold green]", default=True
    )

    console.print(f"\n[bold green]Iniciando rastreo con layout '{chosen_layout}'...[/bold green]\n")

    # Delegate to crawl_links
    from docscraper.cli import crawl_links

    try:
        crawl_links(
            sources=[seed_url.strip()],
            scrape=True,
            concurrency=concurrency,
            output_dir=Path(out_dir_str),
            tech=tech_val,
            limit=None,
            save_lists=True,
            mermaid_tables=mermaid,
            json_output=False,
            layout=chosen_layout,
            bundle=bundle,
        )
    except Exception as exc:
        console.print(f"[bold red]Error durante el rastreo:[/bold red] {exc}")


def menu_scrape_links() -> None:
    """Interactive wizard to run ad-hoc links or files."""
    console.print("\n[bold cyan]📄 Scrapear Enlaces de Archivo o URLs (run-links)[/bold cyan]")
    source = Prompt.ask("[bold green]Ruta a archivo .txt/.md o URL directa[/bold green]")
    if not source.strip():
        console.print("[yellow]Operación cancelada.[/yellow]")
        return

    concurrency = IntPrompt.ask("[bold green]Concurrencia[/bold green]", default=2)
    render_js = Confirm.ask(
        "[bold green]¿Forzar renderizado JS con Playwright (para SPAs)?[/bold green]", default=False
    )
    crawl_associated = Confirm.ask(
        "[bold green]¿Descubrir enlaces asociados automáticamente?[/bold green]", default=False
    )
    mermaid = Confirm.ask("[bold green]¿Convertir tablas a Mermaid?[/bold green]", default=True)
    out_dir_str = Prompt.ask("[bold green]Directorio de salida (opcional)[/bold green]", default="")

    from docscraper.cli import run_links

    out_path = Path(out_dir_str.strip()) if out_dir_str.strip() else None
    try:
        run_links(
            sources=[source.strip()],
            tech="adhoc",
            concurrency=concurrency,
            output_dir=out_path,
            render_js=render_js,
            limit=None,
            wait=True,
            json_output=False,
            crawl_associated=crawl_associated,
            mermaid_tables=mermaid,
        )
    except Exception as exc:
        console.print(f"[bold red]Error al scrapear enlaces:[/bold red] {exc}")


def menu_discover_links() -> None:
    """Interactive link discovery without scraping."""
    console.print("\n[bold cyan]🔍 Descubrir Enlaces de Documentación[/bold cyan]")
    tech = Prompt.ask(
        "[bold green]Slug de tecnología registrada (ej. react, actix)[/bold green]", default=""
    )
    if tech.strip():
        from docscraper.cli import discover

        try:
            discover(tech=tech.strip(), full=False)
        except Exception as exc:
            console.print(f"[bold red]Error:[/bold red] {exc}")
    else:
        url = Prompt.ask("[bold green]URL o archivo a parsear[/bold green]")
        if url.strip():
            from docscraper.cli import parse_links

            try:
                parse_links(sources=[url.strip()], json_output=False)
            except Exception as exc:
                console.print(f"[bold red]Error:[/bold red] {exc}")


def menu_view_logs() -> None:
    """Interactive log browser and tailer."""
    console.print("\n[bold cyan]📜 Ver y Seguir Logs de Ejecución[/bold cyan]")
    log_candidates: list[Path] = []
    out_dir = Path("out")
    if out_dir.is_dir():
        log_candidates.extend(
            sorted(out_dir.glob("**/crawl.log"), key=lambda p: p.stat().st_mtime, reverse=True)[:10]
        )
        log_candidates.extend(
            sorted(out_dir.glob("runs/**/log.txt"), key=lambda p: p.stat().st_mtime, reverse=True)[
                :10
            ]
        )

    if not log_candidates:
        console.print("[yellow]No se encontraron archivos de log recientes en out/.[/yellow]")
        return

    table = Table(title="Logs Recientes Encontrados")
    table.add_column("#", justify="right", style="cyan")
    table.add_column("Archivo", style="white")
    table.add_column("Tamaño", justify="right", style="green")

    for idx, p in enumerate(log_candidates, start=1):
        try:
            sz = f"{p.stat().st_size / 1024:.1f} KB"
        except Exception:
            sz = "-"
        table.add_row(str(idx), str(p), sz)

    console.print(table)
    sel = Prompt.ask(
        "[bold green]Selecciona el número de log a inspeccionar (o 'q' para volver)[/bold green]",
        default="1",
    )
    if sel.lower() == "q":
        return
    try:
        idx_sel = int(sel) - 1
        target_log = log_candidates[idx_sel]
    except Exception:
        console.print("[red]Selección inválida.[/red]")
        return

    tail_choice = Confirm.ask(
        f"[bold green]¿Seguir en tiempo real (--tail) '{target_log.name}'?[/bold green]",
        default=False,
    )
    from docscraper.cli import logs

    try:
        logs(target=str(target_log), follow=tail_choice, lines=40)
    except KeyboardInterrupt:
        console.print("\n[yellow]Visualización de log detenida.[/yellow]")
    except Exception as exc:
        console.print(f"[bold red]Error al leer logs:[/bold red] {exc}")


def menu_runs_status() -> None:
    """List recent runs, inspect status, or launch live interactive monitor."""
    console.print("\n[bold cyan]📊 Estado de Corridas y Monitoreo del Servicio[/bold cyan]")
    console.print(
        "  [bold cyan]1[/bold cyan]) [bold]Monitor de Carga en Vivo[/bold] (Dashboard interactivo tipo 'top')"
    )
    console.print(
        "  [bold cyan]2[/bold cyan]) [bold]Listar Corridas Registradas[/bold] (Tabla de corridas recientes)"
    )

    sub = Prompt.ask(
        "[bold green]Selecciona una acción[/bold green]", choices=["1", "2"], default="1"
    )
    if sub == "1":
        from docscraper.monitor.dashboard import run_live_monitor

        console.print(
            "[dim]Iniciando monitor en vivo (presiona Ctrl+C para volver al menú)...[/dim]"
        )
        with contextlib.suppress(KeyboardInterrupt):
            run_live_monitor()
    else:
        from docscraper.cli import list_runs

        try:
            list_runs(limit=10, json_output=False)
        except Exception as exc:
            console.print(f"[bold red]Error al listar corridas:[/bold red] {exc}")


def menu_system_info() -> None:
    """Display system diagnostics and active settings."""
    from docscraper.core.config import load_settings

    settings = load_settings()
    table = Table(title="Configuración y Entorno de docscraper", show_header=True)
    table.add_column("Parámetro", style="cyan")
    table.add_column("Valor Actual", style="white")

    table.add_row("Versión", f"v{__version__}")
    table.add_row("Python", sys.version.split()[0])
    table.add_row("Base de Datos (SQLite WAL)", str(settings.db_path))
    table.add_row("Directorio de Salida (out)", str(settings.output_dir))
    table.add_row("Concurrencia HTTP por Host", str(settings.http_concurrent_per_host))
    table.add_row("Timeout HTTP por Defecto", f"{settings.http_timeout_seconds}s")
    table.add_row("API Host / Puerto", f"{settings.api_host}:{settings.api_port}")

    console.print(table)


def show_main_menu() -> None:
    """Main interactive terminal loop."""
    while True:
        try:
            console.clear()
            print_banner()

            table = Table(title="Menú Principal de Opciones", show_header=False, box=None)
            table.add_column("Opción", style="bold cyan", width=6)
            table.add_column("Descripción", style="white")

            table.add_row(
                "[1]",
                "🌐 [bold]Rastrear Sitio de Documentación[/bold] (crawl-links con selección de layout)",
            )
            table.add_row(
                "[2]", "📄 [bold]Scrapear Enlaces desde Archivo o URLs[/bold] (run-links)"
            )
            table.add_row(
                "[3]", "🔍 [bold]Descubrir Enlaces sin Descargar[/bold] (discover / parse-links)"
            )
            table.add_row("[4]", "📁 [bold]Convertir HTML Local a Markdown[/bold] (convert)")
            table.add_row("[5]", "📜 [bold]Ver y Seguir Logs de Ejecución[/bold] (logs / tail)")
            table.add_row("[6]", "📊 [bold]Monitor de Carga y Corridas[/bold] (top / list)")
            table.add_row("[7]", "🚀 [bold]Iniciar Servidor Robyn y API[/bold] (serve)")
            table.add_row("[8]", "⚙️  [bold]Diagnóstico y Configuración del Sistema[/bold]")
            table.add_row("[0]", "🚪 [bold]Salir[/bold]")

            console.print(table)
            console.print("")

            choice = Prompt.ask(
                "[bold green]Selecciona una opción[/bold green]",
                choices=["1", "2", "3", "4", "5", "6", "7", "8", "0"],
                default="1",
            )

            if choice == "1":
                menu_crawl_docs()
            elif choice == "2":
                menu_scrape_links()
            elif choice == "3":
                menu_discover_links()
            elif choice == "4":
                from docscraper.cli import convert

                tech = Prompt.ask(
                    "[bold green]Tech slug para convertir (ej. react, actix)[/bold green]"
                )
                if tech.strip():
                    convert(tech=tech.strip())
            elif choice == "5":
                menu_view_logs()
            elif choice == "6":
                menu_runs_status()
            elif choice == "7":
                console.print(
                    "[bold cyan]Iniciando Robyn HTTP Server... (Presiona Ctrl+C para detener)[/bold cyan]"
                )
                from docscraper.cli import serve

                serve()
            elif choice == "8":
                menu_system_info()
            elif choice == "0":
                console.print("[cyan]¡Hasta luego![/cyan]")
                break

            console.print("\n[dim]Presiona Enter para continuar al menú...[/dim]")
            input()

        except (KeyboardInterrupt, EOFError):
            console.print("\n[yellow]Saliendo de docscraper...[/yellow]")
            break


__all__ = ["show_main_menu", "print_banner"]
