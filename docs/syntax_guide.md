# Figure syntax

Write figure references in the tracked sections under `docs/manuscript/`.
The project’s [Tinbergen example](manuscript/03_results.md) uses this pattern:

```markdown
![{{FIGURE_ALT_TINBERGEN_AXES}}](../../output/figures/tinbergen_axes.png){#fig:tinbergen_axes}
```

Reference the figure as `[@fig:tinbergen_axes]`. The image path resolves
from both `docs/manuscript/` and the hydrated `output/manuscript/` to the
same generated file. Hydration fills the alt-text token and preserves that
path. The combined HTML links to `../figures/tinbergen_axes.png` from
`output/web/`.

The matching [`FigureSpec`](../src/conceptual_model.py) supplies the filename,
caption, section, and alt text. The [output inventory](output_inventory.md)
explains which generated artifacts carry those fields. Follow the
[rendering and local verification guide](rendering_pipeline.md) to rebuild
the figure registry and run the publication validator.
