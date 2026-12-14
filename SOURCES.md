# 文献来源（SOURCES）

检索、下载与核对日期：2026-12-14。详见附录 C。

| # | 文献 | 版本/出处 | 链接 | 获取状态 |
|---|---|---|---|---|
| 1 | D.-Z. Du, F. K. Hwang, *The Steiner ratio conjecture of Gilbert and Pollak is true* | *Proc. Natl. Acad. Sci. USA* **87**(23) (1990), 9464–9466 | doi:10.1073/pnas.87.23.9464；PMC：https://pmc.ncbi.nlm.nih.gov/articles/PMC55186/ | PMC 扫描 PDF（3 页）；据 PDF 逐页转写 |
| 2 | A. O. Ivanov, A. A. Tuzhilin, *Du–Hwang Characteristic Area: Catch-22* | arXiv:1402.6079v1 (2014-02-25)，4 页 | https://arxiv.org/abs/1402.6079 | arXiv LaTeX 源，全文翻译 |
| 3 | Y. Ke, T. Huang, Y. Shu, D. He, J. Gai, L. Wang, *Towards Solving the Gilbert–Pollak Conjecture via Large Language Models* | arXiv:2601.22365v3 (2026-09-02)；ICML 2026, PMLR **306**, 56442–56498 | https://arxiv.org/abs/2601.22365；代码：https://github.com/keyisi2006/Steiner-Ratio | arXiv LaTeX 源，全文翻译（含附录） |
| 4 | T. S. Tomar, *The Steiner ratio is at least 0.8564* | hexagon math **2611.00379v2**（2026-11-12），19 页 | https://hexagonmath.org/2611.00379v2；PDF：https://hexagonmath.org/pdf/2611.00379v2；源码：https://hexagonmath.org/src/2611.00379v2 | hexagon LaTeX 源，全文翻译 |
| 5 | J. Zeng, *On the Steiner ratio conjecture of Gilbert and Pollak* | hexagon math **2612.01790v1**（2026-12-13），12 页；未经同行评审的预印本 | https://hexagonmath.org/2612.01790；PDF：https://hexagonmath.org/pdf/2612.01790v1；源码：https://hexagonmath.org/src/2612.01790v1 | hexagon LaTeX 源，全文翻译 |

## 配套代码与 Lean 4 工程

| 论文 | 仓库/标签 | 说明 |
|---|---|---|
| 第 3 章（2601.22365） | https://github.com/keyisi2006/Steiner-Ratio（commit `8f19604`） | 论文称「Reproducible codes and the final proof」；主要含 `certificate/`、`pipeline/`（Python/C++/LLM 调用脚本），非 Lean |
| 第 4 章（2611.00379v2） | https://github.com/tejasvi/steiner-ratio-bound（tag `v4`；本卷下载时为 `main` 分支） | Lean 4 + Mathlib：`lean/`（编译检查版）、`lean_kernel/`（仅内核检查版）、`checker/`、`generator/`、`paper/` 等；Lean 工具链 v4.35.0-rc3，Mathlib v4.35.0-rc3 |

## 版本与核对

- 第 1 章据 PMC 扫描 PDF 逐页转写；2004 年以前的 PNAS 文章有扫描页，公式以页面图像核对。
- 第 2 章按 arXiv:1402.6079v1 的 LaTeX 源。
- 第 3 章按 arXiv:2601.22365v3 的 LaTeX 源（2026-09-02 修订）；ICML 2026 正式版与 arXiv v3 的页码可能不同。
- 第 4 章按 hexagon 2611.00379v2；作者在 GitHub 仓库 `paper/main.tex` 中可能另有版本；本卷以 hexagon v2 为准。
- 第 5 章按 hexagon 2612.01790v1；该文自述「Primarily AI-generated text / Human understanding: no parts」，且作者评论「I will de-slop this and post on arxiv later」；本卷照译，不作学术背书。
- 译文仅供研究参考，一切以原文为准。
