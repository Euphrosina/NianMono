# 更新记录

[English](CHANGELOG.md) | 简体中文

NianMono 的重要变更记录于此，格式参照 [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) 惯例。

## [1.000] - 2026-12-25

首次开源发布。

### 新增

- 六款分别绘制的静态字面：三档正体字重（Regular 400、Medium 500、Bold 700）与三款配套斜体。
- 每文件 30,646 个字形、30,912 个 Unicode 码位，六款 `cmap` 表完全一致。
- 1000 单位每 em 网格上的真等宽：半角步进 600、全角步进 1200。
- 唯一特性 `calt`，含 21 组箭头与比较运算符编程连字。
- 三款真实斜体轮廓：`italicAngle` -12、`caretSlopeRise/Run` 1000/213、`macStyle` 与 `fsSelection` 均置 ITALIC 位；中文标点、全角引号与连字字形一并倾斜。
- 六款逐码位步进一致；各文件 lsb 与 `glyf` xMin 全部对齐。
- 五张作者提供的预览图、一张牛皮纸参数全景重制版与一张 Claude 配色六款总览图。
- `data/nianmono.json` 中的机器可读检测数据。
- `scripts/` 下可复现的样张渲染脚本。
- 中英双语文档与 SIL 开源字体许可证 1.1 声明。

### 说明

- 本家族为静态字体，无可变字体表、可变轴或命名实例。
- 斜体为真实轮廓，无需倾斜体或合成斜切。
