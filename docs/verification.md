# Verification — prior_cognitive_art

## Standalone Markdown check

Run these commands at the project root with Python 3.11 or newer. The
[offline workflow](../.github/workflows/manuscript-validation.yml) uses the
same renderer with a temporary output directory.

```bash
python3 -m unittest discover -s tests -p test_manuscript_preview.py -v
python3 .github/checks/render_manuscript.py --root . --validate-only
preview=$(mktemp -d) &&
  python3 .github/checks/render_manuscript.py --root . --output-dir "$preview" --formats md &&
  python3 .github/checks/render_manuscript.py --root . --output-dir "$preview" --check
```

Expect ten numbered sections in order. The [preview](guides/manuscript-rendering.md)
resolves manuscript tokens from the conceptual model and configuration.
It marks run-specific fields as unavailable. The check compares the resolved
text and the recorded source, configuration, bibliography and output digests.

## API reference and publication package

Use the [pinned setup](rendering_pipeline.md) for the publication build.
Even the dry run requires the project to be registered under Template.
It prints the planned stages. Only the full build creates and validates
the figures, API artifacts, hydrated manuscript, PDF, HTML and slides.

```bash
uv sync --locked --extra dev --python 3.15
uv run --no-sync python -m pytest -q tests/test_project_internals.py -k api_reference
uv run --no-sync python scripts/build_publication_package.py --dry-run
uv run --no-sync python scripts/build_publication_package.py
uv run --no-sync pytest tests/ --cov=src --cov-report=term-missing --cov-report=json:coverage.json
```

The API tests check the reference generator against the source inventory.
The [publication workflow](../.github/workflows/publication.yml) runs the
full build and coverage suite. Expect package validation to pass, a current
render manifest under `output/reports/` and at least 90% coverage of `src/`.
Keep release metadata aligned across `pyproject.toml`, `CITATION.cff` and
`CHANGELOG.md`.
