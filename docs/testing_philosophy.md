# Testing Philosophy

Tests should guard the project contract:

- Tinbergen quadrants remain a crossed two-axis map with unique keys.
- The termination catalog contains pragmatic, selection, and fixed-point stops.
- Generated figures match the manifest and are real image files (PNG + SVG).
- Manuscript variables cover every token used in the manuscript.
- The formal claim contract is closed: every used symbol is glossed, every
  glossary symbol is used, and no keys or filenames are duplicated.
- The claim ledger, domain profile, and experiment plan parse correctly and
  agree with the conceptual model source records.
- The analysis, manuscript hydration, dashboard, and API documentation scripts produce the expected files in subprocess smoke tests.
- The conceptual integrity token is stable and 16 characters long.

Tests exercise the local workflow in temporary directories or the project
`output/` directory. Focused negative controls also substitute invalid
records or definitions to verify the validators report errors.

## Current test suite

Follow the [pinned rendering and verification recipe](rendering_pipeline.md).
Build the local publication package before running
`uv run --no-sync pytest tests/ --cov=src` in the registered checkout.
Some tests read or regenerate publication artifacts in `output/`.
[Coverage configuration](../pyproject.toml) includes branch coverage and
subprocess instrumentation and sets the coverage floor to 90% for `src/`.

| Check in the [reviewer risk register](reviewer_risk_register.md) | Native evidence |
| --- | --- |
| Draft wording and unresolved tokens | `test_manuscript_has_no_publication_draft_gap_language` and `test_rendered_manuscript_has_no_unresolved_tokens` in [`test_project_internals.py`](../tests/test_project_internals.py). [`test_manuscript_variables.py`](../tests/test_manuscript_variables.py) checks that the generated map covers the source tokens. |
| Citation and cross-reference closure | `test_all_manuscript_citations_resolve_to_bib`, `test_all_figure_references_resolve`, and `test_all_table_references_resolve` in [`test_project_internals.py`](../tests/test_project_internals.py). |
| Figure parity and module size | [`test_analysis_workflow.py`](../tests/test_analysis_workflow.py) checks manifest creation and nonempty PNG/SVG pairs. The publication package tests check figure inventory and metadata. `test_figure_modules_stay_under_pure_loc_ceiling` in [`test_project_internals.py`](../tests/test_project_internals.py) caps each Python file in `src/figures/` at 250 nonblank, noncomment lines. |
| Package consistency and freshness | `test_publication_package_validator_passes_current_package` and the stale-render-manifest negative control in [`test_publication_package.py`](../tests/test_publication_package.py). [`test_render_manifest.py`](../tests/test_render_manifest.py) checks changed inputs, changed outputs, unreadable records, and absent hydrated sources. |
| Deterministic illustrative trace | `test_deterministic_trace_is_finite_ordered_formal_contract` in [`test_conceptual_model.py`](../tests/test_conceptual_model.py). [`test_publication_package.py`](../tests/test_publication_package.py) checks that the publication validator rejects changed trace coordinates or trace-manifest metadata. |
| Local subprocesses | [`test_scripts_smoke.py`](../tests/test_scripts_smoke.py) exercises analysis and hydration, dashboard, and API documentation commands against generated artifacts. |

The build runs the [native publication validator](../scripts/validate_publication_package.py)
and the pinned Template stages. Keep the test and coverage result with the
build logs, render freshness manifest, and validation report for the same
source revision. See the [output inventory](output_inventory.md) for those
artifact paths.
