# Develop Prior Cognitive Art

Use this reference when changing the conceptual inventory, its deterministic
figures, or the pipeline that builds and checks the paper. The
[architecture guide](../architecture.md) explains how these pieces fit together.

| If you are working on | Start here |
| --- | --- |
| Argument records, symbol glossary, or figure declarations | [Source map](source.md) and [conceptual model](../../src/conceptual_model.py) |
| Claims and maintained inputs | [Data reference](data.md) |
| Figure builders or the analysis stage | [Figures](figures.md) and [analysis workflow](analysis.md) |
| Build entry points, report generation, or manuscript hydration | [Scripts](scripts.md) and [script conventions](script-conventions.md) |
| Local checks, temporary fixtures, or figure tests | [Tests](tests.md), [test patterns](test-patterns.md), and [source style](style.md) |

## Check manuscript wiring

Prepare the project environment in the [pinned Template checkout](../rendering_pipeline.md).
From the registered project root, run these focused checks for token hydration
and the fingerprint derived from the hydrated manuscript.

```sh
uv run --no-sync pytest tests/test_manuscript_variables.py tests/test_render_manifest.py
```

Use the [rendering guide](../rendering_pipeline.md) and
[output inventory](../output_inventory.md) when a change affects the build
or publication package.
