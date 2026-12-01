"""``docscraper new-adapter <tech>`` — scaffold a new site adapter (Phase 16).

Generates a working scaffold for a new tech:

1. ``configs/sites/<tech>.yaml`` — declarative ``YAMLAdapter`` config
   (covers 80% of the cases) with a placeholder ``content_selector``
   and ``remove_selectors`` list.
2. ``tests/fixtures/<tech>/intro.html`` — a tiny HTML page that the
   unit test can load and assert on.
3. ``tests/unit/adapters/test_<tech>.py`` — a unit test that loads
   the YAML config, instantiates the ``YAMLAdapter``, and asserts
   that the fixture parses without error.
4. ``tests/integration/adapters/test_<tech>_pipeline.py`` — a
   pipeline test that runs ``extract + convert + layout`` on the
   fixture and asserts the result.

The CLI is idempotent: it refuses to overwrite an existing
``configs/sites/<tech>.yaml`` unless ``--force`` is passed. The
generated test file imports the YAML config, so editing the YAML
upstream flows into the test naturally.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

SITE_YAML_TEMPLATE = """\
tech: {tech}
name: {name}
base_url: {base_url}
needs_js: false
discoverers:
  - seeds
  - llms_txt
  - sitemap
  - nav_crawl
adapter_config:
  content_selector: main
  remove_selectors:
    - nav
    - footer
    - aside
    - "[class*=cookie]"
    - "[class*=consent]"
    - "[class*=banner]"
    - 'a[href*="edit"]'
    - 'a[href*="/edit/"]'
"""


INTRO_HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Introduction — {name}</title>
</head>
<body>
  <nav><a href="/">Home</a></nav>
  <main>
    <article>
      <h1>Introduction</h1>
      <p>Welcome to <strong>{name}</strong>.</p>
    </article>
  </main>
  <footer>© {name}</footer>
</body>
</html>
"""


UNIT_TEST_TEMPLATE = '''\
"""Unit tests for the {tech} adapter (Phase 16 scaffold)."""

from __future__ import annotations

import asyncio
from pathlib import Path

import pytest

from docscraper.core.models import SiteConfig
from docscraper.extract import get_adapter_for
from docscraper.extract.yaml_adapter import YAMLAdapter


@pytest.fixture
def {tech}_config() -> SiteConfig:
    import yaml

    raw = yaml.safe_load(
        Path("configs/sites/{tech}.yaml").read_text(encoding="utf-8")
    )
    return SiteConfig(**raw)


def test_{tech}_yaml_adapter_loads({tech}_config: SiteConfig) -> None:
    adapter = get_adapter_for({tech}_config)
    assert isinstance(adapter, YAMLAdapter)
    assert adapter.name == "{tech}"


def test_{tech}_yaml_adapter_extracts_main({tech}_config: SiteConfig) -> None:
    adapter = get_adapter_for({tech}_config)
    fixture = Path("tests/fixtures/{tech}/intro.html")
    if not fixture.exists():
        pytest.skip("fixture not generated yet")
    html = fixture.read_text(encoding="utf-8")
    page = asyncio.run(
        adapter.extract(html, "{base_url}/intro")
    )
    assert "Introduction" in page.content
    assert "© {name}" not in page.content  # footer stripped
'''


INTEGRATION_TEST_TEMPLATE = '''\
"""Integration tests for the {tech} pipeline (Phase 16 scaffold)."""

from __future__ import annotations

import asyncio
from pathlib import Path

import pytest

from docscraper.convert import convert as md_convert
from docscraper.core.models import SiteConfig
from docscraper.extract import get_adapter_for


@pytest.fixture
def {tech}_config() -> SiteConfig:
    import yaml

    raw = yaml.safe_load(
        Path("configs/sites/{tech}.yaml").read_text(encoding="utf-8")
    )
    return SiteConfig(**raw)


def test_{tech}_extract_convert_roundtrip({tech}_config: SiteConfig) -> None:
    adapter = get_adapter_for({tech}_config)
    fixture = Path("tests/fixtures/{tech}/intro.html")
    if not fixture.exists():
        pytest.skip("fixture not generated yet")
    html = fixture.read_text(encoding="utf-8")
    page = asyncio.run(
        adapter.extract(html, "{base_url}/intro")
    )
    md = md_convert(page.content).markdown
    assert "# Introduction" in md
    assert "Welcome to" in md
'''


@dataclass
class ScaffoldResult:
    config_path: Path
    fixture_path: Path
    unit_test_path: Path
    integration_test_path: Path
    skipped_existing: list[Path]


def new_adapter(
    tech: str,
    *,
    name: str | None = None,
    base_url: str | None = None,
    output_dir: Path = Path("configs/sites"),
    fixtures_dir: Path = Path("tests/fixtures"),
    tests_dir: Path = Path("tests"),
    force: bool = False,
) -> ScaffoldResult:
    """Generate the scaffold for a new tech.

    Returns a :class:`ScaffoldResult` with the paths of the 4 created
    files. Files that already exist are skipped unless ``force`` is
    set; they are recorded in ``skipped_existing``.
    """
    tech = tech.lower().strip()
    if not tech:
        raise ValueError("tech must be a non-empty string")
    name = name or tech.capitalize()
    base_url = base_url or f"https://{tech}.example.com/"
    output_dir.mkdir(parents=True, exist_ok=True)
    fixtures_dir.mkdir(parents=True, exist_ok=True)
    tests_dir.mkdir(parents=True, exist_ok=True)
    config_path = output_dir / f"{tech}.yaml"
    fixture_path = fixtures_dir / tech / "intro.html"
    fixture_path.parent.mkdir(parents=True, exist_ok=True)
    unit_test_path = tests_dir / "unit" / "adapters" / f"test_{tech}.py"
    integration_test_path = tests_dir / "integration" / "adapters" / f"test_{tech}_pipeline.py"
    unit_test_path.parent.mkdir(parents=True, exist_ok=True)
    integration_test_path.parent.mkdir(parents=True, exist_ok=True)
    skipped: list[Path] = []
    _write(
        config_path,
        SITE_YAML_TEMPLATE.format(tech=tech, name=name, base_url=base_url),
        force,
        skipped,
    )
    _write(fixture_path, INTRO_HTML_TEMPLATE.format(name=name), force, skipped)
    _write(
        unit_test_path,
        UNIT_TEST_TEMPLATE.format(tech=tech, name=name, base_url=base_url),
        force,
        skipped,
    )
    _write(
        integration_test_path,
        INTEGRATION_TEST_TEMPLATE.format(tech=tech, name=name, base_url=base_url),
        force,
        skipped,
    )
    return ScaffoldResult(
        config_path=config_path,
        fixture_path=fixture_path,
        unit_test_path=unit_test_path,
        integration_test_path=integration_test_path,
        skipped_existing=skipped,
    )


def _write(path: Path, content: str, force: bool, skipped: list[Path]) -> None:
    if path.exists() and not force:
        skipped.append(path)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


__all__ = [
    "ScaffoldResult",
    "new_adapter",
    "SITE_YAML_TEMPLATE",
    "INTRO_HTML_TEMPLATE",
    "UNIT_TEST_TEMPLATE",
    "INTEGRATION_TEST_TEMPLATE",
]
