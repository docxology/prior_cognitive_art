"""End-to-end checks for the standalone, standard-library Markdown preview."""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RENDER = ROOT / ".github/checks/render_manuscript.py"
MANUSCRIPT = ROOT / "docs/manuscript"


class ManuscriptPreviewTests(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.base = self.root / "docs/manuscript"
        self.base.mkdir(parents=True)
        self.out = self.root / "preview"
        self.config = self.base / "config.yaml"
        self.manifest = self.out / "render_manifest.json"
        self.combined = self.out / "_combined_manuscript.md"
        self.sections = sorted(path.name for path in MANUSCRIPT.glob("[0-9][0-9]_*.md"))
        for name in [*self.sections, "config.yaml", "README.md", "references.bib", "repository_overview.md"]:
            shutil.copyfile(MANUSCRIPT / name, self.base / name)

    def run_preview(self, *args: str, expected: int = 0) -> str:
        # Disable site packages to exercise the same dependency-free path as CI.
        result = subprocess.run(
            [sys.executable, "-S", str(RENDER), "--root", str(self.root), "--output-dir", str(self.out), *args],
            cwd=self.root,
            text=True,
            capture_output=True,
            timeout=20,
        )
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout

    def test_published_overview_avoids_checkout_relative_links(self) -> None:
        # Combined HTML resolves the overview outside the repository's docs tree.
        overview = (self.base / "repository_overview.md").read_text(encoding="utf-8")
        targets = re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", overview)
        for target in targets:
            self.assertTrue(target.startswith(("https://", "http://", "#", "mailto:")), target)

    def test_resolves_all_sections_in_order_and_preserves_sources(self) -> None:
        self.assertEqual(len(self.sections), 10)
        inputs = {name: (self.base / name).read_bytes() for name in self.sections}
        self.assertIn("manuscript.files: 10 sections", self.run_preview("--validate-only"))
        self.run_preview("--formats", "md")
        self.run_preview("--check")
        original = self.manifest.read_bytes()
        self.assertEqual(
            json.loads(original)["sources"],
            {name: hashlib.sha256(data).hexdigest() for name, data in inputs.items()},
        )
        combined = self.combined.read_text(encoding="utf-8")
        headings = [data.decode("utf-8").splitlines()[0] for data in inputs.values()]
        positions = [combined.index(heading) for heading in headings]
        self.assertEqual(positions, sorted(positions))
        self.assertNotRegex(combined, r"\{\{[^{}]+\}\}|<<[A-Z][A-Z0-9_]+>>")
        self.assertIn("### Formal Claim F1:", combined)
        self.assertIn("Conceptual report status: draft", combined)
        self.assertIn("Generation timestamp: not recorded in the source preview", combined)
        self.assertEqual(inputs, {name: (self.base / name).read_bytes() for name in self.sections})

        # Prior analysis output must not change this source-only preview.
        reports = self.root / "output/reports"
        reports.mkdir(parents=True)
        (reports / "conceptual_analysis.json").write_text('{"generation": {}}', encoding="utf-8")
        self.run_preview("--formats", "md")
        self.assertEqual(original, self.manifest.read_bytes())

    def test_rejects_partial_duplicate_and_reordered_lists(self) -> None:
        original = self.config.read_text(encoding="utf-8")
        first, second = [f"  - {name}\n" for name in self.sections[:2]]
        for replacement in (second, first + first + second, second + first, "  - repository_overview.md\n"):
            with self.subTest(replacement=replacement):
                self.config.write_text(original.replace(first + second, replacement), encoding="utf-8")
                self.assertIn("[FAIL] manuscript.files:", self.run_preview("--validate-only", expected=1))

    def test_unknown_tokens_fail_validation_and_rendering(self) -> None:
        section = self.base / "02_methodology.md"
        original = section.read_text(encoding="utf-8")
        for token in ("{{UNDEFINED_RESULT}}", "<<UNDEFINED_RESULT>>"):
            with self.subTest(token=token):
                section.write_text(original + "\n" + token, encoding="utf-8")
                message = self.run_preview("--validate-only", expected=1)
                self.assertIn("[FAIL] manuscript.placeholders: 02_methodology.md", message)
                self.run_preview("--formats", "md", expected=2)
                self.assertFalse(self.manifest.exists())

    def test_check_rejects_partial_manifest_and_stale_resolved_prose(self) -> None:
        self.run_preview("--formats", "md")
        original = self.manifest.read_bytes()
        manifest = json.loads(original)
        del manifest["sources"]["00_abstract.md"]
        self.manifest.write_text(json.dumps(manifest), encoding="utf-8")
        self.assertIn("[FAIL] manuscript.render.sources", self.run_preview("--check", expected=1))

        manifest = json.loads(original)
        self.combined.write_bytes(self.combined.read_bytes() + b"Stale text\n")
        manifest["outputs"][self.combined.name] = hashlib.sha256(self.combined.read_bytes()).hexdigest()
        self.manifest.write_text(json.dumps(manifest), encoding="utf-8")
        self.assertIn("[FAIL] manuscript.render.preview", self.run_preview("--check", expected=1))

    def test_local_guidance_names_available_checks(self) -> None:
        guide = (ROOT / "docs/verification.md").read_text(encoding="utf-8")
        profile = (ROOT / "compliance_profile.yaml").read_text(encoding="utf-8")
        for text in (profile, guide):
            self.assertNotIn("check_compliance.py", text)
            self.assertNotIn("build_api_docs.py", text)
            self.assertIn("tests/test_project_internals.py -k api_reference", text)
        self.assertIn("scripts/build_publication_package.py --dry-run", guide)
        self.assertIn(".github/checks/render_manuscript.py", guide)
        self.assertIn("--check", guide)
