"""Turn the TUI forms into ``docscraper`` command lines.

Pure functions: no Textual, no processes. Every form validates itself and
raises :class:`FormError` with a message meant for the user.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from docscraper.crawl.hostname import derive_root_folder_name
from docscraper.crawl.single_file import single_file_name

LAYOUTS: tuple[tuple[str, str], ...] = (
    ("Árbol: carpetas según las URLs", "hierarchical"),
    ("Plano: todo en una carpeta", "flat"),
    ("Por sección: una carpeta por sección", "by-section"),
    ("Numerado: 001-..., 002-...", "numbered"),
    ("Anidado: carpeta/index.md (Notion)", "nested"),
)

STAGES: tuple[tuple[str, str], ...] = (
    ("Descubrir", "discover"),
    ("Descargar", "fetch"),
    ("Convertir", "convert"),
    ("Validar", "validate"),
    ("Revisar enlaces", "link_check"),
    ("Exportar a Notion", "export"),
)
DEFAULT_STAGES = ("discover", "fetch", "convert", "validate")

EXPORT_TARGETS: tuple[tuple[str, str], ...] = (
    ("ZIP para Notion", "notion-zip"),
    ("Notion (API)", "notion"),
    ("Obsidian", "obsidian"),
    ("AppFlowy (ZIP)", "appflowy"),
)

_SLUG = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")


class FormError(ValueError):
    """Invalid form value. ``field`` is the id of the widget to focus."""

    def __init__(self, field: str, message: str) -> None:
        super().__init__(message)
        self.field = field


def normalize_doc_url(raw: str) -> str:
    """Return a full http(s) URL, adding ``https://`` when it is missing."""
    text = raw.strip()
    if not text:
        raise FormError("url", "Escribe una URL.")
    if "://" not in text:
        text = "https://" + text
    try:
        parts = urlsplit(text)
        host = parts.hostname or ""
        _ = parts.port
    except ValueError:
        host = ""
    local = host in {"localhost", "127.0.0.1"}
    if (
        not host
        or parts.scheme not in {"http", "https"}
        or ("." not in host and not local)
        or any(c.isspace() for c in text)
    ):
        raise FormError("url", f"No parece una URL válida: {raw.strip()}")
    return text


def parse_count(field: str, label: str, raw: str, *, optional: bool = False) -> int | None:
    """Parse a positive integer typed by the user."""
    text = raw.strip()
    if not text and optional:
        return None
    if not text.isdecimal() or int(text) < 1:
        raise FormError(field, f"{label}: escribe un número mayor que 0.")
    return int(text)


def check_slug(field: str, label: str, raw: str) -> str:
    """Validate a name that becomes a folder."""
    text = raw.strip()
    if not _SLUG.fullmatch(text):
        raise FormError(field, f"{label}: usa letras, números, guiones o puntos.")
    return text


@dataclass(frozen=True)
class CrawlForm:
    """Options of the "Rastrear" mode."""

    url: str
    tech: str = ""
    folder: str = ""
    layout: str = "hierarchical"
    limit: int | None = None
    concurrency: int = 4
    bundle: bool = False
    mermaid: bool = True
    dedupe: bool = True
    insecure: bool = False

    @property
    def folder_name(self) -> str:
        return self.folder or self.tech or derive_root_folder_name(self.url)

    def preview_args(self, scratch: Path) -> list[str]:
        """Discover only. Everything it writes stays under ``scratch``."""
        args = ["crawl-links", self.url, "--no-scrape", "--json"]
        args += ["-o", str(scratch / self.folder_name), "-l", self.layout]
        if self.tech:
            args += ["-t", self.tech]
        if self.insecure:
            args.append("--insecure")
        return args

    def start_args(self, output_dir: Path, preview: Preview | None = None) -> list[str]:
        """Download everything, reusing ``preview`` when there is one."""
        tech = self.tech or (preview.tech if preview else "")
        args = ["crawl-links", self.url, "--scrape", "-c", str(self.concurrency)]
        args += ["-o", str(output_dir / self.folder_name), "-l", self.layout]
        if tech:
            args += ["-t", tech]
        if self.limit is not None:
            args += ["-n", str(self.limit)]
        if preview is not None:
            args += ["--discovered-list", str(preview.links_file)]
        args.append("--bundle" if self.bundle else "--no-bundle")
        args.append("--mermaid-tables" if self.mermaid else "--no-mermaid-tables")
        args.append("--dedupe" if self.dedupe else "--no-dedupe")
        if self.insecure:
            args.append("--insecure")
        return args


@dataclass(frozen=True)
class WebForm:
    """Options of the "Web a .md" mode."""

    url: str
    only_page: bool = False
    name: str = ""
    limit: int | None = None
    concurrency: int = 4

    @property
    def file_name(self) -> str:
        name = self.name.removesuffix(".md")
        return f"{name or single_file_name(self.url, only_page=self.only_page)}.md"

    def start_args(self, folder: Path) -> list[str]:
        args = ["web", self.url, "-o", str(folder / self.file_name), "--json"]
        args += ["-c", str(self.concurrency)]
        if self.only_page:
            args.append("--only-page")
        if self.limit is not None:
            args += ["-n", str(self.limit)]
        return args


@dataclass(frozen=True)
class Preview:
    """What a discovery found."""

    total: int
    sections: dict[str, int]
    tech: str
    links_file: Path


def parse_preview(stdout: str, scratch: Path, form: CrawlForm) -> Preview:
    """Read the result of :meth:`CrawlForm.preview_args`."""
    payload = extract_json(stdout)
    plans = payload.get("plans") or []
    if not plans:
        raise ValueError("el descubrimiento no devolvió ningún plan")
    tech = str(payload.get("tech") or "")
    return Preview(
        total=int(plans[0]["total_urls"]),
        sections={str(k): int(v) for k, v in plans[0]["sections"].items()},
        tech="" if tech == "adhoc" else tech,
        links_file=scratch / form.folder_name / "discovered" / "all_associated_links.txt",
    )


def extract_json(stdout: str) -> dict[str, Any]:
    """Return the JSON object that ends a command's output.

    Commands print progress lines before the object, which is either one
    line or an indented block starting with ``{`` on its own line.
    """
    lines = stdout.splitlines()
    for start in range(len(lines) - 1, -1, -1):
        if not lines[start].startswith("{"):
            continue
        try:
            value = json.loads("\n".join(lines[start:]))
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            return value
    raise ValueError("la salida del comando no contiene un resultado")


@dataclass(frozen=True)
class LinksForm:
    """Options of the "Lista URLs" mode."""

    source: str
    tech: str = "adhoc"
    limit: int | None = None
    concurrency: int = 2
    render_js: bool = False
    associated: bool = False
    mermaid: bool = True
    dedupe: bool = True

    def start_args(self) -> list[str]:
        args = ["run-links", self.source, "-t", self.tech, "-c", str(self.concurrency)]
        if self.limit is not None:
            args += ["-n", str(self.limit)]
        if self.render_js:
            args.append("--render-js")
        if self.associated:
            args.append("--crawl-associated")
        args.append("--mermaid-tables" if self.mermaid else "--no-mermaid-tables")
        args.append("--dedupe" if self.dedupe else "--no-dedupe")
        return args


@dataclass(frozen=True)
class PipelineForm:
    """Options of the "Pipeline" mode."""

    tech: str
    version: str
    stages: tuple[str, ...] = DEFAULT_STAGES
    limit: int | None = None
    force: bool = False

    def start_args(self) -> list[str]:
        if not self.stages:
            raise FormError("stages", "Elige al menos una etapa.")
        args = ["run", self.tech, "--version", self.version, "--stages", ",".join(self.stages)]
        if self.limit is not None:
            args += ["--limit", str(self.limit)]
        if self.force:
            args.append("--force")
        return args


def validate_args(tech: str, version: str) -> list[str]:
    return ["validate", tech, "--version", version]


def export_args(
    tech: str,
    version: str,
    target: str,
    *,
    vault: str = "",
    download_images: bool = False,
) -> list[str]:
    """Build the export command. ``vault`` only applies to Obsidian."""
    args = ["export", tech, "--version", version, "--target", target]
    if target == "obsidian" and vault.strip():
        args += ["--vault", str(Path(vault.strip()).expanduser())]
    if download_images and target in {"obsidian", "appflowy"}:
        args.append("--download-images")
    return args


__all__ = [
    "DEFAULT_STAGES",
    "EXPORT_TARGETS",
    "LAYOUTS",
    "STAGES",
    "CrawlForm",
    "FormError",
    "LinksForm",
    "PipelineForm",
    "Preview",
    "WebForm",
    "check_slug",
    "export_args",
    "extract_json",
    "normalize_doc_url",
    "parse_count",
    "parse_preview",
    "validate_args",
]
