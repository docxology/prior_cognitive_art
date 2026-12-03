# Maintaining the developer references

Read the [repository contract](../../AGENTS.md) and the
[documentation instructions](../AGENTS.md) before editing these references.

- Keep the [source map](source.md) aligned with the actual conceptual model
  and figure orchestration. Describe the finite-state illustration within its
  authored scope.
- Check script names and their delegates against the files under
  [scripts](../../scripts/). Use the [output inventory](../output_inventory.md)
  for generated paths and the [render manifest](../../src/render_manifest.py)
  for the hydrated manuscript fingerprint.
- Keep example commands in the correct checkout. The
  [rendering guide](../rendering_pipeline.md) distinguishes the pinned Template
  environment from the registered project environment.
- When updating a hydration or fingerprint description, check the
  [focused verification command](README.md#check-manuscript-wiring) against the
  current tests. For reference-only edits, verify the changed relative links and
  headings from this directory.
