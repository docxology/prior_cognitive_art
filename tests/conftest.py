"""Pytest configuration for prior_cognitive_art tests."""

import os
import shutil
import sys
from pathlib import Path

import pytest

# Force headless backend for matplotlib in tests
os.environ.setdefault("MPLBACKEND", "Agg")

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.join(ROOT, "src")
candidate_roots = [
    os.getcwd(),
    os.path.abspath(os.path.join(ROOT, "..", "..", "..")),
    os.path.abspath(os.path.join(ROOT, "..", "..", "..", "template")),
]
REPO_ROOT = next((path for path in candidate_roots if os.path.isdir(os.path.join(path, "infrastructure"))), candidate_roots[1])
for _path in (REPO_ROOT, SRC):
    if _path not in sys.path:
        sys.path.insert(0, _path)

PROJECT_ROOT = Path(ROOT).resolve()


@pytest.fixture
def project_copy(tmp_path: Path) -> Path:
    """Return a disposable copy of the project tree for mutating tests."""

    destination = tmp_path / "prior_cognitive_art"
    shutil.copytree(
        PROJECT_ROOT,
        destination,
        ignore=shutil.ignore_patterns(
            ".git",
            ".venv",
            ".pytest_cache",
            "__pycache__",
            ".agentastic",
            ".codex_qa",
            ".omo",
        ),
    )
    return destination
