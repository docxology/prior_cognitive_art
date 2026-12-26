# Prior Cognitive Art — repository overview (resolved source summary)

Prior Cognitive Art is a conceptual manuscript about explaining priors across
mechanism, function, history, and fixed-point organization. It is archived on
Zenodo: concept DOI 10.5281/zenodo.21316510 and version DOI
10.5281/zenodo.21316511 for v0.1.0 (license CC-BY-NC-4.0).

## Structure

The repository separates the conceptual contract (`src/conceptual_model.py`),
analysis workflow (`src/analysis/workflow.py`), deterministic figure generation
(`src/figures/`), manuscript variable production
(`src/manuscript_variables.py`), render freshness validation
(`src/render_manifest.py`), and publication-package validation
(`src/publication_validation.py`). The manuscript sources live under
`docs/manuscript/` and are hydrated from generated variables before rendering.

## Verification

The publication workflow runs the local build and test suite:

```bash
uv sync --locked --extra dev --python 3.15
uv run --no-sync python scripts/build_publication_package.py
uv run --no-sync pytest tests/ --cov=src --cov-report=term-missing --cov-report=json:coverage.json
```

The full hydrated manuscript remains under `docs/manuscript/`; this overview
plus the conclusion, scope, and references sections are the placeholder-free
repository-standard view. Version is 0.1.0.
