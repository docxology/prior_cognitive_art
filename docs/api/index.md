# API index — Prior Cognitive Art

The maintained interface reference is [`README.md`](README.md) in this
directory. Module summary:

| Module / script | Public entry points |
| --- | --- |
| `src/conceptual_model.py` | `argument_modules()`, `figure_specs()`, `formal_claims()`, `symbol_glossary()`, `claim_dependencies()`, `claim_grounding()`, `validate_conceptual_contract()`, `validate_claim_grounding()` |
| `src/analysis/workflow.py` | `build_conceptual_report(project_root)`, `run_analysis_pipeline(project_root=None)` |
| `src/figures/conceptual.py` | `generate_all_figures(output_dir)` |
| `src/manuscript_variables.py` | `generate_variables(project_root, *, require_analysis_outputs=False)`, `preview_variables(project_root, config)`, `save_variables(variables, out_path)` |
| `src/render_manifest.py` | `write_render_manifest(project_root)`, `validate_render_manifest(project_root)` |
| `src/publication_validation.py` | `validate_publication_package(project_root)` |
| `scripts/build_publication_package.py` | End-to-end local publication build (`--dry-run` supported) |
| `scripts/generate_api_docs.py` | Writes the API reference and glossary under `output/docs/` |
| `scripts/validate_publication_package.py` | Validates figure/dashboard metadata and render freshness (`--json` supported) |

See [`../developer/README.md`](../developer/README.md) for internal layout and
test entry points.
