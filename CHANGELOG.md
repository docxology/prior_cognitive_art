# Changelog

All notable changes to `prior_cognitive_art` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed

- Keep the render fingerprint after the abstract heading so the slide deck
  opens with the abstract instead of an empty frame.
- Pin Template to `13bf006c` for table pagination and file path wrapping in
  the formal supplement slides.

- The combined HTML overview names the verification files without linking to
  paths outside the publication package.
- The offline manuscript check resolves and verifies all ten ordered source
  sections, including their generated conceptual content.
- Verification guidance and the compliance profile now use the available
  preview, API reference tests and registered publication build.

## [0.1.0] - 2026-07-12

### Added

- Public v0.1.0 conceptual manuscript with Zenodo record
  `10.5281/zenodo.21316511` (concept DOI `10.5281/zenodo.21316510`),
  deterministic figures, and the source-bound publication package.
- Docxology public-repository standard surfaces (`docs/`, `docs/manuscript/`,
  `docs/api/`, verification notes, citation metadata, tests/CI baseline) and
  version alignment.
- Post-publication remediation metadata consistency across pyproject,
  CITATION, codemeta, Zenodo, and manuscript config, plus CI/publication gates.
