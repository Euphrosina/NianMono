# Changelog

English | [简体中文](CHANGELOG.zh-CN.md)

All notable changes to NianMono are documented here, following [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) conventions.

## [1.000] - 2026-12-25

Initial open-source release.

### Added

- Six separately drawn static styles: three upright weights (Regular 400, Medium 500, Bold 700) and three italic counterparts.
- 30,646 glyphs and 30,912 Unicode codepoints per file, with identical `cmap` tables across all six.
- True monospace grid with 600-unit half-width and 1200-unit full-width advances on a 1000-unit em.
- One `GSUB` feature, `calt`, with 21 programming ligatures for arrows and comparison operators.
- Three real italic outlines: `italicAngle` -12, `caretSlopeRise/Run` 1000/213, ITALIC bit set in `macStyle` and `fsSelection`; CJK punctuation, full-width quotes, and ligature glyphs are sheared together.
- Identical per-codepoint advances across all six files; lsb matches `glyf` xMin in every file.
- Five author-supplied specimen images, one kraft-paper parameter-panel remake, and one six-style Claude-palette sheet.
- Machine-readable font analysis in `data/nianmono.json`.
- Reproducible specimen renderers under `scripts/`.
- Bilingual documentation and SIL Open Font License 1.1 declaration.

### Notes

- The family is static: no variable tables, axes, or named instances.
- Italic cuts are real outlines; no oblique cut or synthetic slant is needed.
