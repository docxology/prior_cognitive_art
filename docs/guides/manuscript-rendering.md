# Manuscript rendering

The [configuration](../manuscript/config.yaml) lists all ten numbered
[sections](../manuscript/README.md) in publication order. The authored
Markdown contains double-brace tokens. Keep the sections in place and edit
their values in the [conceptual model](../../src/conceptual_model.py) and
[variable generator](../../src/manuscript_variables.py).

Use the [standalone Markdown check](../verification.md#standalone-markdown-check)
to preview the complete text without Template. The preview uses the same
source-derived values as the publication build. It identifies itself as a
draft and marks runtime details and artifact counts as unavailable. Missing,
duplicate or reordered sections and unresolved tokens fail validation.
The render manifest binds the original sources and the resolved output.
Run `--check` against the same output directory to detect stale content.

For the publication package, follow the [pinned build](../rendering_pipeline.md).
It runs the analysis and uses its records to populate the runtime details and
artifact counts, hydrates the manuscript under `output/manuscript/` and
validates the rendered PDF, HTML and slides.
