# NianMono

[English](README.md) | 简体中文

[![License: OFL 1.1](https://img.shields.io/badge/license-OFL--1.1-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.000-informational.svg)](CHANGELOG.md)
[![Styles](https://img.shields.io/badge/styles-6-informational.svg)](#字体家族)
[![Glyphs](https://img.shields.io/badge/glyphs-30%2C646-informational.svg)](#技术规格)
[![Unicode](https://img.shields.io/badge/codepoints-30%2C912-informational.svg)](#字符覆盖)
[![Variable](https://img.shields.io/badge/variable--font-no-lightgrey.svg)](#可变字体状态)
[![Release](https://img.shields.io/badge/release-v1.000-green.svg)](https://github.com/Euphrosina/NianMono/releases/tag/v1.000)

NianMono 是一套开源等宽字体，面向代码、终端输出、表格与中英文混排。家族提供六款分别绘制的静态字面：三档正体字重（Regular 400、Medium 500、Bold 700）与各自配套的斜体。本仓库中的全部度量、字形数、特性与字符统计均使用 `fonttools` 直接读取分发的 TTF 二进制文件得出，没有从样张图片反推任何参数。

> [!NOTE]
> NianMono 是静态字体家族。六个文件均不含 `fvar`、`gvar`、`HVAR`、`avar` 表，因此没有任何可变轴，字重之间也不存在插值。请勿使用伪粗，也不要用 CSS `font-weight` 搭字重滑块来模拟可变字体。

## 目录

- [项目简介](#项目简介)
- [字体家族](#字体家族)
- [设计特点](#设计特点)
- [下载发布包](#下载发布包)
- [安装](#安装)
- [使用](#使用)
- [编程连字](#编程连字)
- [字符覆盖](#字符覆盖)
- [可变字体状态](#可变字体状态)
- [字体样张](#字体样张)
- [编辑推荐](#编辑推荐)
- [技术规格](#技术规格)
- [仓库结构](#仓库结构)
- [生成样张](#生成样张)
- [参与贡献](#参与贡献)
- [支持](#支持)
- [许可证](#许可证)

## 项目简介

| 项目 | 数值 |
| --- | --- |
| 字体家族名 | NianMono |
| 版本 | 1.000 |
| 格式 | TrueType（`*.ttf`） |
| 字面数 | 6 款（3 字重 × 2 倾斜） |
| 斜体倾角 | Italic、Medium Italic、Bold Italic 均为 -12 度 |
| 宽度等级 | 5（正常） |
| 每 em 单位数 | 1000 |
| 半角步进 | 600 |
| 全角步进 | 1200 |
| 每文件字形数 | 30,646 |
| Unicode 码位数 | 30,912 |
| OpenType 特性 | 1 项（`calt`） |
| 编程连字 | 21 组 |
| 可变字体 | 否 |
| 嵌入许可 | `fsType` 0；二进制内未声明授权 |

核心是严格的 1:2 步进关系：在 1000 单位每 em 的网格上，半角字符占 600 单位、全角汉字占 1200 单位，中文与拉丁字母落在同一套字符格子里，中英混排时列位不会漂移。六个文件的 `cmap` 表、字形数与步进集合完全一致。

## 字体家族

| 子家族 | `usWeightClass` | PostScript 名 | 文件 | `macStyle` | `fsSelection` |
| --- | --- | --- | --- | --- | --- |
| Regular | 400 | `NianMono-Regular` | `NianMono-Regular.ttf` | 0 | 192 |
| Italic | 400 | `NianMono-Italic` | `NianMono-Italic.ttf` | 2 | 129 |
| Medium | 500 | `NianMono-Medium` | `NianMono-Medium.ttf` | 0 | 128 |
| Medium Italic | 500 | `NianMono-MediumItalic` | `NianMono-MediumItalic.ttf` | 2 | 129 |
| Bold | 700 | `NianMono-Bold` | `NianMono-Bold.ttf` | 1 | 160 |
| Bold Italic | 700 | `NianMono-BoldItalic` | `NianMono-BoldItalic.ttf` | 3 | 161 |

六款字面均为各自独立的轮廓，不是同一母版的合成变体。它们在 `OS/2` 与 `head` 中的标志位差别会直接影响字体菜单：

- Regular 400 是家族的 Regular 位（`fsSelection` 192，`macStyle` 0）。
- Medium 500 既未标 Regular 也未标 Bold（`fsSelection` 128，`macStyle` 0），部分应用会把它列为独立字款而非默认字面。
- Bold 700 带 Bold 位（`macStyle` 1，`fsSelection` 160）。
- Italic、Medium Italic、Bold Italic 均置 ITALIC 位（`macStyle` 2 / 3，`fsSelection` 129 / 161），`post.italicAngle` 为 -12，`hhea.caretSlopeRise/Run` 为 1000/213。

推荐分工：Regular 400 用于长正文与终端默认字面；Medium 500 用于 UI 标签、次级标题与深色主题代码；Bold 700 用于标题与短句强调。三款斜体是真实轮廓，适合注释、引用与强调，请勿依赖浏览器合成斜切。

## 设计特点

- **网格**：1000 单位每 em，`hhea` ascender 940、descender -260、line gap 0。全字体只有三种步进值：0、600、1200。
- **等宽纪律**：拉丁字母、数字、标点、CJK 汉字、假名与制表符共用 600/1200 网格，一个汉字恰好等于两个拉丁格。
- **笔画与字腔**：端点平直、字腔开敞，小字号仍可认读；三档字重增加墨量而不挤塌字腔。
- **文种**：拉丁字母（含 Latin Extended Additional）、希腊文、西里尔文、平假名、片假名、注音符号、CJK 统一汉字、CJK 扩展 A、康熙部首、制表符、箭头、数学运算符与带圈字母数字。
- **排版整形**：唯一特性 `calt`，共 48 个查找表。上下文链式规则识别运算符序列后替换为单个连字字形，字符步进保持不变，因此启用连字后列位仍然对齐。

## 下载发布包

字体发布包挂在 [v1.000 Release](https://github.com/Euphrosina/NianMono/releases/tag/v1.000) 上，不在仓库文件树里。请到 Release 页下载：

| 发布包 | 直链 | 内容 |
| --- | --- | --- |
| `NianMono-1.000-fonts.zip`（54 MB） | [下载](https://github.com/Euphrosina/NianMono/releases/download/v1.000/NianMono-1.000-fonts.zip) | 六个原始 TTF、`LICENSE`、中英 README / CHANGELOG / CONTRIBUTING、`INSTALL.md`、`安装说明.txt` |
| `NianMono-1.000-italics.zip`（29 MB） | [下载](https://github.com/Euphrosina/NianMono/releases/download/v1.000/NianMono-1.000-italics.zip) | 仅三款斜体 TTF，附 `INSTALL.md`、`安装说明.txt`、`docs/ITALICS.md`、`LICENSE` 与斜体样张 |
| `NianMono-1.000-specimens.zip`（4.8 MB） | [下载](https://github.com/Euphrosina/NianMono/releases/download/v1.000/NianMono-1.000-specimens.zip) | 八张预览图、七个渲染脚本、技术与覆盖报告、`data/nianmono.json` |
| `SHA256SUMS.txt` | [下载](https://github.com/Euphrosina/NianMono/releases/download/v1.000/SHA256SUMS.txt) | 两个压缩包的校验和 |

macOS / Linux 校验：

```bash
sha256sum -c SHA256SUMS.txt
```

Windows（PowerShell）：

```powershell
Get-FileHash NianMono-1.000-fonts.zip -Algorithm SHA256
```

只需要原始字体而不需要整包时，可直接从 [`fonts/`](fonts) 取用。

## 安装

1. 从[上方下载表](#下载发布包)下载 `NianMono-1.000-fonts.zip`，或从 [`fonts/`](fonts) 取单个文件，或克隆本仓库：

   ```bash
   git clone https://github.com/Euphrosina/NianMono.git
   cd NianMono
   ```

2. 通过操作系统的字体管理工具安装所需字重。
3. Web 项目中，把 `fonts/` 复制到静态资源目录，并在 CSS 中分别声明每个字重。

若所用工具只暴露 `font-weight: 400` 与 `font-weight: 700`，Medium 500 仍可通过独立的 `@font-face` 家族名或按文件名显式加载。

## 使用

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

家族提供真实斜体轮廓。请在独立的 `@font-face` 块中以 `font-style: italic` 声明，例如 `src: url("fonts/NianMono-MediumItalic.ttf")` 搭配 `font-weight: 500`，不要依赖合成的斜切。若想保留原始运算符，可用 `font-variant-ligatures: none` 或 `font-feature-settings: "calt" 0` 关闭编程连字。

## 编程连字

`calt` 共覆盖 21 个连字字形。下表每行都是真实的字符序列与二进制中存储的字形名。

| 序列 | 连字字形 |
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

这些是上下文替换，不是新增 Unicode 码位：底层文本仍可作为 `->`、`=>`、`!=` 正常选择与复制。

## 字符覆盖

覆盖率依据 `NianMono-Regular.ttf` 的 `cmap` 实测，另两个文件完全一致。完整区块表见 [`data/nianmono.json`](data/nianmono.json) 与 [`docs/GLYPHS.zh-CN.md`](docs/GLYPHS.zh-CN.md)。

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

需要注意的点：

- CJK 统一汉字（20,992 / 20,992）与 CJK 扩展 A（6,592 / 6,592）为完整覆盖；扩展 C-F 为部分覆盖，162 / 17,648。
- 基本拉丁与 Latin-1 补充各覆盖 128 个中的 96 个（可打印区间）；拉丁扩展 A 覆盖 127 / 128。
- 片假名（96 / 96）与制表符（128 / 128）完整；平假名 93 / 96，注音符号 43 / 48。
- 希腊文 49 / 144，西里尔文 66 / 256，Latin Extended Additional 170 / 256。
- 希伯来文、阿拉伯文、韩文谚文音节均为零覆盖。

## 可变字体状态

NianMono 不是可变字体。六个文件均已检查 `fvar`、`gvar`、`HVAR`、`avar` 表，全部缺失。`usWidthClass` 只有一个固定值（5），因此同样没有宽度轴。字重与倾斜变化必须来自六个真实文件。

## 字体样张

[`specimens/`](specimens) 收录八张预览图。其中五张为作者提供并原样保存；`specimen-weight-compare.png` 是沿用牛皮纸 Claude 配色重制的参数全景版；`specimen-family6.png` 是 Claude 配色的六款总览图，`specimen-italics.png` 是 Claude 配色的三款斜体专用样张。

| 文件 | 说明 |
| --- | --- |
| `specimen-light.png` | 常规单栏样张，浅底深字 |
| `specimen-dark.png` | 常规单栏样张，深底浅字，用于检验反白 |
| `specimen-code-ligatures.png` | 深色技术风样张，逐条记录 21 组 `calt` 替换 |
| `specimen-vscode-3weights.png` | VSCode Dark+ 风格编辑器三字重正体对比，含语法高亮 |
| `specimen-family6.png` | Claude 配色牛皮纸六款总览：浅深对照、逐款参数与斜体格线验证 |
| `specimen-italics.png` | Claude 配色三款斜体专用样张，附 Regular 400 正体基准格线 |
| `specimen-magazine-16x9.png` | 16:9 牛皮纸杂志跨页，Claude 风格珊瑚橙配色 |
| `specimen-weight-compare.png` | 牛皮纸 Claude 配色浅深对照，含逐字重参数、代码样本、灰度递进与格线验证 |

### 全部预览图

<table>
  <tr>
    <td valign="top">
      <img src="specimens/specimen-light.png" width="420" alt="浅色背景下的 NianMono 常规字体样张"><br>
      <sub>01 / 浅底常规样张</sub>
    </td>
    <td valign="top">
      <img src="specimens/specimen-dark.png" width="420" alt="深色背景下的 NianMono 常规字体样张"><br>
      <sub>02 / 深底反白样张</sub>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <img src="specimens/specimen-code-ligatures.png" width="420" alt="深色技术风样张，记录 21 组 calt 连字"><br>
      <sub>03 / 21 组连字实测</sub>
    </td>
    <td valign="top">
      <img src="specimens/specimen-vscode-3weights.png" width="420" alt="VSCode Dark+ 风格三字重正体编辑器对比"><br>
      <sub>04 / VSCode Dark+ 三字重对比</sub>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <img src="specimens/specimen-magazine-16x9.png" width="420" alt="16:9 牛皮纸杂志跨页，珊瑚橙配色"><br>
      <sub>05 / 16:9 杂志跨页</sub>
    </td>
    <td valign="top">
      <img src="specimens/specimen-weight-compare.png" width="420" alt="中英混排字重对照与字符格线验证"><br>
      <sub>06 / 参数全景与格线验证</sub>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <img src="specimens/specimen-family6.png" width="420" alt="Claude 配色 NianMono 六款家族总览"><br>
      <sub>07 / 六款家族与斜体格线验证</sub>
    </td>
    <td valign="top">
      <sub>六套独立轮廓，3 字重 × 2 倾斜。</sub>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <img src="specimens/specimen-italics.png" width="420" alt="Claude 配色 NianMono 三款斜体专用样张"><br>
      <sub>08 / 三款斜体与正体基准格线</sub>
    </td>
    <td valign="top">
      <sub>三套真实斜体轮廓，倾角均为 -12 度。</sub>
    </td>
  </tr>
</table>

## 编辑推荐

**Medium 500** 是最通用的一档。它在浅底与深底都站得住，既没有 Regular 400 在小字号下的发灰，也没有 Bold 700 在较长行里的偏重，因此代码编辑器与其 UI 标签可以共用一档。这是基于样张渲染效果的排版建议，不是对六套轮廓的质量排序。

## 技术规格

| 字段 | 数值 | 来源 |
| --- | --- | --- |
| 家族名 | `NianMono` | `name` ID 1 / 16 |
| 子家族名 | Regular / Medium / Bold | `name` ID 2 / 17 |
| PostScript 名 | `NianMono-<子家族名>` | `name` ID 6 |
| 版本 | 1.000 | `name` ID 5 |
| `usWeightClass` | 400 / 500 / 700 | `OS/2` |
| `post.italicAngle` | 0 / -12 | `post` |
| `caretSlopeRise/Run` | 1000 / 213（斜体） | `hhea` |
| `usWidthClass` | 5 | `OS/2` |
| `unitsPerEm` | 1000 | `head` |
| `fsType` | 0 | `OS/2` |
| `numGlyphs` | 30,646 | `maxp` |
| 已映射码位 | 30,912 | `cmap` |
| `cmap` 子表 | (0,3,4)、(3,1,4)、(3,10,12) | `cmap` |
| 数据表 | `GSUB`、`OS/2`、`cmap`、`gasp`、`glyf`、`head`、`hhea`、`hmtx`、`loca`、`maxp`、`name`、`post`、`prep` | sfnt 目录 |
| 特性标签 | `calt` | `GSUB` |
| ITALIC 位 | `macStyle` 2/3；`fsSelection` 129/161 | `head`、`OS/2` |
| `GSUB` 查找表 | 48 | `GSUB` |
| 可变字体表 | 无 | `fvar`、`gvar`、`HVAR`、`avar` |

完整报告（含文件清单与连字字形列表）见 [`docs/TECHNICAL.zh-CN.md`](docs/TECHNICAL.zh-CN.md)。

## 仓库结构

```text
NianMono/
├── .github/FUNDING.yml          支持入口配置
├── CHANGELOG.md                 发布记录
├── CHANGELOG.zh-CN.md           发布记录（中文）
├── CONTRIBUTING.md              贡献指南
├── CONTRIBUTING.zh-CN.md        贡献指南（中文）
├── LICENSE                      SIL 开源字体许可证 1.1
├── README.md                    英文文档
├── README.zh-CN.md              本文档
├── data/nianmono.json           机器可读的字体检测数据
├── docs/
│   ├── GLYPHS.md                字符覆盖报告
│   ├── GLYPHS.zh-CN.md         字符覆盖报告（中文）
│   ├── TECHNICAL.md             完整技术报告
│   ├── TECHNICAL.zh-CN.md       完整技术报告（中文）
│   └── wechat-pay.png          收款码
├── fonts/                      六个原始 TTF 文件
├── scripts/                    样张渲染脚本
└── specimens/                  八张预览图
```

## 生成样张

渲染脚本依赖 Python 3、`Pillow`、`fonttools`，纸纹效果另需 `numpy`。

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

`scripts/render_nian_specimen.py` 输出常规浅色与深色样张，以及字重对照与连字样张。字体缺失的字符会被跳过并在标准错误中告警，因此样张只列出字体真正覆盖的字。`scripts/render_weight_compare_kraft.py` 生成参数全景对比图；`scripts/render_family6.py` 生成含斜体格线验证的六款总览图；`scripts/render_italics.py` 生成斜体专用样张。`specimens/` 中五张为作者提供的预览图，第六张为上文所述重制版，第七张为六款总览图，第八张为斜体专用样张；脚本可用于从二进制复现同一套视觉语言。

## 参与贡献

参见 [`CONTRIBUTING.zh-CN.md`](CONTRIBUTING.zh-CN.md)。提交缺字、字距或 `calt` 行为的问题时，请附上字体文件名、完整字符串与渲染环境。

## 支持

如果 NianMono 对你有帮助，可以请我喝杯奶茶。这完全自愿，与任何授权授予或支持承诺无关。

<img src="docs/wechat-pay.png" width="240" alt="微信支付收款码">

## 许可证

NianMono 依据 [SIL 开源字体许可证 1.1 版](LICENSE) 发布。字体可依该许可证条款使用、研究、修改与再分发。`NianMono` 声明为保留字体名称（Reserved Font Name）。

字体二进制本身为 `fsType` 0 且不含内嵌授权字符串，OFL 1.1 声明随本次开源发布补上。本仓库中的样张图与文档同属该项目，除明确标注来源的第三方内容外，同样适用该许可证。
