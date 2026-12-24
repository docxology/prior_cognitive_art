"""Current-checkout license metadata must match the LICENSE file."""

from __future__ import annotations

import json
import tomllib
from pathlib import Path

import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[1]

LICENSE_IDENTIFIERS = {
    "Creative Commons Attribution-NonCommercial 4.0 International": "CC-BY-NC-4.0",
}


def _read_license_identifier() -> str:
    first_line = (PROJECT_ROOT / "LICENSE").read_text(encoding="utf-8").splitlines()[0].strip()
    return LICENSE_IDENTIFIERS[first_line]


def test_license_metadata_matches_license_file() -> None:
    expected = _read_license_identifier()

    citation = yaml.safe_load((PROJECT_ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    assert citation["license"] == expected

    codemeta = json.loads((PROJECT_ROOT / "codemeta.json").read_text(encoding="utf-8"))
    assert codemeta["license"].rstrip("/").endswith(expected)

    zenodo = json.loads((PROJECT_ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    assert zenodo["license"].upper() == expected.upper()

    config = yaml.safe_load((PROJECT_ROOT / "docs/manuscript/config.yaml").read_text(encoding="utf-8"))
    assert config["metadata"]["license"] == expected

    pyproject = tomllib.loads((PROJECT_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert pyproject["project"]["license"] == expected

    readme = (PROJECT_ROOT / "README.md").read_text(encoding="utf-8")
    assert f"· {expected} ·" in readme
