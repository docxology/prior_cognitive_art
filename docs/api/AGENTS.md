# Editing the API guide

Use the [API index](README.md) to find the owning Python module or script.
Verify option names, defaults, return values, and failure handling against
the implementation before editing the guide.

The [publication build](../../scripts/build_publication_package.py)
generates the detailed API artifacts under `output/docs/`. Update the
[source reference generator](../../src/documentation.py) when its entries
change and use the [rendering guide](../rendering_pipeline.md) to regenerate
and verify them.
