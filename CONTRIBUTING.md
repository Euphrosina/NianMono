# Contributing to NianMono

English | [简体中文](CONTRIBUTING.zh-CN.md)

Thanks for taking the time to improve NianMono.

## Reporting issues

Please include:

- The exact font file name, for example `NianMono-Medium.ttf`.
- The codepoint (such as `U+4E00`) or the exact string that reproduces the problem.
- Operating system, browser or shaping engine, and version.
- A screenshot for visual problems.
- Whether `calt` was enabled, since ligature substitution changes rendered glyphs.

Useful categories: missing glyph, incorrect mapping, advance width deviation, `calt` behaviour, metric inconsistency, or documentation error.

## Proposing changes

1. Open an issue describing the change before starting substantial work.
2. Fork the repository and create a branch from `main`.
3. Keep changes focused; one issue per pull request is preferred.
4. If you change a font binary, state the tool and version used and list the changed glyphs or tables.
5. If you change a renderer, regenerate the affected images and include them.
6. Verify that `data/nianmono.json` still matches the binaries.

## Verifying the binaries

```bash
pip install fonttools
python -c "from fontTools.ttLib import TTFont; f=TTFont('fonts/NianMono-Medium.ttf'); print(f['name'].getDebugName(1), f['name'].getDebugName(2), f['OS/2'].usWeightClass, f['maxp'].numGlyphs, len(f.getBestCmap()))"
```

Expected for Medium 500: `NianMono Medium 500 30646 30912`.

## Style

- GitHub Flavored Markdown, fenced code blocks with language hints, tables for structured data.
- No emoji in documentation or commit messages.
- Do not introduce a second typeface into specimen samples without naming it.
- Keep specimen images free of stretching, outlines, drop shadows, and gradient fills.

## License

By contributing, you agree that your contributions are licensed under the [SIL Open Font License, Version 1.1](LICENSE).
