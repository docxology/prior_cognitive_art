import json
from pathlib import Path
import subprocess
import sys

from src.conceptual_model import claim_grounding, figure_specs, formal_claims, symbol_glossary, text_validation_checks
from src.dashboard import build_dashboard
from src.documentation import build_api_reference_markdown
from src.project_paths import project_output_dirs


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def _template_root() -> Path:
    candidates = [
        Path.cwd(),
        *PROJECT_ROOT.parents,
        PROJECT_ROOT.parent / "template",
        PROJECT_ROOT.parents[2] / "template",
    ]
    for candidate in candidates:
        if (candidate / "infrastructure").is_dir():
            return candidate
    raise FileNotFoundError("could not locate the Template checkout containing infrastructure/")


def _run_script(
    name: str,
    project_root: Path = PROJECT_ROOT,
    *,
    cwd: Path | None = None,
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(project_root / "scripts" / name)],
        cwd=cwd or project_root,
        check=True,
        capture_output=True,
        text=True,
    )


def test_project_output_dirs_include_render_surfaces() -> None:
    dirs = project_output_dirs(PROJECT_ROOT)
    assert set(dirs) == {"output", "figures", "data", "reports", "web"}


def test_canonical_publication_build_help() -> None:
    result = subprocess.run(
        [sys.executable, str(PROJECT_ROOT / "scripts" / "build_publication_package.py"), "--help"],
        cwd=PROJECT_ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "--dry-run" in result.stdout


def test_api_reference_markdown_reports_concept_counts() -> None:
    text = build_api_reference_markdown()
    assert "Tinbergen quadrants: 4" in text
    assert f"Generated figures: {len(figure_specs())}" in text
    assert f"Formal claims: {len(formal_claims())}" in text
    assert f"Symbol glossary rows: {len(symbol_glossary())}" in text
    assert f"Text-validation checks: {len(text_validation_checks())}" in text


def test_analysis_and_hydration_scripts_smoke(project_copy: Path) -> None:
    analysis = _run_script("optimization_analysis.py", project_copy)
    assert "conceptual_analysis.json" in analysis.stdout

    manuscript_dir = project_copy / "output" / "manuscript"
    variables_path = project_copy / "output" / "data" / "manuscript_variables.json"
    vector_paths = [
        *(project_copy / "output" / "figures").glob("*.svg"),
        *(project_copy / "output" / "cover").glob("*.svg"),
    ]
    assert len(vector_paths) == len(figure_specs()) + 1
    vector_snapshot = {path: path.read_bytes() for path in vector_paths}

    analysis = _run_script("optimization_analysis.py", project_copy)
    assert "conceptual_analysis.json" in analysis.stdout
    assert {path: path.read_bytes() for path in vector_paths} == vector_snapshot

    hydration = _run_script(
        "z_generate_manuscript_variables.py",
        project_copy,
        cwd=_template_root(),
    )
    assert "manuscript_variables.json" in hydration.stdout

    variables = json.loads(variables_path.read_text(encoding="utf-8"))
    assert "deterministic illustrative simulation trace" in variables["SIMULATION_POLICY"]
    assert "stochastic simulations" in variables["SIMULATION_POLICY"]
    assert len(variables["CONCEPTUAL_INTEGRITY_TOKEN"]) == 16
    assert not any("{{" in path.read_text(encoding="utf-8") for path in manuscript_dir.glob("*.md"))


def test_dashboard_and_docs_scripts_smoke(project_copy: Path) -> None:
    _run_script("optimization_analysis.py", project_copy)
    web_figures = project_copy / "output" / "web" / "figures"
    stale = web_figures / "legacy_stale_figure.png"
    web_figures.mkdir(parents=True, exist_ok=True)
    stale.write_bytes(b"stale")
    dashboard = _run_script("build_dashboard.py", project_copy)
    assert "dashboard.html" in dashboard.stdout
    assert "dashboard_data.json" in dashboard.stdout
    dashboard_html = (project_copy / "output" / "web" / "dashboard.html").read_text(encoding="utf-8")
    assert "The upper chain is deliberately too easy to extend" in dashboard_html
    assert "Claim Grounding" in dashboard_html
    assert "<link rel='icon' href='favicon.ico'>" in dashboard_html
    assert not stale.exists()
    dashboard_data = json.loads((project_copy / "output" / "web" / "dashboard_data.json").read_text(encoding="utf-8"))
    assert dashboard_data["schema"] == "prior_cognitive_art.dashboard_data.v1"
    assert dashboard_data["counts"]["Grounding Edges"] == len(claim_grounding())
    assert all((web_figures / spec.filename).exists() for spec in figure_specs())
    assert (project_copy / "output" / "web" / "cover" / "prior_cognitive_art_cover_square.png").exists()
    build_dashboard(project_copy)
    docs = _run_script("generate_api_docs.py", project_copy, cwd=_template_root())
    assert "api_reference.md" in docs.stdout
