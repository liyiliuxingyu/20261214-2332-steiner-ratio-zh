# translation/ —— ctexbook 源码工程

本目录是《Steiner 比猜想：五篇文献全译（附 Lean 4 形式化核查）》的 XeLaTeX 源工程。
成书 PDF 位于仓库根目录：../Steiner比猜想-五篇文献全译.pdf。

## 编译

需要 TeX Live（xelatex，含 ctex、amsmath、amsthm、mathtools、booktabs、enumitem、tikz、tcolorbox、listings、algorithm/algorithmic、cleveref、natbib、xurl、hyperref 等）与中文字体（Fandol/Noto 均可）：

    xelatex main.tex
    xelatex main.tex

或：

    bash tools/build.sh

两遍编译得到 122 页 PDF。详细校核记录见 qa/QA-REPORT.md。

## 目录

- main.tex、macros-ke.tex：主文件与第 3 章宏定义。
- parts/：五章正文与附录 A–C。
- figs/：第 2 章 EPS 转换图与第 3 章图。
- lean-excerpts/：附录 A 的 Lean 代码选段。
- tools/：check.py（译文自检）、prefix_labels.py（标签/引用前缀）、label_audit.py、lean_audit.py、build.sh。
- qa/：QA 报告、标签/引用审计、Lean 静态审计、最终构建日志。
- STYLE.md、glossary.md、BRIEF.md、SOURCES.md：翻译规范、术语表、工作简报、文献来源。
