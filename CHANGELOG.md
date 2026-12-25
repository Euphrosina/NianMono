# Changelog

English | [简体中文](CHANGELOG.zh-CN.md)

All notable changes to NianMono are documented here, following [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) conventions.

## [1.000] - 2026-12-25

Initial open-source release.

### Added

- Three separately drawn static weights: Regular 400, Medium 500, Bold 700.
- 30,646 glyphs and 30,912 Unicode codepoints per file, with identical `cmap` tables across all three.
- True monospace grid with 600-unit half-width and 1200-unit full-width advances on a 1000-unit em.
- One `GSUB` feature, `calt`, with 21 programming ligatures for arrows and comparison operators.
- Six author-supplied specimen images.
- Machine-readable font analysis in `data/nianmono.json`.
- Reproducible specimen renderers under `scripts/`.
- Bilingual documentation and SIL Open Font License 1.1 declaration.

### Notes

- The family is static: no variable tables, axes, or named instances.
- No italic or oblique cut is supplied; do not synthesize one.
