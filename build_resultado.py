#!/usr/bin/env python3
"""Reorganiza el corpus de docscraper en `resultado/` con subcarpetas temáticas.

Usa el motor de la app (`docscraper.crawl.runner.execute_crawl_plan`) para
descargar y convertir cada URL de `lista.txt`, y después coloca cada `.md`
en `resultado/<carpeta-tematica>/<archivo>.md` con el frontmatter de la app.

Para no tocar el repo, los `configs/sites/*.yaml` se copian a un directorio
de configuración temporal donde se añade `google-crawling.yaml` (selectores
de devsite). El motor de la app resuelve `configs/sites/<tech>.yaml` relativa
al CWD, así que el crawl corre con ese CWD.

Ejemplo:
    cd backend && ./.venv/bin/python ../build_resultado.py \
        --stage /tmp/docscraper-lista/out --dest ../resultado
"""

from __future__ import annotations

import argparse
import asyncio
import contextlib
import hashlib
import html as html_mod
import os
import re
import shutil
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

from docscraper.crawl.plan import CrawlPlan, PlannedPage
from docscraper.crawl.runner import execute_crawl_plan
from docscraper.core.models import Page, PageStatus, SiteConfig
from docscraper.frontmatter import build_frontmatter, prepend

# (url, carpeta temática, nombre de archivo, tech)
ENTRIES: list[tuple[str, str, str, str]] = [
    # --- angular.dev ---
    ("https://angular.dev/style-guide", "angular-style-guide", "style-guide", "angular"),
    ("https://angular.dev/best-practices/security", "angular-security", "security", "angular"),
    (
        "https://angular.dev/ecosystem/service-workers/getting-started",
        "angular-service-workers",
        "getting-started",
        "angular",
    ),
    (
        "https://angular.dev/ecosystem/service-workers/custom-service-worker-scripts",
        "angular-service-workers",
        "custom-service-worker-scripts",
        "angular",
    ),
    (
        "https://angular.dev/ecosystem/service-workers/config",
        "angular-service-workers",
        "config",
        "angular",
    ),
    (
        "https://angular.dev/ecosystem/service-workers/communications",
        "angular-service-workers",
        "communications",
        "angular",
    ),
    (
        "https://angular.dev/ecosystem/service-workers/push-notifications",
        "angular-service-workers",
        "push-notifications",
        "angular",
    ),
    (
        "https://angular.dev/ecosystem/service-workers/devops",
        "angular-service-workers",
        "devops",
        "angular",
    ),
    (
        "https://angular.dev/ecosystem/service-workers/app-shell",
        "angular-service-workers",
        "app-shell",
        "angular",
    ),
    ("https://angular.dev/ecosystem/web-workers", "angular-web-workers", "web-workers", "angular"),
    (
        "https://angular.dev/ai/design-patterns",
        "angular-ai-design-patterns",
        "design-patterns",
        "angular",
    ),
    # --- developers.google.com/crawling/docs ---
    (
        "https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec?hl=es-419",
        "google-robots-txt",
        "robots-txt-spec",
        "google-crawling",
    ),
    (
        "https://developers.google.com/crawling/docs/robots-txt/submit-updated-robots-txt?hl=es-419",
        "google-robots-txt",
        "submit-updated-robots-txt",
        "google-crawling",
    ),
    (
        "https://developers.google.com/crawling/docs/robots-txt/useful-robots-txt-rules?hl=es-419",
        "google-robots-txt",
        "useful-robots-txt-rules",
        "google-crawling",
    ),
    (
        "https://developers.google.com/crawling/docs/robots-txt/create-robots-txt?hl=es-419",
        "google-robots-txt",
        "create-robots-txt",
        "google-crawling",
    ),
    (
        "https://developers.google.com/crawling/docs/crawl-budget?hl=es-419",
        "google-crawl-budget",
        "crawl-budget",
        "google-crawling",
    ),
    (
        "https://developers.google.com/crawling/docs/faceted-navigation?hl=es-419",
        "google-faceted-navigation",
        "faceted-navigation",
        "google-crawling",
    ),
    (
        "https://developers.google.com/crawling/docs/crawlers-fetchers/reduce-crawl-rate?hl=es-419",
        "google-crawlers-fetchers",
        "reduce-crawl-rate",
        "google-crawling",
    ),
    (
        "https://developers.google.com/crawling/docs/crawlers-fetchers/allow-google-agent?hl=es-419",
        "google-crawlers-fetchers",
        "allow-google-agent",
        "google-crawling",
    ),
    (
        "https://developers.google.com/crawling/docs/crawlers-fetchers/google-special-case-crawlers?hl=es-419",
        "google-crawlers-fetchers",
        "google-special-case-crawlers",
        "google-crawling",
    ),
    (
        "https://developers.google.com/crawling/docs/crawlers-fetchers/google-user-triggered-fetchers?hl=es-419",
        "google-crawlers-fetchers",
        "google-user-triggered-fetchers",
        "google-crawling",
    ),
    (
        "https://developers.google.com/crawling/docs/crawlers-fetchers/apis-user-agent?hl=es-419",
        "google-crawlers-fetchers",
        "apis-user-agent",
        "google-crawling",
    ),
    (
        "https://developers.google.com/crawling/docs/crawlers-fetchers/feedfetcher?hl=es-419",
        "google-crawlers-fetchers",
        "feedfetcher",
        "google-crawling",
    ),
    (
        "https://developers.google.com/crawling/docs/troubleshooting/http-status-codes?hl=es-419",
        "google-troubleshooting",
        "http-status-codes",
        "google-crawling",
    ),
    (
        "https://developers.google.com/crawling/docs/troubleshooting/dns-network-errors?hl=es-419",
        "google-troubleshooting",
        "dns-network-errors",
        "google-crawling",
    ),
    # `https://developers.google.com/crawling/docs/` (lista.txt) devuelve 404:
    # se usa la landing real de la sección, `/crawling/?hl=es-419`.
    (
        "https://developers.google.com/crawling/?hl=es-419",
        "google-crawling-docs",
        "crawling-docs",
        "google-crawling",
    ),
]

# Configuración de sitio para Google (devsite) usada solo en el directorio
# temporal de configuración: el cuerpo real es `div.devsite-article-body`,
# que excluye navegación, promos, widget de comentarios y pie de licencia.
# `remove_selectors` replica los valores por defecto de la app pero sin la
# regla `a[href*="edit"]`: elimina también enlaces legítimos como
# https://www.rfc-editor.org/rfc/rfc9309.html y con ello su texto.
GOOGLE_SITE_YAML = """tech: google-crawling
name: Google Crawling Docs
base_url: https://developers.google.com/crawling/
needs_js: false
license: CC BY 4.0
license_url: https://creativecommons.org/licenses/by/4.0/
adapter_config:
  content_selector: div.devsite-article-body
  remove_selectors:
    - nav
    - footer
    - aside
    - "[class*=cookie]"
    - "[class*=consent]"
    - "[role=banner]"
    - "header[class*=banner]"
    - ".banner"
    - "[class~=ad]"
    - "[class~=ads]"
    - "[class*=advert]"
    - "[class*=sponsor]"
    - "[role=navigation]"
    - "[role=contentinfo]"
    - 'a[href*="/edit/"]'
    - 'a[href*="/_edit/"]'
    - "form[role=search]"
    - noscript
"""

H1_RE = re.compile(r"^#\s+(.+)$", re.MULTILINE)
TAG_RE = re.compile(r"<[^>]+>")
STAGE_ROOT_NAME = "resultado"


@contextlib.contextmanager
def _chdir(path: Path):
    previous = Path.cwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(previous)


def _prepare_config_root(backend_dir: Path, stage_dir: Path) -> Path:
    """Crea un `configs/sites/` temporal con los YAML del repo + el de Google."""
    root = stage_dir / "cfgroot"
    sites = root / "configs" / "sites"
    sites.mkdir(parents=True, exist_ok=True)
    repo_sites = backend_dir / "configs" / "sites"
    if repo_sites.is_dir():
        for yaml_file in sorted(repo_sites.glob("*.yaml")):
            shutil.copy2(yaml_file, sites / yaml_file.name)
    (sites / "google-crawling.yaml").write_text(GOOGLE_SITE_YAML, encoding="utf-8")
    return root


def _load_site(tech: str) -> SiteConfig | None:
    """Carga `configs/sites/<tech>.yaml` si existe (para el campo `license`)."""
    import yaml

    path = Path("configs") / "sites" / f"{tech}.yaml"
    if not path.is_file():
        return None
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    site = SiteConfig(**raw)
    if not site.tech:
        site.tech = tech
    return site


def _build_plan(entries: list[tuple[str, str, str, str]], concurrency: int) -> CrawlPlan:
    pages = [
        PlannedPage(
            url=url,
            relative_path=folder,
            target_file=f"{folder}/{name}.md",
            section=folder,
        )
        for url, folder, name, _tech in entries
    ]
    sections: dict[str, int] = {}
    for _url, folder, _name, _tech in entries:
        sections[folder] = sections.get(folder, 0) + 1
    return CrawlPlan(
        seed_url=entries[0][0],
        root_folder_name=STAGE_ROOT_NAME,
        discovery_strategy="lista.txt (ad-hoc)",
        concurrency=concurrency,
        pages=pages,
        sections_count=dict(sorted(sections.items())),
        layout_mode="by-section",
    )


def _clean_title(raw: str | None) -> str | None:
    if not raw:
        return None
    title = TAG_RE.sub("", raw)
    title = html_mod.unescape(title)
    title = re.sub(r"\s+", " ", title).strip()
    return title or None


def _fetch_title(url: str) -> str | None:
    """Título de `<title>` para páginas cuyo cuerpo no trae H1 (landing pages)."""
    try:
        import httpx

        response = httpx.get(url, follow_redirects=True, timeout=30.0)
        match = re.search(r"<title[^>]*>(.*?)</title>", response.text, re.DOTALL | re.IGNORECASE)
        if not match:
            return None
        title = _clean_title(match.group(1))
        return title.split("|")[0].strip() if title else None
    except Exception:
        return None


def _frontmatter_text(
    url: str,
    tech: str,
    body: str,
    site: SiteConfig | None,
    title: str | None = None,
) -> str:
    """Añade el frontmatter de la app (title, source_url, scraped_at, license...)."""
    now = datetime.now(timezone.utc)
    title_match = H1_RE.search(body)
    resolved_title = (
        _clean_title(title_match.group(1)) if title_match else (title or _fetch_title(url))
    )
    page = Page(
        id=uuid.uuid4().hex,
        tech=tech,
        version="adhoc",
        source_url=url,
        title=resolved_title,
        status=PageStatus.SCRAPED,
        scraped_at=now,
        content_hash=hashlib.sha256(body.encode("utf-8")).hexdigest(),
        created_at=now,
        updated_at=now,
    )
    fm = build_frontmatter(page, site=site)
    return prepend(body, fm)


def _index_markdown(rows: list[tuple[str, str, str, int]], generated_at: str) -> str:
    """Genera el índice `resultado/index.md` agrupado por carpeta temática."""
    lines = [
        "# Índice del corpus",
        "",
        f"- **Páginas:** {len(rows)}",
        f"- **Carpetas temáticas:** {len({folder for folder, _n, _u, _s in rows})}",
        f"- **Generado:** {generated_at}",
        "- **Fuente:** `lista.txt` (descargado y convertido con `docscraper`)",
        "",
    ]
    by_folder: dict[str, list[tuple[str, str, int]]] = {}
    for folder, name, url, size in rows:
        by_folder.setdefault(folder, []).append((name, url, size))
    for folder in sorted(by_folder):
        files = sorted(by_folder[folder])
        lines.append(f"## `{folder}`")
        lines.append("")
        for name, url, size in files:
            lines.append(f"- [{name}.md]({folder}/{name}.md) — {size:,} bytes — <{url}>")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", required=True, type=Path, help="Directorio base del staging.")
    parser.add_argument("--dest", required=True, type=Path, help="Directorio final `resultado/`.")
    parser.add_argument("--backend", type=Path, default=None, help="Raíz de `backend/`.")
    parser.add_argument("--concurrency", type=int, default=4)
    parser.add_argument(
        "--no-mermaid-tables",
        action="store_true",
        help="No convertir tablas HTML a diagramas Mermaid.",
    )
    args = parser.parse_args()

    backend_dir = (
        args.backend.resolve()
        if args.backend is not None
        else (Path(__file__).resolve().parent / "backend")
    )
    stage_base = args.stage.resolve()
    dest = args.dest.resolve()
    dest.mkdir(parents=True, exist_ok=True)
    stage_base.mkdir(parents=True, exist_ok=True)
    staged_root = stage_base / STAGE_ROOT_NAME

    config_root = _prepare_config_root(backend_dir, stage_base)

    groups: dict[str, list[tuple[str, str, str, str]]] = {}
    for entry in ENTRIES:
        groups.setdefault(entry[3], []).append(entry)

    failed_urls: dict[str, str] = {}
    with _chdir(config_root):
        for tech, entries in groups.items():
            plan = _build_plan(entries, args.concurrency)
            print(f"[{tech}] raspando {len(entries)} URLs…", flush=True)
            result = asyncio.run(
                execute_crawl_plan(
                    plan,
                    output_base_dir=stage_base,
                    tech=tech,
                    mermaid_tables=not args.no_mermaid_tables,
                )
            )
            print(
                f"[{tech}] ok={result.successful_count} fallidas={result.failed_count} "
                f"({result.duration_seconds:.2f}s)"
            )
            for url, err in result.failed_urls:
                failed_urls[url] = err

        site_cache: dict[str, SiteConfig | None] = {}
        rows: list[tuple[str, str, str, int]] = []
        missing: list[tuple[str, str, str, str]] = []

        for url, folder, name, tech in ENTRIES:
            staged = staged_root / folder / f"{name}.md"
            if not staged.is_file():
                missing.append((url, folder, name, failed_urls.get(url, "no encontrado en staging")))
                continue
            body = staged.read_text(encoding="utf-8")
            if tech not in site_cache:
                site_cache[tech] = _load_site(tech)
            target = dest / folder / f"{name}.md"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(
                _frontmatter_text(url, tech, body, site_cache[tech]), encoding="utf-8"
            )
            rows.append((folder, name, url, target.stat().st_size))

    index_rows = sorted(rows, key=lambda r: (r[0], r[1]))
    (dest / "index.md").write_text(
        _index_markdown(index_rows, datetime.now(timezone.utc).isoformat(timespec="seconds")),
        encoding="utf-8",
    )

    expected = {f"{folder}/{name}.md" for _u, folder, name, _t in ENTRIES}
    orphans = sorted(
        p.relative_to(staged_root).as_posix()
        for p in staged_root.rglob("*.md")
        if p.name != "summary.md" and p.relative_to(staged_root).as_posix() not in expected
    )

    print("\n=== REPORTE ===")
    print(f"OK: {len(rows)}/{len(ENTRIES)}")
    if missing:
        print(f"\nFALTANTES ({len(missing)}):")
        for url, folder, name, err in missing:
            print(f"  - {url}\n      -> {folder}/{name}.md ({err})")
    else:
        print("FALTANTES: ninguno")
    print(f"\nHUÉRFANOS en staging: {len(orphans)}")
    for o in orphans:
        print(f"  - {o}")
    print(f"\nDestino: {dest}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
