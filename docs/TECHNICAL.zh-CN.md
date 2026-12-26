# 技术报告

[English](TECHNICAL.md) | 简体中文

本报告中的全部数值均使用 `fonttools` 直接读取分发的 TTF 二进制文件得出，未做任何推测，也未依据样张图注反推。机器可读版本见 [`data/nianmono.json`](../data/nianmono.json)。

## 文件清单

| 文件 | 子家族 | `usWeightClass` | PostScript 名 | `fsSelection` | 版本 | 可变 |
| --- | --- | --- | --- | --- | --- | --- |
| `NianMono-Regular.ttf` | Regular | 400 | NianMono-Regular | 192 | 1.000 | 静态 |
| `NianMono-Italic.ttf` | Italic | 400 | NianMono-Italic | 129 | 1.000 | 静态 |
| `NianMono-Medium.ttf` | Medium | 500 | NianMono-Medium | 128 | 1.000 | 静态 |
| `NianMono-MediumItalic.ttf` | Medium Italic | 500 | NianMono-MediumItalic | 129 | 1.000 | 静态 |
| `NianMono-Bold.ttf` | Bold | 700 | NianMono-Bold | 160 | 1.000 | 静态 |
| `NianMono-BoldItalic.ttf` | Bold Italic | 700 | NianMono-BoldItalic | 161 | 1.000 | 静态 |

## 通用度量

| 字段 | 数值 | 数据表 |
| --- | --- | --- |
| 每 em 单位数 | 1000 | `head` |
| `usWidthClass` | 5（正常） | `OS/2` |
| `fsType` | 0 | `OS/2` |
| `hhea` ascender / descender / lineGap | 940 / -260 / 0 | `hhea` |
| 每文件字形数 | 30,646 | `maxp` |
| 已映射码位 | 30,912 | `cmap` |
| 步进值 | 0、600、1200 | `hmtx` |
| `cmap` 子表 | (0,3,4)、(3,1,4)、(3,10,12) | `cmap` |
| 数据表 | `GSUB`、`OS/2`、`cmap`、`gasp`、`glyf`、`head`、`hhea`、`hmtx`、`loca`、`maxp`、`name`、`post`、`prep` | sfnt 目录 |
| 轮廓格式 | TrueType | `glyf` / `loca` |
| 特性标签 | 仅 `calt` | `GSUB` |
| `GSUB` 查找表 | 48 | `GSUB` |
| 可变字体 | 否，六款 `fvar`、`gvar`、`HVAR`、`avar` 均缺失 | — |
| `post.italicAngle` | 0（正体）/ -12（斜体） | `post` |
| `caretSlopeRise/Run` | 三款斜体均为 1000 / 213 | `hhea` |
| 斜体字面 | 3 款（真实轮廓） | `head.macStyle`、`OS/2.fsSelection` |

六个文件的 `cmap` 表完全一致，字形集与步进集合相同；差别只在轮廓与字面相关标志位。可用 `data/nianmono.json` 中的 `advance_identical_across_files` 核验。

## 字重标志位

| 子家族 | `macStyle` | `fsSelection` | 含义 |
| --- | --- | --- | --- |
| Regular 400 | 0 | 192 | 置 Regular 位，家族默认字面 |
| Italic 400 | 2 | 129 | 置 ITALIC 位 |
| Medium Italic 500 | 2 | 129 | 置 ITALIC 位 |
| Medium 500 | 0 | 128 | 既未置 Regular 位也未置 Bold 位 |
| Bold 700 | 1 | 160 | 置 Bold 位 |
| Bold Italic 700 | 3 | 161 | 同时置 Bold 与 ITALIC 位 |

## OpenType 特性：calt

`GSUB` 只有一个特性记录 `calt`，引用 21 个查找表；全部 48 个查找对象由类型 6（链式上下文替换）与类型 1（单字替换）组成。链式查找识别由 `hyphen`、`equal`、`exclam`、`greater`、`less`、`colon`、`bar` 组成的运算符序列，单字替换把首字形换成专用连字字形，其余字形映射到 `spacer`。由于 `spacer` 仍带 600 单位步进，连字序列的总步进等于各字符步进之和，列位不会错位。

连字字形（21 个）：`bar_greater.liga`, `colon_equal.liga`, `equal_equal.liga`, `equal_equal_equal.liga`, `equal_equal_greater.liga`, `equal_greater.liga`, `exclam_equal.liga`, `exclam_equal_equal.liga`, `greater_equal.liga`, `greater_equal_greater.liga`, `hyphen_greater.liga`, `hyphen_hyphen_greater.liga`, `less_bar.liga`, `less_bar_greater.liga`, `less_equal.liga`, `less_equal_greater.liga`, `less_equal_less.liga`, `less_greater.liga`, `less_hyphen.liga`, `less_hyphen_greater.liga`, `less_hyphen_hyphen.liga`

上下文覆盖的字形包括 `ampersand`、`asciicircum`、`asciitilde`、`asterisk`、`at`、`backslash`、`bar`、`colon`、`dollar`、`equal`、`exclam`、`greater`、`hyphen`、`less`、`numbersign`、`percent`、`period`、`plus`、`question`、`slash` 与 `spacer`。

字体中不存在 `liga` 与 `dlig`。如需关闭连字，使用 `font-feature-settings: "calt" 0` 或 `font-variant-ligatures: none`。

## 字符覆盖

按覆盖码位数排序的前 20 个区块：

| Unicode 区块 | 范围 | 区块码位数 | 已覆盖 | 占比 |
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

零覆盖区块：希伯来文、阿拉伯文、韩文谚文音节、彝文音节、Thaana、天城文、西里尔文补充、假名扩展 A。完整区块表见 [`GLYPHS.zh-CN.md`](GLYPHS.zh-CN.md)。

## 格线验证

`specimens/specimen-weight-compare.png` 含字符格线验证：同一段文字分别以 Regular 400、Medium 500、Bold 700 排三行，按半角格（12px 字号下 0.6em）逐格画竖线。由于字体只有 600 与 1200 两种步进，且 `calt` 替换不改变步进，三行的起止落在完全相同的格边界上。每个字重都标了文件名、`usWeightClass`、PostScript 名、`macStyle` 与 `fsSelection`。

## 斜体实现

三款斜体（`NianMono-Italic.ttf`、`NianMono-MediumItalic.ttf`、`NianMono-BoldItalic.ttf`）的 `post.italicAngle` 为 -12，`hhea.caretSlopeRise` 为 1000，`hhea.caretSlopeRun` 为 213；`macStyle` 与 `fsSelection` 的 ITALIC 位均已置位，因此 `fc-scan` 会识别为同家族的斜体字面。

倾斜作用于轮廓本身，并非渲染器合成：汉字、中文标点、全角引号与 21 个连字字形一并右倾。六款文件中，`hmtx` 的 lsb 与 `glyf` 的 xMin 在全部 30,633 个非空字形上完全相等，斜体的左边距按倾斜后的轮廓重新计算。

步进完全未动：30,912 个已映射码位在六款文件上的步进值（0、600、1200）逐码位一致；`calt` 替换后 `spacer` 仍带 600 单位步进，连字前后总宽度不变。`specimen-family6.png` 的格线验证可见斜体行与对应正体行起止落在同一格边界。

斜体二进制比正体大约 1.3 MB，原因是倾斜后的轮廓坐标不再适合 TrueType 的短坐标压缩，属正常现象，不影响渲染与度量。
