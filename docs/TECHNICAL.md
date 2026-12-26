# Technical report

English | [简体中文](TECHNICAL.zh-CN.md)

Every value in this report was read directly from the distributed TTF binaries with `fonttools`. No value is inferred or copied from a specimen caption. The machine-readable source is [`data/nianmono.json`](../data/nianmono.json).

## File inventory

| File | Subfamily | `usWeightClass` | PostScript name | `fsSelection` | Version | Variable |
| --- | --- | --- | --- | --- | --- | --- |
| `NianMono-Regular.ttf` | Regular | 400 | NianMono-Regular | 192 | 1.000 | 静态 |
| `NianMono-Italic.ttf` | Italic | 400 | NianMono-Italic | 129 | 1.000 | 静态 |
| `NianMono-Medium.ttf` | Medium | 500 | NianMono-Medium | 128 | 1.000 | 静态 |
| `NianMono-MediumItalic.ttf` | Medium Italic | 500 | NianMono-MediumItalic | 129 | 1.000 | 静态 |
| `NianMono-Bold.ttf` | Bold | 700 | NianMono-Bold | 160 | 1.000 | 静态 |
| `NianMono-BoldItalic.ttf` | Bold Italic | 700 | NianMono-BoldItalic | 161 | 1.000 | 静态 |

## Common metrics

| Field | Value | Table |
| --- | --- | --- |
| Units per em | 1000 | `head` |
| `usWidthClass` | 5 (Normal) | `OS/2` |
| `fsType` | 0 | `OS/2` |
| `hhea` ascender / descender / lineGap | 940 / -260 / 0 | `hhea` |
| Glyphs per file | 30,646 | `maxp` |
| Mapped codepoints | 30,912 | `cmap` |
| Advance widths | 0, 600, 1200 | `hmtx` |
| `cmap` subtables | (0,3,4), (3,1,4), (3,10,12) | `cmap` |
| Tables | `GSUB`, `OS/2`, `cmap`, `gasp`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`, `prep` | sfnt directory |
| Outline format | TrueType | `glyf` / `loca` |
| Feature tags | `calt` only | `GSUB` |
| `GSUB` lookups | 48 | `GSUB` |
| Variable font | No; `fvar`, `gvar`, `HVAR`, `avar` absent in all six | — |
| `post.italicAngle` | 0 (upright) / -12 (italic) | `post` |
| `caretSlopeRise/Run` | 1000 / 213 in the three italics | `hhea` |
| Italic cuts | 3 supplied (real outlines) | `head.macStyle`, `OS/2.fsSelection` |

The `cmap` table is byte-identical across the six files. All six contain the same glyph set and the same advance set; only the outlines and the style-related flags differ. Verify with `data/nianmono.json`: `advance_identical_across_files` is true.

## Weight flags

| Subfamily | `macStyle` | `fsSelection` | Meaning |
| --- | --- | --- | --- |
| Regular 400 | 0 | 192 | Regular bit set; family default |
| Italic 400 | 2 | 129 | ITALIC bit set |
| Medium Italic 500 | 2 | 129 | ITALIC bit set |
| Medium 500 | 0 | 128 | Neither Regular nor Bold bit set |
| Italic 400 | 2 | 129 | ITALIC bit set; `italicAngle` -12 |
| Medium Italic 500 | 2 | 129 | ITALIC bit set; `italicAngle` -12 |
| Bold 700 | 1 | 160 | Bold bit set |
| Bold Italic 700 | 3 | 161 | Bold + ITALIC bits set |
| Bold Italic 700 | 3 | 161 | Bold + ITALIC bits set; `italicAngle` -12 |

## OpenType feature: calt

`GSUB` holds one feature record, `calt`, referencing 21 lookups. Its 48 lookup objects are a mix of type 6 (chaining contextual substitution) and type 1 (single substitution). The chaining lookups detect operator sequences built from `hyphen`, `equal`, `exclam`, `greater`, `less`, `colon`, and `bar`; the single-substitution lookups replace the first glyph with a dedicated ligature glyph, and the remaining glyphs map to `spacer`. Because `spacer` carries a normal 600-unit advance, the total advance of a ligature sequence equals the sum of its characters.

Ligature glyphs (21): `bar_greater.liga`, `colon_equal.liga`, `equal_equal.liga`, `equal_equal_equal.liga`, `equal_equal_greater.liga`, `equal_greater.liga`, `exclam_equal.liga`, `exclam_equal_equal.liga`, `greater_equal.liga`, `greater_equal_greater.liga`, `hyphen_greater.liga`, `hyphen_hyphen_greater.liga`, `less_bar.liga`, `less_bar_greater.liga`, `less_equal.liga`, `less_equal_greater.liga`, `less_equal_less.liga`, `less_greater.liga`, `less_hyphen.liga`, `less_hyphen_greater.liga`, `less_hyphen_hyphen.liga`

Context coverage includes `ampersand`, `asciicircum`, `asciitilde`, `asterisk`, `at`, `backslash`, `bar`, `colon`, `dollar`, `equal`, `exclam`, `greater`, `hyphen`, `less`, `numbersign`, `percent`, `period`, `plus`, `question`, `slash`, and `spacer`.

`liga` and `dlig` are absent. To disable the ligatures, use `font-feature-settings: "calt" 0` or `font-variant-ligatures: none`.

## Character coverage

Top 20 blocks by covered codepoints:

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
| Latin-1 Supplement | `U+0080-U+00FF` | 128 | 96 | 75.0% |
| Katakana | `U+30A0-U+30FF` | 96 | 96 | 100.0% |
| Hiragana | `U+3040-U+309F` | 96 | 93 | 96.9% |
| Latin Extended-B | `U+0180-U+024F` | 208 | 80 | 38.5% |
| Mathematical Operators | `U+2200-U+22FF` | 256 | 75 | 29.3% |
| Cyrillic | `U+0400-U+04FF` | 256 | 66 | 25.8% |

Blocks with zero coverage: Hebrew, Arabic, Hangul Syllables, Yi Syllables, Thaana, Devanagari, Cyrillic Supplement, and Kana Extended-A. See [`GLYPHS.md`](GLYPHS.md) for the full block table.

## Grid verification

`specimens/specimen-weight-compare.png` includes a character-grid check: three identical strings are set in Regular 400, Medium 500, and Bold 700 with one vertical rule per half-width cell (0.6 em at 12 px). Because the font has only 600 and 1200 unit advances and `calt` substitutions keep the same advance, all three lines start and end on the same cell boundaries. Each weight is labelled with its file name, `usWeightClass`, PostScript name, `macStyle`, and `fsSelection`.

## Italic implementation

The three italic files (`NianMono-Italic.ttf`, `NianMono-MediumItalic.ttf`, `NianMono-BoldItalic.ttf`) set `post.italicAngle` to -12, `hhea.caretSlopeRise` to 1000, and `hhea.caretSlopeRun` to 213. Their `macStyle` ITALIC bit and `fsSelection` ITALIC bit are set, so `fc-scan` reports them as italic faces of the same family.

The slope is applied to the outlines, not synthesized by a renderer: CJK ideographs, CJK punctuation, full-width quotation marks, and all 21 ligature glyphs are sheared together. In every file, `hmtx` lsb equals `glyf` xMin for all 30,633 non-empty glyphs, so the italic side bearings are recomputed from the sheared outlines.

Advances are unchanged: for all 30,912 mapped codepoints the six files agree on the advance width (0, 600, or 1200). `calt` substitutions keep the same total advance because the spacer glyphs carry a 600-unit advance. The grid verification in `specimen-family6.png` shows italic lines starting and ending on the same cell boundaries as their upright counterparts.

The italic binaries are about 1.3 MB larger than the upright ones because sheared coordinates no longer compress as well into TrueType short coordinates; this is expected and does not affect rendering or metrics.
