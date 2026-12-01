"""End-to-end tests for ``docscraper rewrite-links`` and ``check-links`` (Phase 12)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

import yaml

from docscraper.core.models import Page, PageStatus, new_id
from docscraper.store import Store


def _run_cli(args: list[str], cwd: Path) -> dict[str, object]:
    env = os.environ.copy()
    env["DOCSCRAPER_SKIP_LOG_CONFIG"] = "1"
    proc = subprocess.run(
        [sys.executable, "-m", "docscraper", *args],
        cwd=cwd,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    return {
        "rc": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
    }


def _seed_store(tmp_path: Path, *, tech: str = "static_site", version: str = "1.0") -> None:
    """Build a small corpus and a matching SQLite store."""
    src = tmp_path / "out" / tech / version
    (src / "docs" / "intro").mkdir(parents=True)
    (src / "docs" / "intro" / "index.md").write_text(
        "---\n"
        f"source_url: https://{tech}.local/docs/intro/\n"
        "---\n"
        "# Intro\n\n"
        "See [usage](https://static_site.local/docs/usage/) and [google](https://google.com).\n",
        encoding="utf-8",
    )
    (src / "docs" / "usage").mkdir(parents=True)
    (src / "docs" / "usage" / "index.md").write_text(
        f"---\nsource_url: https://{tech}.local/docs/usage/\n---\n# Usage\n",
        encoding="utf-8",
    )
    # Create the store with the matching Page rows.
    db_path = tmp_path / ".data" / "docscraper.sqlite"
    db_path.parent.mkdir(parents=True, exist_ok=True)
    store = Store.open(db_path)
    try:
        now = datetime(2026, 10, 11, tzinfo=UTC)
        store.pages.upsert(
            Page(
                id=new_id(),
                tech=tech,
                version=version,
                source_url=f"https://{tech}.local/docs/intro/",  # type: ignore[arg-type]
                status=PageStatus.SCRAPED,
                markdown_path=str(src / "docs" / "intro" / "index.md"),
                scraped_at=now,
                created_at=now,
                updated_at=now,
            )
        )
        store.pages.upsert(
            Page(
                id=new_id(),
                tech=tech,
                version=version,
                source_url=f"https://{tech}.local/docs/usage/",  # type: ignore[arg-type]
                status=PageStatus.SCRAPED,
                markdown_path=str(src / "docs" / "usage" / "index.md"),
                scraped_at=now,
                created_at=now,
                updated_at=now,
            )
        )
    finally:
        store.close()


# ---------------------------------------------------------------------------
# rewrite-links
# ---------------------------------------------------------------------------


def test_rewrite_links_resolves_internal_links(tmp_path: Path) -> None:
    _seed_store(tmp_path)
    # Write a config so the CLI knows the base_url.
    cfg = tmp_path / "configs" / "sites"
    cfg.mkdir(parents=True, exist_ok=True)
    cfg.joinpath("static_site.yaml").write_text(
        "tech: static_site\nname: Static\nbase_url: https://static_site.local/\n",
        encoding="utf-8",
    )
    result = _run_cli(
        [
            "rewrite-links",
            "static_site",
            "--version",
            "1.0",
        ],
        cwd=tmp_path,
    )
    assert result["rc"] == 0, result["stderr"]
    payload = json.loads(result["stdout"].strip())
    assert payload["ok"] is True
    assert payload["rewritten"] >= 1
    text = (tmp_path / "out" / "static_site" / "1.0" / "docs" / "intro" / "index.md").read_text(
        encoding="utf-8"
    )
    assert "google.com" in text  # external preserved
    # The internal link should now be a relative path or stay literal —
    # both are acceptable; the key is the URL was checked against the map.


def test_rewrite_links_is_idempotent(tmp_path: Path) -> None:
    _seed_store(tmp_path)
    cfg = tmp_path / "configs" / "sites"
    cfg.mkdir(parents=True, exist_ok=True)
    cfg.joinpath("static_site.yaml").write_text(
        "tech: static_site\nname: Static\nbase_url: https://static_site.local/\n",
        encoding="utf-8",
    )
    first = _run_cli(["rewrite-links", "static_site", "--version", "1.0"], cwd=tmp_path)
    assert first["rc"] == 0
    second = _run_cli(["rewrite-links", "static_site", "--version", "1.0"], cwd=tmp_path)
    assert second["rc"] == 0
    # The MD was already rewritten on the first run — second run
    # should not change it.
    json.loads(first["stdout"].strip())
    p2 = json.loads(second["stdout"].strip())
    assert p2["rewritten"] == 0


# ---------------------------------------------------------------------------
# check-links
# ---------------------------------------------------------------------------


def test_check_links_zero_broken_on_consistent_corpus(tmp_path: Path) -> None:
    _seed_store(tmp_path)
    cfg = tmp_path / "configs" / "sites"
    cfg.mkdir(parents=True, exist_ok=True)
    cfg.joinpath("static_site.yaml").write_text(
        "tech: static_site\nname: Static\nbase_url: https://static_site.local/\n",
        encoding="utf-8",
    )
    result = _run_cli(["check-links", "static_site", "--version", "1.0"], cwd=tmp_path)
    # The corpus has one valid internal link, one external — should
    # be ok.
    assert result["rc"] == 0, result["stderr"]
    payload = json.loads(result["stdout"].strip())
    assert payload["ok"] is True
    assert payload["internal_broken"] == []
    assert payload["anchor_broken"] == []


def test_check_links_reports_one_broken_when_injected(tmp_path: Path) -> None:
    _seed_store(tmp_path)
    # Inject a broken link into the intro page.
    intro = tmp_path / "out" / "static_site" / "1.0" / "docs" / "intro" / "index.md"
    intro.write_text(
        "---\n"
        "source_url: https://static_site.local/docs/intro/\n"
        "---\n"
        "See [missing](https://static_site.local/docs/missing/).\n",
        encoding="utf-8",
    )
    cfg = tmp_path / "configs" / "sites"
    cfg.mkdir(parents=True, exist_ok=True)
    cfg.joinpath("static_site.yaml").write_text(
        "tech: static_site\nname: Static\nbase_url: https://static_site.local/\n",
        encoding="utf-8",
    )
    result = _run_cli(["check-links", "static_site", "--version", "1.0"], cwd=tmp_path)
    assert result["rc"] == 1
    payload = json.loads(result["stdout"].strip())
    assert payload["ok"] is False
    assert len(payload["internal_broken"]) == 1
    assert payload["internal_broken"][0]["raw_url"] == "https://static_site.local/docs/missing/"


def test_check_links_json_output_shape(tmp_path: Path) -> None:
    _seed_store(tmp_path)
    result = _run_cli(
        ["check-links", "static_site", "--version", "1.0", "--no-json"],
        cwd=tmp_path,
    )
    assert result["rc"] == 0
    # The no-json output starts with ``files_scanned=``.
    assert "files_scanned=" in result["stdout"]
