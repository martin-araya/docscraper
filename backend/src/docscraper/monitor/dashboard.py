"""Real-time service and run monitoring dashboard for docscraper.

Uses Rich Layout, Panels, Tables, and Live displays to present an interactive,
refreshing terminal view of service load, worker state, queue length,
speed (pages/sec), ETA, and active in-flight requests.
"""

from __future__ import annotations

import time
from datetime import UTC, datetime
from pathlib import Path

from rich.console import Console, Group
from rich.layout import Layout
from rich.live import Live
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from docscraper import __version__
from docscraper.core.config import load_settings
from docscraper.core.models import RunStatus
from docscraper.core.progress import calculate_run_progress
from docscraper.store import Store


def _format_seconds(seconds: float | None) -> str:
    """Format seconds into human readable duration (e.g., 2m 15s)."""
    if seconds is None or seconds < 0:
        return "--"
    secs = int(seconds)
    if secs < 60:
        return f"{secs}s"
    mins, s = divmod(secs, 60)
    if mins < 60:
        return f"{mins}m {s:02d}s"
    hrs, m = divmod(mins, 60)
    return f"{hrs}h {m:02d}m"


def _make_progress_bar(percent: float, width: int = 25) -> str:
    """Render an ASCII progress bar string (e.g. [██████░░░░░░] 50.0%)."""
    clamped = max(0.0, min(100.0, percent))
    filled = round((clamped / 100.0) * width)
    bar = "█" * filled + "░" * (width - filled)
    return f"[{bar}] {clamped:.1f}%"


def _find_target_run_id(store: Store, specified_run_id: str | None) -> str | None:
    """Resolve target run_id: specified one, or currently RUNNING, or latest run."""
    if specified_run_id:
        return specified_run_id
    running_runs = store.runs.list(status=RunStatus.RUNNING, limit=1)
    if running_runs:
        return running_runs[0].id
    latest_runs = store.runs.list(limit=1)
    if latest_runs:
        return latest_runs[0].id
    return None


def render_dashboard_layout(
    store: Store,
    run_id: str | None = None,
    db_path: Path | None = None,
) -> Layout:
    """Compose the Rich Layout representing current service load and progress."""
    now_str = datetime.now(UTC).strftime("%Y-%m-%d %H:%M:%S UTC")
    target_id = _find_target_run_id(store, run_id)

    # 1. Header Layout
    header_table = Table.grid(expand=True)
    header_table.add_column(justify="left")
    header_table.add_column(justify="right")
    db_name = db_path.name if db_path else "docscraper.sqlite"
    header_table.add_row(
        Text(f" 🚀 docscraper v{__version__}  •  Service & Load Monitor", style="bold cyan"),
        Text(f"DB: {db_name} (WAL)  •  {now_str} ", style="dim"),
    )
    header_panel = Panel(header_table, border_style="cyan", padding=(0, 1))

    # 2. Main content panels
    layout = Layout()
    layout.split_column(
        Layout(header_panel, name="header", size=3),
        Layout(name="body"),
        Layout(name="footer", size=10),
    )
    layout["body"].split_row(
        Layout(name="left", ratio=1),
        Layout(name="right", ratio=1),
    )

    if not target_id:
        empty_panel = Panel(
            Text(
                "No hay corridas registradas en la base de datos.\n"
                "Inicia un scrapeo con 'docscraper crawl-links <url>' o la API Robyn.",
                style="yellow",
                justify="center",
            ),
            title="Sin Actividad",
            border_style="yellow",
        )
        layout["left"].update(empty_panel)
        layout["right"].update(Panel(Text("Esperando trabajos...", style="dim"), title="Cola"))
        layout["footer"].update(
            Panel(Text("Presiona Ctrl+C para salir.", style="dim"), title="Controles")
        )
        return layout

    prog = calculate_run_progress(store, target_id)

    # Left Top: Execution Metrics
    metrics_table = Table.grid(expand=True, padding=(0, 1))
    metrics_table.add_column(style="bold white", width=16)
    metrics_table.add_column(style="cyan")

    metrics_table.add_row("Run ID:", Text(prog.run_id, style="bold yellow"))
    metrics_table.add_row("Tecnología:", f"{prog.tech} (v{prog.version})")
    status_style = (
        "green"
        if prog.status == "succeeded"
        else ("yellow" if prog.status == "running" else "white")
    )
    metrics_table.add_row("Estado Run:", Text(prog.status.upper(), style=f"bold {status_style}"))
    metrics_table.add_row("Etapa Actual:", prog.current_stage)
    metrics_table.add_row("Progreso:", _make_progress_bar(prog.progress.percent))
    metrics_table.add_row("Velocidad:", f"{prog.progress.speed_pages_per_sec:.2f} págs/seg")
    metrics_table.add_row("Transcurrido:", _format_seconds(prog.progress.elapsed_seconds))
    metrics_table.add_row("Tiempo Restante:", _format_seconds(prog.progress.eta_seconds))

    # Left Bottom: Page counts table
    pages_table = Table(title="Páginas por Estado", expand=True, show_header=True)
    pages_table.add_column("Total", justify="center")
    pages_table.add_column("Scraped", justify="center", style="green")
    pages_table.add_column("Convert", justify="center", style="cyan")
    pages_table.add_column("Pendientes", justify="center", style="yellow")
    pages_table.add_column("Fallidas", justify="center", style="red")

    pages_table.add_row(
        str(prog.progress.total_pages),
        str(prog.counts.scraped),
        str(prog.counts.converted),
        str(prog.counts.pending),
        str(prog.counts.failed),
    )

    left_group = Group(
        Panel(metrics_table, title="📈 Métricas de Ejecución", border_style="blue"),
        pages_table,
    )
    layout["left"].update(left_group)

    # Right: Queue & Active in-flight tasks
    jobs_table = Table(title="Estado de Cola y Workers", expand=True, show_header=True)
    jobs_table.add_column("En Cola", justify="center", style="yellow")
    jobs_table.add_column("En Ejecución", justify="center", style="bold green")
    jobs_table.add_column("Completados", justify="center", style="green")
    jobs_table.add_column("Fallidos", justify="center", style="red")

    jobs_table.add_row(
        str(prog.jobs.queued),
        str(prog.jobs.running),
        str(prog.jobs.succeeded),
        str(prog.jobs.failed),
    )

    active_tasks_table = Table(
        title=f"Tareas en Vuelo ({len(prog.active_tasks)} activas)", expand=True, show_header=True
    )
    active_tasks_table.add_column("Tipo", style="cyan", width=8)
    active_tasks_table.add_column("URL en Proceso", style="white")
    active_tasks_table.add_column("Tiempo", justify="right", style="yellow", width=8)

    if prog.active_tasks:
        for task in prog.active_tasks[:5]:
            url_display = (
                task.url
                if task.url and len(task.url) <= 45
                else f"{(task.url or '')[:20]}...{(task.url or '')[-22:]}"
            )
            active_tasks_table.add_row(task.kind, url_display, f"{task.elapsed_seconds:.1f}s")
    else:
        active_tasks_table.add_row("-", "Sin tareas activas en este instante", "-")

    right_group = Group(jobs_table, active_tasks_table)
    layout["right"].update(Panel(right_group, title="⚙️ Workers y Tareas", border_style="magenta"))

    # Footer: Recent activity log
    recent_table = Table(expand=True, show_header=True)
    recent_table.add_column("Timestamp", style="dim", width=12)
    recent_table.add_column("Estado", width=10)
    recent_table.add_column("HTTP", justify="center", width=6)
    recent_table.add_column("Latencia", justify="right", width=9)
    recent_table.add_column("URL", style="white")

    if prog.recent_activity:
        for item in prog.recent_activity[:4]:
            ts = item.timestamp[-8:] if item.timestamp and len(item.timestamp) >= 8 else "--"
            status_style = (
                "green"
                if item.status == "scraped"
                else ("cyan" if item.status == "converted" else "red")
            )
            http_code = str(item.http_status) if item.http_status else "-"
            lat = f"{item.elapsed_ms:.0f}ms" if item.elapsed_ms else "-"
            u_text = item.url if len(item.url) <= 65 else f"{item.url[:32]}...{item.url[-30:]}"
            recent_table.add_row(
                ts,
                Text(item.status, style=status_style),
                http_code,
                lat,
                u_text,
            )
    else:
        recent_table.add_row(
            "--", "esperando", "-", "-", "Aún no hay actividad reciente registrada."
        )

    footer_content = Group(
        recent_table,
        Text(" [q / Ctrl+C]: Salir  •  Refresco automático en tiempo real", style="dim italic"),
    )
    layout["footer"].update(
        Panel(footer_content, title="📜 Actividad Reciente del Pipeline", border_style="cyan")
    )

    return layout


def run_live_monitor(
    db_path: Path | None = None,
    run_id: str | None = None,
    refresh_per_second: float = 1.0,
    once: bool = False,
    console: Console | None = None,
) -> None:
    """Run the live terminal dashboard, continuously refreshing until interrupted."""
    cons = console or Console()
    settings = load_settings()
    target_db = db_path or settings.db_path

    if once:
        store = Store.open(target_db)
        try:
            layout = render_dashboard_layout(store, run_id=run_id, db_path=target_db)
            cons.print(layout)
        finally:
            store.close()
        return

    store = Store.open(target_db)
    try:
        with Live(
            render_dashboard_layout(store, run_id=run_id, db_path=target_db),
            console=cons,
            refresh_per_second=refresh_per_second,
            screen=True,
        ) as live:
            while True:
                time.sleep(1.0 / refresh_per_second)
                layout = render_dashboard_layout(store, run_id=run_id, db_path=target_db)
                live.update(layout)
    except KeyboardInterrupt:
        pass
    finally:
        store.close()
