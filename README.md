# 20261214-2332-steiner-ratio-zh

Gilbert–Pollak Steiner 比猜想（Steiner ratio conjecture）五篇文献的中文全译合集（ctexbook，122 页），附 Lean 4 形式化工程核查与静态审计。生成日期：2026-12-14。

## 文件

- **Steiner比猜想-五篇文献全译.pdf**：122 页成书（XeLaTeX 两遍编译，0 error、0 undefined reference、0 overfull hbox、0 missing character）。
- **translation/**：ctexbook 源码工程（main.tex、macros-ke.tex、parts/、figs/、lean-excerpts/、tools/、qa/、STYLE.md、glossary.md、BRIEF.md、SOURCES.md）。
- **lean/**：第 4 章论文配套 Lean 4 工程 tejasvi/steiner-ratio-bound（标签 v4，提交 99f1d73）的源码快照（不含 .git 与编译缓存）；lean/README-AUDIT.md 是本卷的静态审计说明。
- **code/**：第 3 章论文配套 Python/C++ 仓库 keyisi2006/Steiner-Ratio（提交 8f19604）的源码快照（不含 .git），不是 Lean 工程。
- **SOURCES.md**：五篇文献与两个代码仓库的来源链接、版本与许可说明。

## 收录文献

| 章 | 文献 | 版本/出处 | 中译形式 |
|---|---|---|---|
| 1 | Du & Hwang, The Steiner ratio conjecture of Gilbert and Pollak is true | PNAS 87(23) (1990), 9464–9466；PMC55186 | 全文翻译（据扫描页转写） |
| 2 | Ivanov & Tuzhilin, Du–Hwang Characteristic Area: Catch-22 | arXiv:1402.6079v1 | 全文翻译 |
| 3 | Ke, Huang, Shu, He, Gai, Wang, Towards Solving the Gilbert–Pollak Conjecture via Large Language Models | arXiv:2601.22365v3；ICML 2026, PMLR 306 | 全文翻译（含附录 A–H） |
| 4 | Tomar, The Steiner ratio is at least 0.8564 | hexagon math 2611.00379v2 | 全文翻译（含 Lean 附录） |
| 5 | Zeng, On the Steiner ratio conjecture of Gilbert and Pollak | hexagon math 2612.01790v1 | 全文翻译 |
| 附录 A | Lean 4 形式化核查 | 第 4 章配套工程 | 静态审计与声明对照 |
| 附录 B | 术语表 | — | 中英对照 |
| 附录 C | 文献来源与版本说明 | — | 版本、转写与版权说明 |

## 编译

需要 TeX Live（xelatex，含 ctex、amsmath、amsthm、mathtools、booktabs、enumitem、tikz、tcolorbox、listings、algorithm/algorithmic、cleveref、natbib、xurl、hyperref 等）与中文字体（Fandol/Noto 均可）：

    cd translation
    xelatex main.tex
    xelatex main.tex

或：

    cd translation
    bash tools/build.sh

两遍编译后得到 122 页 PDF。qa/QA-REPORT.md 记录逐项检查、公式核对、编译检查与已知原文问题。

## 范围与限制（重要）

1. **Lean 4 证明未在本仓库重编译。** 第 4 章仓库 lean/ 的证书数据由 native_decide 检查，lean_kernel/ 的内核版用 decide +kernel；完整证明依赖约 94 GB（未压缩）的证书数据，作者报告在两台各 384 线程 / 708 GiB 内存的机器上完成构建。本仓库只做源码静态审计、版本/声明对照与仓库日志核对；lean/README-AUDIT.md 与书内附录 A 所说“未重编译”即指此。
2. **形式化范围的边界。** S43.Final.steiner_ratio_ge 与 S43K.Final.steiner_ratio_ge 均以 LemmaLayer Real（论文第 7 节的 (H1)–(H3) 几何引理层）为假设；证书定理 certificate 不含这些几何假设，但在 lean/ 中依赖编译检查公理。论文第 2–5 节中被主定理用到的几何引理、Du–Hwang 框架与基础情形没有全部形式化；分裂表合法性、数值转写也不是 Lean 定理。因此这不是“全篇论文无条件形式化”。
3. **第 5 章是未经同行评审的 AI 生成预印本**：hexagon 页面标注「Primarily AI-generated text / Human understanding: no parts」，作者自述论证由 ChatGPT 发现。译文照译，不作学术背书，证明正确性尚待专家审查。
4. **第 3、4 章的关系**：第 4 章作者 Tomar 指出 Ke 等人的两处几何证明存在缺口并补全相关引理；第 4 章还证明，仅凭已发表的估计无法达到 0.856。两章宜合读。
5. **第 1 章**为 PNAS 扫描页转写；原文是对猜想的“压缩证明”，后由第 2 章 Ivanov–Tuzhilin 指出其中「特征面积」概念的实质缺口。原文第 11 个引理前的“√3/2 倍”按上下文应为 2/√3 倍，译文已加脚注；其余存疑照源保留并在 QA 报告中列出。
6. **版权**：原文版权归原作者与出版方；译文仅供研究与教学参考，一切以原文为准。原文 PDF/LaTeX 源不随本仓库分发；若权利人提出异议，将删除相应内容。第 4 章 Lean 工程为 Apache-2.0，第 3 章配套代码为 MIT，许可证文本随各自目录保留。

## 翻译工程规范

translation/STYLE.md、translation/glossary.md、translation/BRIEF.md 记录逐句翻译规范、统一术语表与任务分片；translation/tools/ 包含自检、标签审校与编译脚本。各章 label/cite 均加章节前缀（c1:–c5:），避免多份参考文献与标签冲突。

## 相关链接

见 [SOURCES.md](SOURCES.md)。
