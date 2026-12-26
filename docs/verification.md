# Verification — prior_cognitive_art

Run from a clean checkout with uv:

```bash
uv sync --locked --extra dev --python 3.15
uv run --no-sync python scripts/build_publication_package.py
uv run --no-sync pytest tests/ --cov=src --cov-report=term-missing --cov-report=json:coverage.json
```

| Surface | Verified by |
| --- | --- |
| Tests | `uv run --no-sync pytest tests/ --cov=src ...` |
| Publication build | `scripts/build_publication_package.py` (analysis, figures, hydration, render, manifest, validation) |
| Manuscript | `docs/manuscript/config.yaml` files list; listed sections are placeholder-free |
| Versioning | `0.1.0` across `pyproject.toml`, `CITATION.cff`, and `CHANGELOG.md` |
| CI | `.github/workflows/publication.yml` runs build + tests |

## Expected results

Tests and package validation pass and `check_compliance.py --root .` reports all required checks passed.
