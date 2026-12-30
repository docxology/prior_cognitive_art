# Prior Cognitive Art API

The repository exposes Python entry points and local build scripts. The
[rendering guide](../rendering_pipeline.md) supplies the pinned environment
and project layout used by the commands.

## Publication commands

| Entry point | Behavior |
| --- | --- |
| [Build publication package](../../scripts/build_publication_package.py) | Generates analysis, figures and API references, hydrates the manuscript, runs Template rendering, builds the dashboard, applies the project web style, writes the render manifest, and validates the resulting package. Use `--dry-run` to print the sequence. A failing child stage stops the build. |
| [Generate API documentation](../../scripts/generate_api_docs.py) | Writes the API reference and, when available, a generated glossary under `output/docs/`. The [output inventory](../output_inventory.md) identifies the generated files. |
| [Validate publication package](../../scripts/validate_publication_package.py) | Checks the generated figure and dashboard metadata and render freshness. Use `--project-root` to select a different checkout or `--json` for the result keys `ok`, `issues`, and `expected_counts`. The exit status is 0 on success and 1 when validation fails. |

## Python interfaces

| Module | Entry points and results |
| --- | --- |
| [Conceptual inventory](../../src/conceptual_model.py) | `argument_modules()`, `figure_specs()`, `formal_claims()`, `symbol_glossary()`, `claim_dependencies()`, and `claim_grounding()` return immutable tuples of typed records. `validate_conceptual_contract()` and `validate_claim_grounding()` return tuples of diagnostic strings. |
| [Analysis workflow](../../src/analysis/workflow.py) | `build_conceptual_report(project_root)` returns the report mapping. `run_analysis_pipeline(project_root=None)` produces figures and associated reports and returns a mapping of artifact names to paths. It removes unregistered PNG and SVG files from the selected project’s `output/figures/` before regenerating. |
| [Figure generation](../../src/figures/conceptual.py) | `generate_all_figures(output_dir)` produces each registered figure as PNG and SVG and returns the PNG paths. A mismatch with the registered filenames raises a runtime error. |
| [Manuscript variables](../../src/manuscript_variables.py) | `generate_variables(project_root, *, require_analysis_outputs=False)` returns the substitution mapping. Supply `require_analysis_outputs` as a keyword when the build requires generated analysis inputs. `preview_variables(project_root, config)` returns the deterministic draft mapping without reading analysis outputs. `save_variables(variables, out_path)` writes the JSON file. |
| [Render freshness](../../src/render_manifest.py) | `write_render_manifest(project_root)` returns the path of the manifest. `validate_render_manifest(project_root)` returns a list of diagnostics. |
| [Publication validation](../../src/publication_validation.py) | `validate_publication_package(project_root)` returns success, diagnostic strings, and integer summary counts. |
| [Project paths](../../src/project_paths.py) | `resolve_project_root(package_name)` locates the project checkout. `project_output_dirs(project_root=None)` returns a mapping of output locations. |

The [API reference generator](../../scripts/generate_api_docs.py) is invoked
by the publication build from these implementation sources. The
[developer guide](../developer/README.md) covers the internal module layout and
test entry points.
