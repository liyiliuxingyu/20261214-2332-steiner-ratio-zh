# Steiner 比猜想：五篇文献全译（附 Lean 4 形式化核查）

交付日期：2026 年 12 月 14 日。

## 1. 交付物

1. **Steiner比猜想-五篇文献全译.pdf** —— 122 页 ctexbook 中文文集。收录：
   - 第 1 章 Du & Hwang，*The Steiner ratio conjecture of Gilbert and Pollak is true*（PNAS 1990；据 PMC 扫描页转写）；
   - 第 2 章 Ivanov & Tuzhilin，*Du--Hwang Characteristic Area: Catch-22*（arXiv:1402.6079v1）；
   - 第 3 章 Ke, Huang, Shu, He, Gai, Wang，*Towards Solving the Gilbert--Pollak Conjecture via Large Language Models*（arXiv:2601.22365v3；ICML 2026）；
   - 第 4 章 Tomar，*The Steiner ratio is at least 0.8564*（hexagon 2611.00379v2）；
   - 第 5 章 Zeng，*On the Steiner ratio conjecture of Gilbert and Pollak*（hexagon 2612.01790v1）；
   - 附录 A Lean 4 形式化核查；附录 B 术语表；附录 C 文献来源与版本说明。
2. **Steiner比猜想-中文LaTeX源.zip** —— 可重新编译的 XeLaTeX 源（main.tex、macros-ke.tex、parts/、figs/、lean-excerpts/、tools/、QA 报告等）。
3. **Steiner比猜想-Lean4源代码.zip** —— 第 4 章配套仓库 `tejasvi/steiner-ratio-bound`（标签 `v4`，提交 `99f1d73`），含 605 个 Lean 文件、Mathlib 固定版本与内核检查版证明；另附本卷的审计说明。
4. **Steiner比猜想-论文配套代码.zip** —— 第 3 章配套仓库 `keyisi2006/Steiner-Ratio`（提交 `8f19604`），Python/C++ 证书与 LLM 实验管线（非 Lean）。

## 2. 编译方法

需要 TeX Live（xelatex，含 ctex、amsmath、amsthm、mathtools、booktabs、enumitem、tikz、tcolorbox、listings、algorithm/algorithmic、cleveref、natbib、xurl、hyperref 等）与中文字体（Fandol/Noto 均可）。本卷在 TeX Live 2023 下编译：

    cd Steiner比猜想-中文LaTeX源
    xelatex main.tex
    xelatex main.tex

输出为 main.pdf。也可运行 `bash tools/build.sh`（会在 build/ 下另存一份 PDF）。

## 3. 核查结果

- 两遍 XeLaTeX 编译：**0 error、0 undefined reference/citation、0 overfull hbox、0 missing character**。
- 结构：labels=198、refs=439、cites=147、bibitems=86；重复 label/bibitem 0，未定义 ref/cite 0。
- 字体：正文 Fandol；Lean/代码使用 DejaVu Sans Mono。
- 详细核对记录见 `qa/QA-REPORT.md` 与 `qa/` 下的审计输出。

## 4. Lean 4 形式化核查的边界

- 第 4 章仓库的 `lean/` 是“编译检查版”：证书数据由 `native_decide` 检查；`lean_kernel/` 是“内核检查版”：数据检查用 `decide +kernel`。
- **本卷未独立重编译 Lean 证明**。完整证明需要约 94 GB（未压缩）的证书数据，作者报告使用两台 384 线程 / 708 GiB 内存的机器；本卷只做了源码静态审计、版本/声明对照与仓库日志核对。因此“构建通过”“公理恰为三条”等属于作者报告，不是本卷独立复现的结论。
- 形式化范围：`S43.Final.steiner_ratio_ge` 与 `S43K.Final.steiner_ratio_ge` 都以 `LemmaLayer Real`（论文第 7 节的 (H1)--(H3)）为假设；`certificate` 不含这些几何假设，但在 `lean/` 中依赖编译检查公理，在 `lean_kernel/` 中仅依赖三条标准公理。论文第 2--5 节中被主定理用到的几何引理、Du--Hwang 框架、基础情形并未全部形式化；分裂表合法性（每一表项是论文意义下的分裂）与数值转写也不是 Lean 定理，表作为数据嵌入、仅作解析/`mono`/`size`/骨架检查。因此 Lean 验证的是“假设几何引理层成立时，Steiner 比至少为 2141/2500，且证书数据通过检查”，而不是整篇论文从公理出发的无条件形式化。
- 作者 `lean/evidence/axioms.txt` 列出：`steiner_ratio_ge` 依赖 496 条 `native_decide` 公理 + 3 条标准公理；`certificate` 依赖 494 条 + 3 条标准公理（本卷未复现）。
- 第 3 章仓库没有 Lean 工程；不要把它与第 4 章的 Lean 证明混淆。

## 5. 已知问题与翻译处理

详见 `qa/QA-REPORT.md`。要点：

- 第 1 章原文第 11 个引理前的“长度至多增加 √3/2 倍”按上下文应为 2/√3 倍，译文已加脚注；原文 Lemma 2 未给证明、Lemma 5 引用 Lemma 4 等照源保留。
- 第 3 章原文附录 A--H 在本卷中：附录 A“相关工作”并入正文第 3.7 节，其余排为第 3.8--3.14 节；附录 G 的实验提示词按原文照录（英文），以保持可复现性。原稿中硬编码的内部“Theorem 4”改为 `\ref`。
- 第 3 章原算法使用 algorithm2e；本卷改为 algorithm+algorithmic，算法正文中的行号引用已相应改为第 10、11、16--21 行。
- 第 5 章是未经同行评审的预印本，hexagon 标注为“Primarily AI-generated text / Human understanding: no parts”，作者称论证由 ChatGPT 发现；译文照译，不作学术背书。
- 第 3 章个别原文存疑处（如 `|AM|` 疑为 `|AE|`、“sublevel/superlevel”、`Simpson Point Angles` 等）均照源保留并在 QA 报告中列出；第 2 章有一句语法含混，按上下文译出并在 QA 报告中说明。
- 第 4 章作者 Tomar 指出 Ke 等人的两处几何证明有缺口并在第 4 章补全；第 5 章声称给出新证明，其正确性尚待专家审查。本卷不对这些数学声明作独立判断。

## 6. 目录结构（LaTeX 源）

    Steiner比猜想-中文LaTeX源/
      main.tex
      macros-ke.tex
      BRIEF.md STYLE.md glossary.md SOURCES.md README.md
      parts/
        00-front.tex
        ch01-du-hwang.tex ch01/00-du-hwang.tex
        ch02-ivanov-tuzhilin.tex ch02/00-ivanov-tuzhilin.tex ch02/bib.tex
        ch03-ke.tex ch03/00-main.tex ch03/appA..appH.tex ch03/bib.tex
        ch04-tomar.tex ch04/00-tomar.tex ch04/bib.tex
        ch05-zeng.tex ch05/00-zeng.tex ch05/bib.tex
        appA-lean.tex appB-glossary.tex appC-sources.tex
      figs/ke/ figs/iv/
      lean-excerpts/
      tools/  check.py label_audit.py prefix_labels.py lean_audit.py build.sh
      qa/     QA-REPORT.md lean-audit.txt check-report.txt label-audit.txt build-final.log

## 7. 版权与使用

- 第 1 章：PNAS 1990，版权归美国国家科学院；经 PMC 获取。
- 第 2 章：arXiv:1402.6079v1（arXiv 非独占分发许可）。
- 第 3 章：arXiv:2601.22365v3，CC BY 4.0；ICML 2026，PMLR 306。
- 第 4、5 章：hexagon math 2611.00379v2、2612.01790v1，CC BY 4.0。
- 译文仅供研究参考，一切以原文为准；原文权利归原作者与出版方。
