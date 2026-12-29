"""Locate the per-technology site configs (``<tech>.yaml``).

``./configs/sites`` always wins, so a checkout or a user override behaves
as before. An installed docscraper (Homebrew, ``uv tool``) ships the
default configs in its environment and uses them as a fallback.
"""

from __future__ import annotations

import logging
import sys
from pathlib import Path

import yaml

from docscraper.core.models import SiteConfig

logger = logging.getLogger("docscraper.core.sites")

LOCAL_SITES_DIR = Path("configs") / "sites"


def bundled_sites_dir() -> Path:
    """Directory with the configs installed next to the package.

    ``[tool.uv.build-backend.data]`` in ``pyproject.toml`` puts them there.
    """
    return Path(sys.prefix) / "sites"


def site_dirs() -> list[Path]:
    """Existing config directories, highest priority first."""
    return [d for d in (LOCAL_SITES_DIR, bundled_sites_dir()) if d.is_dir()]


def site_config_path(tech: str) -> Path:
    """Return the config file for ``tech``.

    When no file exists the local path is returned, so callers can keep
    reporting ``configs/sites/<tech>.yaml`` as the missing file.
    """
    for directory in site_dirs():
        candidate = directory / f"{tech}.yaml"
        if candidate.is_file():
            return candidate
    return LOCAL_SITES_DIR / f"{tech}.yaml"


def load_site_configs() -> list[SiteConfig]:
    """Load every valid site config, sorted by file name."""
    files: dict[str, Path] = {}
    for directory in reversed(site_dirs()):
        files.update({path.name: path for path in directory.glob("*.yaml")})
    configs: list[SiteConfig] = []
    for name in sorted(files):
        try:
            raw = yaml.safe_load(files[name].read_text(encoding="utf-8")) or {}
            configs.append(SiteConfig(**raw))
        except Exception as exc:
            logger.debug("could not load site config %s: %s", files[name], exc)
    return configs


__all__ = [
    "LOCAL_SITES_DIR",
    "bundled_sites_dir",
    "load_site_configs",
    "site_config_path",
    "site_dirs",
]
