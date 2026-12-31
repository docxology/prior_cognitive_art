# Rendering and local verification

Use the [pinned Template revision](https://github.com/docxology/template/tree/13bf006c20ca3b92ad8e53d7d1d400789d45eb7e).
Install Pandoc with a compatible pandoc-crossref and XeLaTeX according to
the [Template run guide](https://github.com/docxology/template/blob/13bf006c20ca3b92ad8e53d7d1d400789d45eb7e/docs/RUN_GUIDE.md).
Install JuliaMono or DejaVu Sans Mono so the manuscript can typeset
Unicode code listings. The [Template integration guide](https://github.com/docxology/template/blob/13bf006c20ca3b92ad8e53d7d1d400789d45eb7e/projects/README.md)
describes the working project slot. The commands assume a
`prior_cognitive_art` checkout next to the new Template checkout.

The project environment uses Python 3.15 for the conceptual figures, hydrated
manuscript, and tests. Set up the pinned Template renderer with Python 3.14 in
its own checkout.

```sh
git clone https://github.com/docxology/template.git template
cd template
git checkout --detach 13bf006c20ca3b92ad8e53d7d1d400789d45eb7e
uv sync --locked --no-dev --python 3.14
mkdir -p projects/working
git -C ../prior_cognitive_art worktree add --detach \
  "$PWD/projects/working/prior_cognitive_art" HEAD
cd projects/working/prior_cognitive_art
uv sync --locked --extra dev --python 3.15
export SOURCE_DATE_EPOCH="$(git log -1 --format=%ct)"
uv run --no-sync python scripts/build_publication_package.py
uv run --no-sync pytest tests/ --cov=src
```

The build generates conceptual figures and reports, generates the API
reference, and hydrates `docs/manuscript/` into `output/manuscript/`.
It runs Template Stage 03 to produce PDF, HTML, and slides. After
dashboard generation, it applies the project web CSS, records output
hashes, runs Template Stage 04 against the finished render, and executes
the native publication validator. The validator rejects stale source
or render artifacts and checks dashboard and figure metadata.

Find the combined PDF at `output/pdf/prior_cognitive_art_combined.pdf`,
the HTML paper at `output/web/index.html`, and the slide decks under
`output/slides/`. The dashboard is `output/web/dashboard.html`.
Check the formal supplement in the slides as well as the main PDF. The pinned
renderer splits tall tables across frames and wraps long file paths. The
glossary and the figure registry path should fit without covering adjacent text.

Check that the abstract deck begins with the section title, followed by the
abstract text. The build places
its hidden input fingerprint after the opening heading and blank line. A
comment before that heading can produce a blank frame. The fingerprint is
excluded when computing the digest for repeat builds.

Validation and freshness receipts are under `output/reports/`. The
[output inventory](output_inventory.md) explains which files are
generated and which sources own them. The coverage run includes the
Python subprocesses used by the publication tests. SVGs use stable generated
identifiers so the analysis smoke test preserves their manifest hashes.
