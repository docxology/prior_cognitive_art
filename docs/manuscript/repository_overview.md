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

Follow the pinned setup in `docs/rendering_pipeline.md` before running the
publication build and test suite.

```bash
uv sync --locked --extra dev --python 3.15
uv run --no-sync python scripts/build_publication_package.py
uv run --no-sync pytest tests/ --cov=src --cov-report=term-missing --cov-report=json:coverage.json
```

The file `docs/manuscript/config.yaml` lists the ten numbered source sections.
This overview is supporting documentation. The standalone check described in
`docs/verification.md` resolves the full text as a draft. The publication build
writes hydrated sections to `output/manuscript/` using the generated analysis
records.
