# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

这是《TCP/IP详解 卷1：协议》+《TCP/IP详解 卷2：实现》的重构学习笔记：原理与源码合并对照（不再拆分原理卷/实现卷），基准为 **FreeBSD 15 内核协议栈**，并配套 netinet 用户态移植方案。目前仓库只有 README 与 LICENSE，`docs/` 尚未创建——README「文档目录」中的 Sphinx 目录树是本项目的规划目标，创建/扩展文档时以它为准。

## 写作约定（源自 README「源码引用约定」）

- 源码引用基准：https://github.com/mengdemao/freebsd-src （分支 `freebsd/15.0`），官方对照 https://cgit.freebsd.org/src/
- 只贴核心代码片段；完整源码跳转仓库并附带行号
- 原版书基于 4.3BSD Reno，FreeBSD 15 已移除或大改的机制用 `[OBSOLETE]` 标记并剔除，不要按原书直接对照
- 每章统一结构：协议原理 + 抓包样例 + Mermaid 流程图（放 `docs/_static/diagrams/`）+ FreeBSD 15 源码解析 + 调试方法
- 移植方案（chapter08-porting、appendix/userland-build）定位仅用于学习调试，**不适合生产环境**：垫片层替换内核 UMA、epoch、softclock、SMP 锁等组件，时序和并发行为与原生内核存在差异

## 许可证

- 笔记正文：CC BY-NC-SA 4.0
- FreeBSD 内核源码片段与自研垫片/用户态模拟代码：BSD 2-Clause

## 本地构建文档

依赖固化为项目级 venv 与 requirements.txt：

```bash
python3 -m venv .venv                     # 首次
.venv/bin/pip install -r requirements.txt # 首次
source .venv/bin/activate                 # 之后每次构建前激活
cd docs
make html          # 输出 docs/_build/html/
```

- 格式：reStructuredText；Mermaid 图用 `.. mermaid::` 指令（sphinxcontrib-mermaid 渲染），图表源文件放 `docs/_static/diagrams/`
- 部署：ReadTheDocs 自动构建 HTML / PDF
- reST 坑：`**加粗**` 等内联标记的结束符后直接跟全角标点（如 `（`）会导致 docutils "Inline strong start-string without end-string" 警告，结束符后需加半角空格
- `docs/` 目前是按 README 目录树搭好的骨架（章节内标注「待补充」），写作时逐节填充
