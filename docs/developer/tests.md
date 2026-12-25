# tests/

The suite validates the built publication package, so prepare the pinned
Template checkout, register this checkout under its `projects/working/`
directory, and build the package before running pytest. The canonical setup
and build sequence is in the [rendering pipeline](../rendering_pipeline.md).

From the registered project root:

```bash
uv sync --locked --extra dev --python 3.15
export SOURCE_DATE_EPOCH="$(git log -1 --format=%ct)"
uv run --no-sync python scripts/build_publication_package.py
uv run --no-sync pytest tests/
```

Or with coverage:

```bash
uv run --no-sync pytest tests/ \
  --cov=src \
  --cov-report=term-missing
```

The suite checks concept inventory, figure generation, script smoke behavior,
manuscript token hydration, contract error branches, path resolution, claim
ledger integrity, domain profile consistency, and experiment plan alignment.

The suite is the source-contract gate for `src/`, generated reports, figure
artifacts, manuscript hydration, and publication-package negative controls.
Mutating tests use disposable project copies and do not modify the checkout.
