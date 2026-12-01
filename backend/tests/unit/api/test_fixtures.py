"""Tests for the promote-fixture helper (Phase 41)."""

from __future__ import annotations

import gzip
from pathlib import Path

import pytest

from docscraper.api.fixtures import PromoteError, promote_sample_to_fixture


def _write_sample(
    base: Path, *, name: str = "err-1.html.gz", body: bytes = b"<html>hello</html>"
) -> Path:
    target_dir = base / "errors" / "fp" / name
    target_dir.parent.mkdir(parents=True, exist_ok=True)
    target_dir.write_bytes(gzip.compress(body))
    return target_dir


def test_promote_writes_fixture_and_test_skeleton(tmp_path: Path) -> None:
    sample = _write_sample(tmp_path, body=b"<html>secret page</html>")
    result = promote_sample_to_fixture(
        sample_path=str(sample),
        tech="actix",
        name="broken_anchor",
        target_dir="tests/fixtures",
        cwd=tmp_path,
    )
    out = tmp_path / "tests" / "fixtures" / "actix" / "broken_anchor.html"
    test_path = tmp_path / "tests" / "unit" / "extract" / "test_actix_broken_anchor.py"
    assert Path(result["fixture_path"]) == out
    assert Path(result["test_path"]) == test_path
    assert out.read_bytes() == b"<html>secret page</html>"
    text = test_path.read_text(encoding="utf-8")
    assert "test_broken_anchor_fixture_exists" in text
    assert "test_broken_anchor_adapter_loads" in text
    assert "actix" in text
    assert result["sample_bytes"] == len(b"<html>secret page</html>")


def test_promote_409_when_existing_without_force(tmp_path: Path) -> None:
    sample = _write_sample(tmp_path)
    # Pre-create the fixture
    (tmp_path / "tests" / "fixtures" / "actix").mkdir(parents=True)
    (tmp_path / "tests" / "fixtures" / "actix" / "broken_anchor.html").write_bytes(b"old")
    with pytest.raises(PromoteError) as exc:
        promote_sample_to_fixture(
            sample_path=str(sample),
            tech="actix",
            name="broken_anchor",
            target_dir="tests/fixtures",
            cwd=tmp_path,
        )
    assert exc.value.status == 409
    # Original file untouched.
    assert (tmp_path / "tests" / "fixtures" / "actix" / "broken_anchor.html").read_bytes() == b"old"


def test_promote_force_overwrites(tmp_path: Path) -> None:
    sample = _write_sample(tmp_path, body=b"<html>new</html>")
    (tmp_path / "tests" / "fixtures" / "actix").mkdir(parents=True)
    (tmp_path / "tests" / "fixtures" / "actix" / "broken_anchor.html").write_bytes(b"old")
    result = promote_sample_to_fixture(
        sample_path=str(sample),
        tech="actix",
        name="broken_anchor",
        target_dir="tests/fixtures",
        force=True,
        cwd=tmp_path,
    )
    out = Path(result["fixture_path"])
    assert out.read_bytes() == b"<html>new</html>"


def test_promote_404_when_sample_missing(tmp_path: Path) -> None:
    with pytest.raises(PromoteError) as exc:
        promote_sample_to_fixture(
            sample_path=str(tmp_path / "missing.gz"),
            tech="actix",
            name="x",
            target_dir="tests/fixtures",
            cwd=tmp_path,
        )
    assert exc.value.status == 404


def test_promote_rejects_path_traversal(tmp_path: Path) -> None:
    sample = _write_sample(tmp_path)
    with pytest.raises(PromoteError) as exc:
        promote_sample_to_fixture(
            sample_path=str(sample),
            tech="actix",
            name="x",
            target_dir="../../../etc",
            cwd=tmp_path,
        )
    assert exc.value.status == 400
    # Also rejected via .. inside the path
    with pytest.raises(PromoteError) as exc2:
        promote_sample_to_fixture(
            sample_path=str(sample),
            tech="actix",
            name="x",
            target_dir="ok/../bad",
            cwd=tmp_path,
        )
    assert exc2.value.status == 400
