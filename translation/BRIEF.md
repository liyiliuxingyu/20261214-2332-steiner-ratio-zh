# 项目简报（BRIEF）——所有译者必读

## 0. 一句话

把 5 篇与 Gilbert–Pollak Steiner 比猜想相关的论文严谨地译为中文，排成一部 ctexbook 文集（约 110–140 页），并附 Lean 4 形式化核查附录与可复现的 Lean 源代码。本卷由 Lead 统筹，译者按任务分片翻译，Lead 负责统稿、编译与交付。

## 1. 交付物

1. 中文 ctexbook PDF：《Steiner 比猜想：五篇文献全译（附 Lean 4 形式化核查）》。
2. 可重新编译的 XeLaTeX 源码（main.tex、parts/、figs/、tools/、QA 报告）。
3. Lean 4 源代码：Tomar 论文配套仓库 `tejasvi/steiner-ratio-bound`（含 545 个 Lean 文件与内核核查版本），以及 Ke 等人的配套计算代码仓库 `keyisi2006/Steiner-Ratio`（Python/C++，非 Lean）。完整仓库随交付压缩包提供，附录 A 做静态审计与声明对照。

## 2. 全书结构

- 前言（Lead）
- 第 1 章 Du & Hwang, *The Steiner ratio conjecture of Gilbert and Pollak is true*（PNAS 1990）
- 第 2 章 Ivanov & Tuzhilin, *Du–Hwang Characteristic Area: Catch-22*（arXiv:1402.6079）
- 第 3 章 Ke, Huang, Shu, He, Gai, Wang, *Towards Solving the Gilbert–Pollak Conjecture via Large Language Models*（arXiv:2601.22365v3 / ICML 2026）
- 第 4 章 Tomar, *The Steiner ratio is at least 0.8564*（hexagon 2611.00379v2）
- 第 5 章 Zeng, *On the Steiner ratio conjecture of Gilbert and Pollak*（hexagon 2612.01790v1）
- 附录 A Lean 4 形式化核查
- 附录 B 术语表
- 附录 C 文献来源与版本说明

## 3. 目录（项目根 /root/workspace/steiner-zh）

- main.tex：全书主文件（Lead 维护，不要改）。
- STYLE.md：翻译规范（必读）。
- glossary.md：统一术语表（必查）。
- SOURCES.md：文献来源与版本。
- src/：原文材料（只读）：
  - src/pdf/：各篇 PDF 与 pdftotext 文本。
  - src/hex/：第 4、5 章 LaTeX 源。
  - src/arxiv/2601.22365/：第 3 章 arXiv LaTeX 源与 fig/。
  - src/arxiv/1402.6079/：第 2 章 LaTeX 源与 eps 图。
  - src/repo/steiner-ratio-bound/、src/repo/Steiner-Ratio/：配套代码仓库。
- parts/：译文文件（你写的文件在这里，见任务）。
- parts/ch03/：第 3 章的分节文件。
- figs/ke/：第 3 章图片；figs/iv/：第 2 章图片。
- tools/check.py：自检脚本；tools/prefix_labels.py：Lead 用；tools/build.sh：全书编译。
- lean-excerpts/：附录 A 的 Lean 代码选段。
- build/：编译输出。

## 4. 工作流

1. 读本文件、STYLE.md、glossary.md。
2. 用 team_task_get 读取分配给你的任务；用 team_task_update claim（带 expected_revision）。
3. 读源文件（LaTeX 用 read 工具；PDF 用 src/pdf/*.layout.txt，必要时看页面图像）。
4. 逐段翻译，写入任务指定的文件。长文件可先写前半，再在文件末尾追加；每次追加须保证整文件 LaTeX 结构完整。
5. 自检：python3 tools/check.py <你的文件>；对照源文核对 \label 数量、定理环境数量、公式抽查。
6. team_task_update（action=complete）；send_message 给 lead，报告：完成文件、行数、字数、遗留问题、存疑译本、与源文的差异。

## 5. 硬性要求

- 只写任务指定的文件；绝不修改 main.tex、STYLE.md、glossary.md、src/、figs/、lean-excerpts/、别人的 parts 文件。
- 不新增 \usepackage、\newcommand、\chapter、\begin{document}。
- 数学公式、\label、\ref、\eqref、\cref、\cite 键逐字保留（第 3 章 \citet/\citep 按 STYLE 转换）。
- 段落结构保持（源文空行=译文空行）；不合并、不省略、不加译注。
- 术语统一（glossary.md）；首次出现「中文（English）」。
- 中文用书面学术语体；数学论述要读得通、逻辑衔接准确。
- 输出文件必须 UTF-8、以换行结尾；不得截断在环境/公式/段落中间。
- 不要运行全书编译（Lead 统稿编译）；不要访问网络（材料已备齐）。
- 原文疑似错误或无法确定译法：照原文直译，并在 send_message 中列出，不要擅自修正。

## 6. 交稿标准

- [ ] 与源文逐段对应，无遗漏段落。
- [ ] begin/end 完全配对；定理/引理/证明数量与源文一致；label 一个不少。
- [ ] 公式逐字一致（抽查 10 处，含行间公式）。
- [ ] 无整句英文残留（人名、术语、引用、代码、提示词原文除外）。
- [ ] 术语与 glossary 一致；无「这允许我们」「让我们」式机翻腔。
- [ ] 图表 caption 已译；TikZ 只改自然语言节点，坐标/样式/数学不动。
- [ ] check.py 无报错（或已逐条解释）。

## 7. 分工与文件

| 任务 | 负责人 | 源文 | 输出文件 |
|---|---|---|---|
| 第 3 章主文 | ke-main | arxiv/2601.22365 的 example_paper/preliminary/system/result/conclusion/limitations/related_work | parts/ch03/00-main.tex |
| 第 3 章附录 A、B、H | ke-theory | appendix.tex 的 A、B 节；math_version.tex | parts/ch03/appA.tex, appB.tex, appH.tex |
| 第 3 章附录 C、D | ke-proofs | appendix.tex 的 C、D 节 | parts/ch03/appC.tex, appD.tex |
| 第 3 章附录 E、G | ke-algos | appendix.tex 的 E、G 节 | parts/ch03/appE.tex, appG.tex |
| 第 4 章 | tomar | hex/2611.00379v2/main.tex | parts/ch04/00-tomar.tex |
| 第 5 章 | zeng | hex/2612.01790v1/gilbert-pollak.tex | parts/ch05/00-zeng.tex |
| 第 1、2 章、前言、附录 A/B/C、统稿 | lead | 全部 | 其余文件 |

## 8. 第 3 章的文件与节号说明

- 译文中的章节标题由各译者按原文层级写 \section/\subsection；章号「第 3 章」由 main.tex 的 \chapter 给出。
- 原文附录的字母编号（A、B、C、D、E、G、H）在本卷中由 ~\ref 自动编号；译者只写 \section{...}，不要写死的「附录 A」。
- 原文的 appendix 环境（\appendix）不要写；附录 A–H 统一用 \section 并保留原 \label（如 app:math_version）。
- 第 3 章主文末尾的 \section*{Acknowledgements}、\section*{Impact Statement} 改为中文标题（\section*{致谢}、\section*{影响声明}）。
- 第 3 章参考文献由 Lead 生成，放在章末；正文不要写 \bibliography。

## 9. 图表路径

- 第 3 章：\includegraphics 的路径由源文 `fig/xxx` 改为 `figs/ke/xxx`。
- 第 2 章：源文 EPS 已转成 `figs/iv/*.pdf`；图片按源文 5 个 EPS 的对应关系，可把单图/双图/三图合并为一个 figure 环境。
