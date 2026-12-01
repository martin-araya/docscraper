"""Crawl planning module: section grouping, hierarchical mapping, and plan.md generation.

Implements the deterministic URL-to-file mapping rules:
- Root seed page -> index.md
- Node with descendants (prefix of other URLs) -> <path>/index.md
- Leaf node without descendants -> <path>.md
- Replaces document extensions (.html) with .md
- Detects dynamic sections from first relative segment
- Generates ASCII tree and writes plan.md before scraping begins
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from docscraper.crawl.hostname import derive_root_folder_name
from docscraper.crawl.scope import get_relative_path, is_url_in_seed_scope
from docscraper.discover.normalize import normalize_url
from docscraper.layout.strategy import compute_page_target


@dataclass
class PlannedPage:
    """A single page planned for crawling and file persistence."""

    url: str
    relative_path: str
    target_file: str
    section: str
    has_descendants: bool = False


@dataclass
class CrawlPlan:
    """The complete execution plan computed prior to scraping."""

    seed_url: str
    root_folder_name: str
    discovery_strategy: str
    concurrency: int
    pages: list[PlannedPage] = field(default_factory=list)
    sections_count: dict[str, int] = field(default_factory=dict)
    tree_text: str = ""
    collisions_resolved: dict[str, str] = field(default_factory=dict)
    layout_mode: str = "hierarchical"

    @property
    def total_urls(self) -> int:
        return len(self.pages)


def _build_ascii_tree(file_paths: list[str], root_name: str) -> str:
    """Generate a clean ASCII tree diagram for a list of relative file paths."""
    tree: dict[str, Any] = {}
    for p in file_paths:
        parts = p.split("/")
        curr = tree
        for part in parts:
            if part not in curr:
                curr[part] = {}
            curr = curr[part]

    lines: list[str] = [f"{root_name}/", "├── plan.md"]

    def _render(node: dict[str, Any], prefix: str = "") -> None:
        entries = sorted(node.keys(), key=lambda k: (len(node[k]) == 0, k))
        for idx, name in enumerate(entries):
            is_last = idx == len(entries) - 1
            connector = "└── " if is_last else "├── "
            display_name = f"{name}/" if node[name] else name
            lines.append(f"{prefix}{connector}{display_name}")
            extension = "    " if is_last else "│   "
            if node[name]:
                _render(node[name], prefix + extension)

    _render(tree)
    return "\n".join(lines)


def build_crawl_plan(
    seed_url: str,
    discovered_urls: list[str],
    *,
    discovery_strategy: str = "Sitemap XML / Cascade",
    concurrency: int = 4,
    root_folder_name: str | None = None,
    layout_mode: str = "hierarchical",
) -> CrawlPlan:
    """Build the deterministic file plan with selectable layout strategies."""
    cleaned_seed = seed_url.strip()
    if "://" not in cleaned_seed:
        cleaned_seed = "https://" + cleaned_seed
    canonical_seed = normalize_url(cleaned_seed)

    root_name = root_folder_name or derive_root_folder_name(canonical_seed)

    # Filter and deduplicate URLs in scope
    in_scope_urls: list[str] = []
    seen: set[str] = set()

    # Ensure seed URL itself is included
    if is_url_in_seed_scope(canonical_seed, canonical_seed):
        seen.add(canonical_seed)
        in_scope_urls.append(canonical_seed)

    for u in discovered_urls:
        if not u:
            continue
        full_u = u if "://" in u else "https://" + u
        canon = normalize_url(full_u)
        if canon not in seen and is_url_in_seed_scope(canon, canonical_seed):
            seen.add(canon)
            in_scope_urls.append(canon)

    # 1. Map each URL to its relative path
    url_to_rel: dict[str, str] = {}
    for u in in_scope_urls:
        rel = get_relative_path(u, canonical_seed)
        if rel is not None:
            url_to_rel[u] = rel

    all_rel_paths = set(url_to_rel.values())

    # 2. Determine target_file and section for each URL
    planned_pages: list[PlannedPage] = []
    used_targets: dict[str, str] = {}
    collisions: dict[str, str] = {}
    sections_count: dict[str, int] = {}

    # Sort URLs: root first, then by relative path
    sorted_urls = sorted(url_to_rel.keys(), key=lambda x: (url_to_rel[x] != "", url_to_rel[x]))

    for idx, u in enumerate(sorted_urls, start=1):
        rel = url_to_rel[u]

        if rel == "":
            section = "(root)"
            has_desc = len(all_rel_paths) > 1
        else:
            segments = rel.split("/")
            section = segments[0]
            prefix = rel + "/"
            has_desc = any(other.startswith(prefix) for other in all_rel_paths)

        target_file = compute_page_target(
            rel_path=rel,
            layout_mode=layout_mode,
            index=idx,
            has_descendants=has_desc,
        )

        # Check collisions
        if target_file in used_targets and used_targets[target_file] != u:
            counter = 2
            if target_file.endswith("/index.md"):
                base = target_file[:-9]
                candidate = f"{base}-{counter}/index.md"
                while candidate in used_targets:
                    counter += 1
                    candidate = f"{base}-{counter}/index.md"
            else:
                base = target_file[:-3]
                candidate = f"{base}-{counter}.md"
                while candidate in used_targets:
                    counter += 1
                    candidate = f"{base}-{counter}.md"
            collisions[u] = (
                f"{target_file} -> {candidate} (collision with {used_targets[target_file]})"
            )
            target_file = candidate

        used_targets[target_file] = u
        sections_count[section] = sections_count.get(section, 0) + 1

        planned_pages.append(
            PlannedPage(
                url=u,
                relative_path=rel,
                target_file=target_file,
                section=section,
                has_descendants=has_desc,
            )
        )

    # Sort sections: (root) first, then alphabetically
    sorted_sections = dict(
        sorted(sections_count.items(), key=lambda kv: (kv[0] != "(root)", kv[0]))
    )

    tree_text = _build_ascii_tree([p.target_file for p in planned_pages], root_name)

    return CrawlPlan(
        seed_url=canonical_seed,
        root_folder_name=root_name,
        discovery_strategy=discovery_strategy,
        concurrency=concurrency,
        pages=planned_pages,
        sections_count=sorted_sections,
        tree_text=tree_text,
        collisions_resolved=collisions,
        layout_mode=str(layout_mode),
    )


def generate_plan_markdown(plan: CrawlPlan) -> str:
    """Generate the full content of plan.md with metadata, tree, and URL table."""
    lines: list[str] = [
        f"# Plan de Scraping y Estructura de Archivos ({plan.root_folder_name})",
        "",
        "## 1. Metadatos del Plan",
        "",
        f"- **URL Semilla:** `{plan.seed_url}`",
        f"- **Carpeta Raíz Calculada:** `{plan.root_folder_name}`",
        f"- **Modo de Organización de Archivos:** `{plan.layout_mode}`",
        f"- **Estrategia de Descubrimiento:** {plan.discovery_strategy}",
        f"- **Total de URLs Únicas en Alcance:** {plan.total_urls}",
        f"- **Límite Global de Concurrencia:** {plan.concurrency} tareas simultáneas",
        "",
        "## 2. Secciones Dinámicas Detectadas",
        "",
        "| Sección | Cantidad de URLs |",
        "|---|---:|",
    ]

    for sec, count in plan.sections_count.items():
        lines.append(f"| `{sec}` | {count} |")

    lines.extend(
        [
            "",
            "## 3. Árbol de Carpetas y Archivos a Crear",
            "",
            "```text",
            plan.tree_text,
            "```",
            "",
        ]
    )

    if plan.collisions_resolved:
        lines.extend(
            [
                "## 4. Colisiones Resueltas Determinísticamente",
                "",
                "| URL | Resolución de Ruta |",
                "|---|---|",
            ]
        )
        for u, note in plan.collisions_resolved.items():
            lines.append(f"| `{u}` | {note} |")
        lines.append("")

    lines.extend(
        [
            "## 5. Mapeo Completo de URLs a Archivos de Salida",
            "",
            "| # | URL | Archivo Relativo | Sección |",
            "|---:|---|---|---|",
        ]
    )

    for idx, p in enumerate(plan.pages, start=1):
        lines.append(f"| {idx} | `{p.url}` | `{p.target_file}` | `{p.section}` |")

    lines.append("")
    return "\n".join(lines)


def persist_crawl_plan(plan: CrawlPlan, output_base_dir: Path) -> Path:
    """Create directory structure and write plan.md to <output_base_dir>/<root_folder_name>/plan.md."""
    root_dir = (
        output_base_dir
        if output_base_dir.name == plan.root_folder_name
        else output_base_dir / plan.root_folder_name
    )
    root_dir.mkdir(parents=True, exist_ok=True)

    # Pre-create all planned folder directories
    for p in plan.pages:
        target_path = root_dir / p.target_file
        target_path.parent.mkdir(parents=True, exist_ok=True)

    plan_md_path = root_dir / "plan.md"
    content = generate_plan_markdown(plan)
    plan_md_path.write_text(content, encoding="utf-8")
    return plan_md_path


def generate_summary_markdown(
    plan: CrawlPlan,
    *,
    total_planned: int,
    successful_count: int,
    failed_count: int,
    duration_seconds: float,
    failures: list[Any] | None = None,
    duplicate_count: int = 0,
) -> str:
    """Generate Markdown summary content for summary.md."""
    speed = round(successful_count / duration_seconds, 2) if duration_seconds > 0.1 else 0.0
    status_label = (
        "EXITOSO"
        if failed_count == 0
        else ("CON ADVERTENCIAS/FALLOS" if successful_count > 0 else "FALLIDO")
    )

    lines = [
        f"# Resumen de Ejecución de Scraping ({plan.root_folder_name})",
        "",
        f"- **Estado Global:** {status_label}",
        f"- **URL Semilla:** `{plan.seed_url}`",
        f"- **Duración Total:** {duration_seconds:.2f} segundos",
        f"- **Velocidad Promedio:** {speed} páginas/segundo",
        f"- **Total Planificado:** {total_planned}",
        f"- **Completadas Exitosamente:** {successful_count}",
        f"- **Duplicadas (omitidas):** {duplicate_count}",
        f"- **Fallidas:** {failed_count}",
        "",
        "## 1. Desglose de Secciones",
        "",
        "| Sección | Planificadas |",
        "|---|---:|",
    ]
    for sec, count in plan.sections_count.items():
        lines.append(f"| `{sec}` | {count} |")

    lines.extend(
        [
            "",
            "## 2. Archivos de Control",
            "",
            "- **Plan Mapeado:** `plan.md`",
            "- **Log Exhaustivo:** `crawl.log`",
            "- **Log Estructurado JSON:** `crawl.ndjson`",
            "- **Resumen JSON:** `summary.json`",
        ]
    )

    if failures:
        lines.extend(
            [
                "",
                "## 3. Detalle de Fallos y Diagnóstico",
                "",
                "| # | URL | Motivo | Causa Raíz | Sugerencia |",
                "|---:|---|---|---|---|",
            ]
        )
        for idx, f in enumerate(failures, start=1):
            url_str = getattr(f, "url", str(f[0] if isinstance(f, tuple) else ""))
            msg = getattr(f, "friendly_message", str(f[1] if isinstance(f, tuple) else "Error"))
            cause = getattr(f, "root_cause", "")
            sug = getattr(f, "suggested_fix", "-") or "-"
            lines.append(f"| {idx} | `{url_str}` | {msg} | {cause} | {sug} |")

    lines.append("")
    return "\n".join(lines)


__all__ = [
    "PlannedPage",
    "CrawlPlan",
    "build_crawl_plan",
    "generate_plan_markdown",
    "generate_summary_markdown",
    "persist_crawl_plan",
]
