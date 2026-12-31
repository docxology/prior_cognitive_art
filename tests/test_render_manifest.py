import json
from pathlib import Path

import pytest

from src.render_manifest import (
    render_input_digest,
    stamp_render_input_fingerprint,
    validate_render_manifest,
    write_render_manifest,
)


@pytest.fixture
def rendered_package(tmp_path: Path) -> Path:
    output = tmp_path / "output"
    sources = output / "manuscript"
    sources.mkdir(parents=True)
    first = sources / "00_abstract.md"
    first.write_text("A conceptual manuscript.\n", encoding="utf-8")
    stamp_render_input_fingerprint(tmp_path)
    for surface in ("pdf", "web"):
        directory = output / surface
        directory.mkdir()
        (directory / "_combined_manuscript.md").write_text(
            first.read_text(encoding="utf-8"), encoding="utf-8"
        )
    (output / "web" / "index.html").write_text("<html>Reader</html>", encoding="utf-8")
    write_render_manifest(tmp_path)
    assert validate_render_manifest(tmp_path) == []
    return tmp_path


def test_render_manifest_rejects_changed_inputs_and_rendered_files(rendered_package: Path) -> None:
    output = rendered_package / "output"
    (output / "manuscript" / "01_addendum.md").write_text("New source text.\n", encoding="utf-8")
    (output / "pdf" / "_combined_manuscript.md").write_text("Unstamped replacement.\n", encoding="utf-8")
    (output / "web" / "index.html").unlink()

    issues = validate_render_manifest(rendered_package)
    assert "render_manifest.json source_digest does not match hydrated manuscript" in issues
    assert "render_manifest.json source_files do not match hydrated manuscript" in issues
    assert "output/pdf/_combined_manuscript.md is stale relative to hydrated manuscript" in issues
    assert "render_manifest.json fingerprint drifts for output/pdf/_combined_manuscript.md" in issues
    assert "render output hash drift: output/pdf/_combined_manuscript.md" in issues
    assert "render_manifest.json output set does not match rendered output files" in issues
    assert "render output is missing: output/web/index.html" in issues


def test_render_manifest_rejects_incomplete_and_unreadable_records(rendered_package: Path) -> None:
    receipt = rendered_package / "output" / "reports" / "render_manifest.json"
    payload = json.loads(receipt.read_text(encoding="utf-8"))
    payload.pop("render_fingerprints")
    payload.pop("outputs")
    receipt.write_text(json.dumps(payload), encoding="utf-8")

    issues = validate_render_manifest(rendered_package)
    assert "render_manifest.json render_fingerprints is missing" in issues
    assert "render_manifest.json outputs is missing" in issues

    receipt.write_text("{", encoding="utf-8")
    assert validate_render_manifest(rendered_package)[0].startswith(
        "cannot parse output/reports/render_manifest.json:"
    )


def test_render_manifest_requires_hydrated_sources(rendered_package: Path) -> None:
    (rendered_package / "output" / "manuscript" / "00_abstract.md").unlink()
    assert validate_render_manifest(rendered_package)[0].startswith(
        "cannot hash hydrated manuscript for render freshness:"
    )


@pytest.mark.parametrize("opening", ["# Abstract\n\n", "# Abstract\n\n\n", ""])
def test_fingerprint_preserves_content_and_opening_heading(tmp_path: Path, opening: str) -> None:
    sources = tmp_path / "output" / "manuscript"
    sources.mkdir(parents=True)
    first = sources / "00_abstract.md"
    body = "A conceptual manuscript.\n"
    first.write_text(opening + body, encoding="utf-8")
    digest = render_input_digest(tmp_path)
    marker = f"<!-- prior-cognitive-art-render-input: {digest} -->\n\n"
    # Include migration from a previously stamped input.
    first.write_text(marker + opening + body, encoding="utf-8")
    for _ in range(2):
        assert stamp_render_input_fingerprint(tmp_path) == digest
        assert first.read_text(encoding="utf-8") == opening + marker + body
        assert render_input_digest(tmp_path) == digest
    first.write_text(opening + marker + body + "New material.\n", encoding="utf-8")
    assert render_input_digest(tmp_path) != digest
