"""``docscraper extract-api`` — extract one MD per API item (Phase 15).

The :mod:`docscraper.extract.api_doc` adapters return multiple
:class:`APIItem` records per source URL. This CLI materialises each
record as a separate Markdown file under
``out/{tech}/{version}/{module}/{item_slug}/index.md`` and persists
it in the ``pages`` table. After every URL is processed, it
generates a module index ``out/{tech}/{version}/{module}/index.md``
with the list of items.

The CLI is idempotent: re-runs only process items without a
``markdown_path``. This gives us "interrumpir y reanudar" without
extra infrastructure.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from docscraper.core.models import Page, PageStatus, new_id
from docscraper.extract.api_doc import (
    APIDocAdapter as APIDocAdapterType,
)
from docscraper.extract.api_doc import (
    APIItem,
    render_item_markdown,
)
from docscraper.layout import page_outpath
from docscraper.store import Store

_FRONTMATTER_SITE = "tech: {tech}\nversion: '{version}'\nlicense: {license}\n"


@dataclass
class ExtractAPIResult:
    items_total: int = 0
    items_written: int = 0
    modules: int = 0


def _slugify_item(name: str) -> str:
    """Map an item name to a filesystem-friendly slug."""
    s = re.sub(r"[^A-Za-z0-9_-]+", "_", name)
    s = s.strip("_")
    return s.lower() or "item"


def _module_dir_for_url(url: str) -> str:
    """Return the module directory name for a URL."""
    from urllib.parse import urlsplit

    parts = urlsplit(url)
    path = parts.path.strip("/")
    if not path:
        return "root"
    # Use the last non-empty path segment as the module name.
    return path.split("/")[-1].replace(".html", "").replace(".htm", "") or "root"


def extract_api_for_tech(
    *,
    tech: str,
    version: str,
    base_url: str,
    out_root: Path,
    store: Store | None = None,
    source_url: str | None = None,
    source_html: str | None = None,
    adapter_name: str = "rustdoc",
    license: str | None = None,
) -> ExtractAPIResult:
    """Run the extraction loop for one ``source_url``.

    If ``source_url`` and ``source_html`` are provided, this function
    extracts items from that HTML. Otherwise it iterates the pages
    table for the tech/version and processes the ones with
    ``file_path`` set.
    """
    result = ExtractAPIResult()
    if source_url is not None and source_html is not None:
        urls_to_process: list[tuple[str, str]] = [(source_url, source_html)]
    elif store is not None:
        urls_to_process = []
        for page in store.pages.list_for_tech_version(tech, version):
            if not page.file_path:
                continue
            html_path = Path(page.file_path)
            if not html_path.exists():
                continue
            urls_to_process.append((str(page.source_url), html_path.read_text(encoding="utf-8")))
    else:
        return result
    adapter = _build_adapter(adapter_name, tech=tech)
    for url, html in urls_to_process:
        module = _module_dir_for_url(url)
        items = adapter.extract_items(html, url)
        result.items_total += len(items)
        for item in items:
            written = _write_item(
                item,
                out_root=out_root,
                tech=tech,
                version=version,
                module=module,
                source_url=url,
                license=license,
                store=store,
            )
            if written is not None:
                result.items_written += 1
    # Build the per-module index.
    if result.items_written > 0:
        _write_module_indexes(out_root=out_root, tech=tech, version=version)
        result.modules = sum(1 for d in (out_root / tech / version).iterdir() if d.is_dir())
    return result


def _build_adapter(name: str, *, tech: str) -> APIDocAdapterType:
    """Instantiate the adapter by name (Phase 15 set)."""
    from docscraper.extract.api_doc import (
        JavadocAdapter,
        RustdocAdapter,
        SphinxAdapter,
        TypeDocAdapter,
    )

    if name == "rustdoc":
        return RustdocAdapter()
    if name == "javadoc":
        return JavadocAdapter()
    if name == "typedoc":
        return TypeDocAdapter()
    if name == "sphinx":
        return SphinxAdapter()
    raise ValueError(f"unknown api adapter: {name!r}")


def _write_item(
    item: APIItem,
    *,
    out_root: Path,
    tech: str,
    version: str,
    module: str,
    source_url: str,
    license: str | None,
    store: Store | None,
) -> Path | None:
    """Write the per-item MD. Returns ``None`` if the file already
    exists (idempotent re-run).
    """
    slug = _slugify_item(item.name)
    item_source_url = f"{source_url}#{item.name}"
    md_path = page_outpath(
        item_source_url,
        tech=tech,
        version=version,
        out_root=out_root,
        base_url=None,
    )
    final_path = md_path.parent / slug / "index.md"
    if final_path.exists():
        return None
    final_path.parent.mkdir(parents=True, exist_ok=True)
    body = render_item_markdown(item)
    final_path.write_text(body, encoding="utf-8")
    if store is not None:
        now = datetime(2026, 10, 11, tzinfo=UTC)
        try:
            page = Page(
                id=new_id(),
                tech=tech,
                version=version,
                source_url=item_source_url,  # type: ignore[arg-type]
                status=PageStatus.SCRAPED,
                markdown_path=str(final_path),
                file_path=None,
                title=item.name,
                scraped_at=now,
                created_at=now,
                updated_at=now,
            )
            store.pages.upsert(page)
        except Exception:
            pass
    return final_path


def _write_module_indexes(*, out_root: Path, tech: str, version: str) -> int:
    """Generate ``{module}/index.md`` files listing their items."""
    base = out_root / tech / version
    if not base.exists():
        return 0
    count = 0
    for module_dir in sorted(p for p in base.iterdir() if p.is_dir()):
        # The "module dir" is a directory under tech/version/ that
        # contains ``{item}/index.md`` files (one per item). Build
        # the index from those.
        items = sorted(p for p in module_dir.iterdir() if p.is_dir() and (p / "index.md").exists())
        if not items:
            continue
        lines = [f"# {module_dir.name}\n", f"{len(items)} items\n"]
        for item_dir in items:
            rel = (item_dir / "index.md").relative_to(module_dir).as_posix()
            # Read the title from the first H1 of the item MD.
            md = (item_dir / "index.md").read_text(encoding="utf-8")
            first_line = next(
                (ln for ln in md.splitlines() if ln.startswith("# ")),
                f"# {item_dir.name}",
            )
            title = first_line.lstrip("# ").strip()
            lines.append(f"- [{title}]({rel})")
        index_path = module_dir / "index.md"
        if not index_path.exists() or (
            index_path.read_text(encoding="utf-8") != "\n".join(lines) + "\n"
        ):
            index_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        count += 1
    return count


__all__ = [
    "ExtractAPIResult",
    "extract_api_for_tech",
]
