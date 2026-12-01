"""Frontmatter model and builder for the Markdown output (Phase 11).

The frontmatter is a YAML block injected at the top of every converted
page. The schema mirrors the roadmap:

* ``title``           — page title (may be null when the page has no h1)
* ``source_url``      — canonical URL the page was scraped from
* ``tech``            — tech key (e.g. ``actix``, ``react``)
* ``version``         — concrete version (``1.0``, ``19.0``, …)
* ``scraped_at``      — ISO-8601 UTC timestamp
* ``content_hash``    — SHA-256 of the raw HTML, used for incrementalism
* ``breadcrumbs``     — list of section names
* ``parent``          — POSIX path of the parent page, or null
* ``order``           — ordering within the section
* ``license``         — license name from the SiteConfig

The model is intentionally small; per-adapter extras go through
``extra: dict[str, Any]`` so Fase 13+ can extend without breaking the
schema.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import AnyHttpUrl, BaseModel, ConfigDict, Field

from docscraper.core.errors import ConfigError
from docscraper.core.models import Page, SiteConfig


class Frontmatter(BaseModel):
    """The YAML frontmatter injected at the top of every Markdown page."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    title: str | None = None
    source_url: AnyHttpUrl
    tech: str = Field(min_length=1, pattern=r"^[a-z0-9][a-z0-9_-]*$")
    version: str = Field(min_length=1)
    scraped_at: datetime
    content_hash: str | None = None
    breadcrumbs: list[str] = Field(default_factory=list)
    parent: str | None = Field(
        default=None,
        description="POSIX path of the parent page (relative to out/{tech}/{version}/).",
    )
    order: int = 0
    license: str | None = None
    extra: dict[str, Any] = Field(default_factory=dict)


def build_frontmatter(
    page: Page,
    site: SiteConfig | None = None,
    *,
    parent: str | None = None,
    extra: dict[str, Any] | None = None,
) -> Frontmatter:
    """Build a :class:`Frontmatter` from a persisted :class:`Page`.

    Parameters
    ----------
    page:
        The page as stored in the SQLite ``pages`` table.
    site:
        The :class:`SiteConfig` for the page's tech. Used to populate
        ``license``. May be ``None`` if the YAML for the tech has not
        been loaded (e.g. ad-hoc convert runs); in that case the
        license is left empty.
    parent:
        Optional explicit parent path. If not given and the page has
        a ``parent_id``, the parent is left as ``None`` — Fase 12+ will
        resolve parent paths from the store.
    extra:
        Optional additional key-value pairs merged into the frontmatter.
    """
    if page.scraped_at is None:
        raise ConfigError(
            "page has no scraped_at; cannot build frontmatter",
            context={"page_id": page.id, "source_url": str(page.source_url)},
        )
    license_name: str | None = None
    if site is not None:
        license_name = site.license
    return Frontmatter(
        title=page.title,
        source_url=page.source_url,
        tech=page.tech,
        version=page.version,
        scraped_at=page.scraped_at,
        content_hash=page.content_hash,
        breadcrumbs=list(page.breadcrumbs),
        parent=parent,
        order=page.order,
        license=license_name,
        extra=extra or {},
    )


__all__ = ["Frontmatter", "build_frontmatter"]
