# NianMono

English | [简体中文](README.zh-CN.md)

[![License: OFL 1.1](https://img.shields.io/badge/license-OFL--1.1-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.000-informational.svg)](CHANGELOG.md)
[![Styles](https://img.shields.io/badge/styles-6-informational.svg)](#the-family)
[![Glyphs](https://img.shields.io/badge/glyphs-30%2C646-informational.svg)](#technical-specification)
[![Unicode](https://img.shields.io/badge/codepoints-30%2C912-informational.svg)](#character-coverage)
[![Variable](https://img.shields.io/badge/variable--font-no-lightgrey.svg)](#variable-font-status)
[![Release](https://img.shields.io/badge/release-v1.000-green.svg)](https://github.com/Euphrosina/NianMono/releases/tag/v1.000)

NianMono is an open-source monospace typeface built for code, terminal output, tables, and mixed Chinese-Latin setting. The family ships six separately drawn static styles: three upright weights (Regular 400, Medium 500, Bold 700) and their italic counterparts. Every metric, glyph count, feature, and character statistic in this repository was read directly from the distributed TTF binaries with `fonttools`; nothing is inferred from a specimen image.

> [!NOTE]
> NianMono is a static family. None of the six files contains `fvar`, `gvar`, `HVAR`, or `avar`, so there are no variable axes and no interpolation between weights. Do not synthesize bold or build a weight slider from CSS `font-weight`.

## Table of contents

- [Overview](#overview)
- [The family](#the-family)
- [Design characteristics](#design-characteristics)
- [Download the release packages](#download-the-release-packages)
- [Installation](#installation)
- [Usage](#usage)
- [Programming ligatures](#programming-ligatures)
- [Character coverage](#character-coverage)
- [Variable font status](#variable-font-status)
- [Specimens](#specimens)
- [Editor's pick](#editors-pick)
- [Technical specification](#technical-specification)
- [Repository layout](#repository-layout)
- [Building the specimens](#building-the-specimens)
- [Contributing](#contributing)
- [Support](#support)
- [License](#license)

## Overview

| Property | Value |
| --- | --- |
| Family name | NianMono |
| Version | 1.000 |
| Format | TrueType (`*.ttf`) |
| Styles | 6 (3 weights x 2 slopes) |
| Italic angle | -12 degrees on Italic, Medium Italic, Bold Italic |
| Width class | 5 (Normal) |
| Units per em | 1000 |
| Half-width advance | 600 |
| Full-width advance | 1200 |
| Glyphs per file | 30,646 |
| Unicode codepoints | 30,912 |
| OpenType features | 1 (`calt`) |
| Programming ligatures | 21 |
| Variable font | No |
| Embedding | `fsType` 0; no license declared inside the binaries |

The core idea is a strict 1:2 advance ratio. Half-width characters occupy 600 units and full-width CJK characters 1200 units on a 1000-unit em, so Chinese and Latin text stay on the same character grid and columns never drift in mixed-script lines. All six files have identical `cmap` tables, identical glyph counts, and identical advance sets.

## The family

| Subfamily | `usWeightClass` | PostScript name | File | `macStyle` | `fsSelection` |
| --- | --- | --- | --- | --- | --- |
| Regular | 400 | NianMono-Regular | NianMono-Regular.ttf | 0 | 192 |
| Italic | 400 | NianMono-Italic | NianMono-Italic.ttf | 2 | 129 |
| Medium | 500 | NianMono-Medium | NianMono-Medium.ttf | 0 | 128 |
| Medium Italic | 500 | NianMono-MediumItalic | NianMono-MediumItalic.ttf | 2 | 129 |
| Bold | 700 | NianMono-Bold | NianMono-Bold.ttf | 1 | 160 |
| Bold Italic | 700 | NianMono-BoldItalic | NianMono-BoldItalic.ttf | 3 | 161 |

All six styles are independent outlines, not synthetic variants of one master. Their `OS/2` and `head` flags differ in ways that matter to font menus:

- Regular 400 is the family's Regular bit (`fsSelection` 192, `macStyle` 0).
- Medium 500 is flagged neither Regular nor Bold (`fsSelection` 128, `macStyle` 0), so some applications list it as a separate cut rather than the default face.
- Bold 700 carries the Bold bit (`macStyle` 1, `fsSelection` 160).
- Italic, Medium Italic, and Bold Italic carry the ITALIC bit (`macStyle` 2 / 3, `fsSelection` 129 / 161) with `post.italicAngle` -12 and `hhea.caretSlopeRise/Run` 1000/213.

Recommended roles: Regular 400 for long body text and terminal defaults, Medium 500 for UI labels, secondary headings, and dark-theme code, Bold 700 for headlines and short emphasis. The three italic cuts are real outlines for comments, citations, and emphasis; never synthesize a slant.

## Design characteristics

- **Grid.** 1000 units per em, `hhea` ascender 940, descender -260, line gap 0. Only three advance values exist in the whole font: 0, 600, and 1200.
- **Monospace discipline.** Latin letters, digits, punctuation, CJK ideographs, kana, and box drawing all sit on the same 600/1200 grid. A CJK ideograph is exactly two Latin cells wide.
- **Stroke and counters.** Flat terminals and open counters keep small sizes legible; the upright weights increase ink without collapsing the counters.
- **Scripts.** Latin (including Latin Extended Additional), Greek, Cyrillic, Hiragana, Katakana, Bopomofo, CJK Unified Ideographs, CJK Extension A, Kangxi radicals, box drawing, arrows, mathematical operators, and enclosed alphanumerics.
- **Shaping.** One `GSUB` feature, `calt`, with 48 lookups. Contextual chaining detects operator sequences and substitutes a single ligature glyph; the advance width stays unchanged, so aligning columns survives ligature substitution.

## Download the release packages

The font package is attached to the [v1.000 release](https://github.com/Euphrosina/NianMono/releases/tag/v1.000), not stored in the repository tree. Download it there:

| Package | Direct link | Contents |
| --- | --- | --- |
| `NianMono-1.000-fonts.zip` (54 MB) | [Download](https://github.com/Euphrosina/NianMono/releases/download/v1.000/NianMono-1.000-fonts.zip) | Six original TTF files, `LICENSE`, bilingual README, CHANGELOG and CONTRIBUTING files, `INSTALL.md`, `安装说明.txt` |
| `NianMono-1.000-italics.zip` (29 MB) | [Download](https://github.com/Euphrosina/NianMono/releases/download/v1.000/NianMono-1.000-italics.zip) | Three italic TTF files only, plus `INSTALL.md`, `安装说明.txt`, `docs/ITALICS.md`, `LICENSE`, and the italic specimen |
| `NianMono-1.000-specimens.zip` (4.8 MB) | [Download](https://github.com/Euphrosina/NianMono/releases/download/v1.000/NianMono-1.000-specimens.zip) | Eight preview images, seven render scripts, technical and coverage reports, `data/nianmono.json` |
| `SHA256SUMS.txt` | [Download](https://github.com/Euphrosina/NianMono/releases/download/v1.000/SHA256SUMS.txt) | Checksums for both archives |

Verify a download on macOS or Linux:

```bash
sha256sum -c SHA256SUMS.txt
```

On Windows (PowerShell):

```powershell
Get-FileHash NianMono-1.000-fonts.zip -Algorithm SHA256
```

If you only need the raw fonts without the package, take them from [`fonts/`](fonts).

## Installation

1. Download `NianMono-1.000-fonts.zip` from the [download table above](#download-the-release-packages), or take individual files from [`fonts/`](fonts), or clone this repository:

   ```bash
   git clone https://github.com/Euphrosina/NianMono.git
   cd NianMono
   ```

2. Install the weights you need with your operating system font manager.
3. For web projects, copy `fonts/` into your static assets and declare each weight separately in CSS.

If your tooling only exposes `font-weight: 400` and `font-weight: 700`, Medium 500 can still be loaded explicitly as a distinct `@font-face` family or by file name.

## Usage

```css
@font-face {
  font-family: "NianMono";
  font-style: normal;
  font-weight: 400;
  font-display: swap;
  src: url("fonts/NianMono-Regular.ttf") format("truetype");
}

@font-face {
  font-family: "NianMono";
  font-style: normal;
  font-weight: 500;
  font-display: swap;
  src: url("fonts/NianMono-Medium.ttf") format("truetype");
}

@font-face {
  font-family: "NianMono";
  font-style: normal;
  font-weight: 700;
  font-display: swap;
  src: url("fonts/NianMono-Bold.ttf") format("truetype");
}

@font-face {
  font-family: "NianMono";
  font-style: italic;
  font-weight: 500;
  font-display: swap;
  src: url("fonts/NianMono-MediumItalic.ttf") format("truetype");
}

code, pre {
  font-family: "NianMono", monospace;
  font-weight: 400;
  font-size: 16px;
  line-height: 1.45;
  font-feature-settings: "calt" 1;
}

.ui-label { font-weight: 500; }
.headline { font-weight: 700; }
```

Italic cuts are supplied as real outlines. Declare them with `font-style: italic` in a separate `@font-face` block, for example `src: url("fonts/NianMono-MediumItalic.ttf")` with `font-weight: 500`. Do not rely on a synthesized slant. `font-variant-ligatures: none` or `font-feature-settings: "calt" 0` disables the programming ligatures if you prefer plain operators.

## Programming ligatures

`calt` covers 21 ligature glyphs. Each row below is a real character sequence and the glyph name stored in the binary.

| Sequence | Ligature glyph |
| --- | --- |
| `->` | `hyphen_greater.liga` |
| `-->` | `hyphen_hyphen_greater.liga` |
| `=>` | `equal_greater.liga` |
| `==>` | `equal_equal_greater.liga` |
| `!=` | `exclam_equal.liga` |
| `!==` | `exclam_equal_equal.liga` |
| `==` | `equal_equal.liga` |
| `===` | `equal_equal_equal.liga` |
| `>=` | `greater_equal.liga` |
| `<=` | `less_equal.liga` |
| `<>` | `less_greater.liga` |
| `<=>` | `less_equal_greater.liga` |
| `<=<` | `less_equal_less.liga` |
| `>=>` | `greater_equal_greater.liga` |
| `:=` | `colon_equal.liga` |
| `<|` | `less_bar.liga` |
| `|>` | `bar_greater.liga` |
| `<|>` | `less_bar_greater.liga` |
| `<-` | `less_hyphen.liga` |
| `<--` | `less_hyphen_hyphen.liga` |
| `<->` | `less_hyphen_greater.liga` |

These are contextual substitutions, not new Unicode codepoints: the underlying text remains selectable and copyable as `->`, `=>`, `!=`, and so on.

## Character coverage

Coverage is measured from the `cmap` of `NianMono-Regular.ttf` and is identical in the other two files. The complete block table is in [`data/nianmono.json`](data/nianmono.json) and [`docs/GLYPHS.md`](docs/GLYPHS.md).

| Unicode block | Range | Block size | Covered | Share |
| --- | --- | --- | --- | --- |
| CJK Unified Ideographs | `U+4E00-U+9FFF` | 20992 | 20992 | 100.0% |
| CJK Unified Ideographs Extension A | `U+3400-U+4DBF` | 6592 | 6592 | 100.0% |
| CJK Compatibility | `U+3300-U+33FF` | 256 | 255 | 99.6% |
| Kangxi Radicals | `U+2F00-U+2FDF` | 224 | 214 | 95.5% |
| Enclosed CJK Letters and Months | `U+3200-U+32FF` | 256 | 193 | 75.4% |
| Halfwidth and Fullwidth Forms | `U+FF00-U+FFEF` | 240 | 173 | 72.1% |
| Latin Extended Additional | `U+1E00-U+1EFF` | 256 | 170 | 66.4% |
| Enclosed Alphanumeric Supplement | `U+1F100-U+1F1FF` | 256 | 167 | 65.2% |
| CJK Unified Ideographs Extension C-F | `U+2A700-U+2EBEF` | 17648 | 162 | 0.9% |
| Enclosed Alphanumerics | `U+2460-U+24FF` | 160 | 160 | 100.0% |
| Box Drawing | `U+2500-U+257F` | 128 | 128 | 100.0% |
| Latin Extended-A | `U+0100-U+017F` | 128 | 127 | 99.2% |
| CJK Radicals Supplement | `U+2E80-U+2EFF` | 128 | 115 | 89.8% |
| Basic Latin | `U+0000-U+007F` | 128 | 96 | 75.0% |

Notable points:

- CJK Unified Ideographs (20,992 of 20,992) and CJK Extension A (6,592 of 6,592) are complete; extensions C-F are partial with 162 of 17,648 codepoints.
- Basic Latin and Latin-1 Supplement each cover 96 of 128 (the printable ranges); Latin Extended-A covers 127 of 128.
- Katakana (96 of 96) and Box Drawing (128 of 128) are complete; Hiragana covers 93 of 96, Bopomofo 43 of 48.
- Greek and Coptic covers 49 of 144, Cyrillic 66 of 256, Latin Extended Additional 170 of 256.
- Hebrew, Arabic, and Hangul Syllables have zero coverage.

## Variable font status

NianMono is not a variable font. All six files were checked for `fvar`, `gvar`, `HVAR`, and `avar`; none are present. `usWidthClass` is a single value (5), so there is no width axis either. Weight and slope changes must come from the six real files.

## Specimens

Eight preview images are included in [`specimens/`](specimens). Five are the author-supplied images stored unmodified; `specimen-weight-compare.png` is a remake in the same kraft-paper Claude palette with a fuller parameter panel; `specimen-family6.png` is a Claude-palette sheet covering all six styles, and `specimen-italics.png` is a Claude-palette sheet for the three italic cuts.

| File | Description |
| --- | --- |
| `specimen-light.png` | Conventional single-column specimen on a light background |
| `specimen-dark.png` | Conventional single-column specimen on a dark background for reversal checks |
| `specimen-code-ligatures.png` | Dark technical specimen documenting all 21 `calt` substitutions |
| `specimen-vscode-3weights.png` | VSCode Dark+ style editor comparison of the three upright weights with syntax highlighting |
| `specimen-family6.png` | Claude-palette kraft-paper sheet for all six styles: light/dark comparison, per-style metadata, and italic grid verification |
| `specimen-italics.png` | Claude-palette sheet for the three italic cuts with a Regular 400 baseline for grid comparison |
| `specimen-magazine-16x9.png` | 16:9 editorial spread on kraft paper with a Claude-style coral accent |
| `specimen-weight-compare.png` | Kraft-paper Claude-style light/dark comparison with a full parameter panel, per-weight metadata, and a character-grid check |

### Gallery / 全部预览图

<table>
  <tr>
    <td valign="top">
      <img src="specimens/specimen-light.png" width="420" alt="NianMono conventional specimen on a light background"><br>
      <sub>01 / Light specimen · 浅底常规样张</sub>
    </td>
    <td valign="top">
      <img src="specimens/specimen-dark.png" width="420" alt="NianMono conventional specimen on a dark background"><br>
      <sub>02 / Dark specimen · 深底反白样张</sub>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <img src="specimens/specimen-code-ligatures.png" width="420" alt="Dark technical specimen documenting all 21 calt substitutions"><br>
      <sub>03 / calt ligatures · 21 组连字实测</sub>
    </td>
    <td valign="top">
      <img src="specimens/specimen-vscode-3weights.png" width="420" alt="VSCode Dark+ editor comparison of the three upright weights"><br>
      <sub>04 / VSCode Dark+ · 三字重编辑器对比</sub>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <img src="specimens/specimen-magazine-16x9.png" width="420" alt="16:9 editorial spread on kraft paper with a coral accent"><br>
      <sub>05 / 16:9 magazine · 牛皮纸杂志跨页</sub>
    </td>
    <td valign="top">
      <img src="specimens/specimen-weight-compare.png" width="420" alt="Mixed-script weight comparison with a character-grid check"><br>
      <sub>06 / Parameter panel · 浅深对照与参数全景</sub>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <img src="specimens/specimen-family6.png" width="420" alt="Claude-palette sheet for all six NianMono styles"><br>
      <sub>07 / Six styles · 六款家族与斜体格线验证</sub>
    </td>
    <td valign="top">
      <sub>Six independent outlines, 3 weights x 2 slopes.</sub>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <img src="specimens/specimen-italics.png" width="420" alt="Claude-palette sheet for the three NianMono italic cuts"><br>
      <sub>08 / Italics · 三款斜体与正体基准格线</sub>
    </td>
    <td valign="top">
      <sub>Three real italic outlines, all at -12 degrees.</sub>
    </td>
  </tr>
</table>

## Editor's pick

**Medium 500** is the most versatile cut. It holds up on both light and dark backgrounds without the greying of Regular 400 at small sizes or the heaviness of Bold 700 in longer lines, so a code editor and its UI labels can share one weight. This is a typographic recommendation based on the specimen renderings, not a quality ranking of the six outlines.

## Technical specification

| Field | Value | Source |
| --- | --- | --- |
| Family | `NianMono` | `name` ID 1 / 16 |
| Subfamily | Regular / Medium / Bold | `name` ID 2 / 17 |
| PostScript name | `NianMono-<Subfamily>` | `name` ID 6 |
| Version | 1.000 | `name` ID 5 |
| `usWeightClass` | 400 / 500 / 700 | `OS/2` |
| `post.italicAngle` | 0 / -12 | `post` |
| `caretSlopeRise/Run` | 1000 / 213 (italics) | `hhea` |
| `usWidthClass` | 5 | `OS/2` |
| `unitsPerEm` | 1000 | `head` |
| `fsType` | 0 | `OS/2` |
| `numGlyphs` | 30,646 | `maxp` |
| Mapped codepoints | 30,912 | `cmap` |
| `cmap` subtables | (0,3,4), (3,1,4), (3,10,12) | `cmap` |
| Tables | `GSUB`, `OS/2`, `cmap`, `gasp`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`, `prep` | sfnt directory |
| Feature tags | `calt` | `GSUB` |
| Italic bit | `macStyle` 2/3; `fsSelection` 129/161 | `head`, `OS/2` |
| `GSUB` lookups | 48 | `GSUB` |
| Variable tables | none | `fvar`, `gvar`, `HVAR`, `avar` |

See [`docs/TECHNICAL.md`](docs/TECHNICAL.md) for the full report, including the file inventory and the ligature glyph list.

## Repository layout

```text
NianMono/
├── .github/FUNDING.yml          Support link configuration
├── CHANGELOG.md                 Release history
├── CHANGELOG.zh-CN.md           Release history (Chinese)
├── CONTRIBUTING.md              Contribution guidelines
├── CONTRIBUTING.zh-CN.md        Contribution guidelines (Chinese)
├── LICENSE                      SIL Open Font License 1.1
├── README.md                    This document
├── README.zh-CN.md              Chinese documentation
├── data/nianmono.json           Machine-readable font analysis
├── docs/
│   ├── GLYPHS.md                Character coverage report
│   ├── GLYPHS.zh-CN.md          Character coverage report (Chinese)
│   ├── TECHNICAL.md             Full technical report
│   ├── TECHNICAL.zh-CN.md        Full technical report (Chinese)
│   └── wechat-pay.png           Support QR code
├── fonts/                       Six original TTF files
├── scripts/                     Specimen renderers
└── specimens/                   Eight preview images
```

## Building the specimens

The renderers require Python 3, `Pillow`, `fonttools`, and `numpy` for the paper grain.

```bash
pip install Pillow fonttools numpy
```

```bash
python scripts/render_nian_specimen.py
python scripts/render_vscode.py --cols 3
python scripts/render_magazine.py
python scripts/render_pick.py
python scripts/render_weight_compare_kraft.py
python scripts/render_family6.py
python scripts/render_italics.py
```

`scripts/render_nian_specimen.py` writes the conventional light and dark specimens plus the weight and code specimens. Characters missing from `cmap` are skipped and reported to standard error, so a specimen only ever lists glyphs the font actually covers. `scripts/render_weight_compare_kraft.py` produces the parameter-panel comparison; `scripts/render_family6.py` produces the six-style sheet with italic grid verification; `scripts/render_italics.py` produces the italic-only sheet. Five images in `specimens/` are the author-supplied previews; the sixth is the remake, the seventh is the six-style sheet, and the eighth is the italic sheet described above, and the scripts let you regenerate the same visual language from the binaries.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). Reports about missing glyphs, kerning, or `calt` behaviour should include the font file name, the exact string, and the rendering environment.

## Support

If NianMono is useful to you, you can buy me a cup of milk tea. This is optional and is not linked to any license grant or support commitment.

<img src="docs/wechat-pay.png" width="240" alt="WeChat Pay QR code">

## License

NianMono is released under the [SIL Open Font License, Version 1.1](LICENSE). The fonts may be used, studied, modified, and redistributed under the terms of that license. `NianMono` is declared as the Reserved Font Name.

The font binaries themselves carry `fsType` 0 and contain no embedded license string; the OFL 1.1 declaration is added with this open-source release. Specimen images and documentation in this repository belong to the same project and are provided under the same license, except where third-party content is explicitly credited.
