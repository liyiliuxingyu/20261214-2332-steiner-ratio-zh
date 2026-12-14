# QA 报告

日期：2026-12-14。范围：五篇文献中译、全书排版、Lean 源码静态审计。

## 1. 译文与源码规模

| 章 | 文件 | 行数 | 汉字数 | label 数 |
|---|---|---:|---:|---:|
| 第 1 章（Du--Hwang） | parts/ch01/00-du-hwang.tex | 249 | 3670 | 18 |
| 第 2 章（Ivanov--Tuzhilin） | parts/ch02/00-ivanov-tuzhilin.tex | 41 | 1431 | 2 |
| 第 3 章主文（Ke 等） | parts/ch03/00-main.tex | 360 | 8443 | 27 |
| 第 3 章附录 A、B、C、D、E、G、H | parts/ch03/app*.tex | 2161 | 21608 | 60 |
| 第 4 章（Tomar） | parts/ch04/00-tomar.tex | 488 | 12622 | 44 |
| 第 5 章（Zeng） | parts/ch05/00-zeng.tex | 652 | 7017 | 26 |
| **合计** | — | **3951** | **49785** | **177** |

另有各章参考文献（共 86 条）与 front/back matter；全书共 122 页。

## 2. 结构与引用检查

- `python3 tools/label_audit.py`：labels=198，refs=439，cites=147，bibitems=86；**重复 label 0、重复 bibitem 0、未定义 ref 0、未定义 cite 0**。
- `python3 tools/check.py --allow-english parts/ch0*`：环境配对全部通过；无占位、无禁区命令、无遗留 `\citet/\citep`。
- 第 3 章源文 label 87 个 vs 译文 87 个（其中新增 `table:B_conditions` 一个，因源文仅在注释表中出现；其余一一对应）。
- 第 4 章 label 44 个与源文一致；第 5 章 label 26 个与源文一致。
- 公式核对：第 3 章 main/appA/B/C/D/E/H 由各位译者逐项比对（行间公式 100% 对应；`\text` 中自然语言按 STYLE 译中文）；第 4 章 1516 个行内公式、9 个行间公式逐项一致；第 5 章 30 个行间公式一致。

## 3. 编译检查

- 工具：TeX Live 2023，XeLaTeX，ctexbook；`bash tools/build.sh` 两遍编译。
- 结果：**0 error、0 undefined reference/citation、0 overfull hbox、0 missing character**；PDF 122 页。
- 字体：正文用 Fandol（ctex 默认），代码用 DejaVu Sans Mono，解决 Lean 符号缺字。
- 图：第 2 章 5 幅 EPS 图已由 Ghostscript 转换为 PDF；第 3 章图均改用 figs/ke/；第 4、5 章 TikZ 原样保留。
- 视觉抽查：第 1、2、3、5 章标题页、第 2 章图 2.1/2.2、第 3 章算法页、图 3.1/3.2、第 4 章 TikZ 图、附录 A 表格与 Lean 代码清单均正常。曾发现第 2 章图 2.2 三图叠放、第 3 章 title 孤字、第 4/5 章 URL 断在词中、算法行号引用偏移，均已修正。

## 4. Lean 4 静态审计

- 仓库：`tejasvi/steiner-ratio-bound`，标签 `v4` = 提交 `99f1d7369809171ee9d495ba15c58fa4e2d3cc59`；Lean `v4.35.0-rc3`；Mathlib `c55e6e786f49471c72fbddbec5415808896aec1e`。
- 605 个 `.lean` 文件（lean/ 545，lean_kernel/ 60），26,718 行。
- 静态审计（剥离注释与字符串）：`lean/` 有 2 个 `sorry`（均在 `S43/Statements.lean` 的占位声明中）、0 `admit`、0 自定义 `axiom`、524 处 `native_decide`；`lean_kernel/` 有 2 个 `sorry`（模块化复制的声明文件）、0 `native_decide`。
- **未独立重编译**：缺少约 94 GB 未压缩证书数据；作者报告完整构建使用两台 384 线程 / 708 GiB 机器。本附录的结论仅为静态审计 + 声明对照，不能把作者的构建/公理声明当作本卷已复现的结果。
- 形式化范围：`S43.Final.steiner_ratio_ge` / `S43K.Final.steiner_ratio_ge` 以 `LemmaLayer Real`（即 (H1)--(H3)）为假设；`certificate` 不含 (H1)--(H3) 几何假设（`lean/` 中仍依赖编译检查公理，`lean_kernel/` 中仅依赖三条标准公理）。论文第 2--5 节中被主定理用到的几何引理、Du--Hwang 框架、基础情形没有全部进入 Lean；第 6 节不参与主证明。**分裂表合法性（每一表项是论文意义下的分裂）与数值转写也不是 Lean 定理**：表作为数据嵌入，Lean 只作解析、`mono`、`size`、骨架等程序检查。这不是“全篇论文无条件形式化”。
- 作者 `lean/evidence/axioms.txt` 的 `#print axioms` 输出列出：`steiner_ratio_ge` 依赖 496 条 `native_decide` 公理 + 3 条标准公理；`certificate` 依赖 494 条 + 3 条标准公理。源码中的 524 处 `native_decide` 是出现次数，不是最终公理条数。该文件为作者运行输出，本卷未复现。

## 5. 已知原文问题与存疑（译本照源，不强改）

### 第 1 章（Du--Hwang）
- 第 11 个引理前“每条边替换为两条六边形边，长度至多增加 √3/2 倍”按上下文应为 2/√3 倍；已加脚注。
- 原文 Lemma 2 只给结论未给证明；Lemma 5 证明中“By Lemma 4, A(m) is a convex region”按数学应为 Lemma 3；Lemma 5 中 `M(t*;x) ⊆ M(t*;y)` 与 `l(m(t*;y)) < L_{t*}(x)` 的搭配按原文照译。以上均见第 2 章与第 4 章的讨论。
- 原刊多处排版/OCR 误识（下标 s、`√3/2`→032）已按页面图像恢复。

### 第 2 章（Ivanov--Tuzhilin）
- “the characteristic area of the larger one contains as the characteristic area of the smaller one, so as the characteristic area of the initial non-full Steiner tree”语法含混；按上下文与图 2 译为“较大分量的特征面积既包含较小分量的特征面积，也包含初始非满 Steiner 树的特征面积”。

### 第 3 章（Ke 等）
- 下界序列在不同节写作 0.57/0.74 与 0.577/0.743；照源保留。
- 附录 D 步骤 6 证明中 `|AM|` 疑为 `|AE|`；“sublevel set”在条件为 \(\ge\) 时疑应为 superlevel set；均照源。
- “Simpson Point Angles”暂译“Simpson 点角”；表 3.1 第 4 步 \(DQ\)-\(RA\) 与 step3 的 \(RA\)-\(DQ\) 均照源保留。
- 附录 B 中 \(\epsilon=e^{-\pi i/3}\) 被称为 120° 右转，与几何内角/方向转角的对应存疑；多余右括号、“informmal”“we employs”等小疵照源译。
- 算法行号引用已按本卷 algorithm+algorithmic 的实际行号改为第 10、11、16--21 行（源文 7、8、10--13 行）。
- 附录 G 提示词按原文照录（英文），标题与说明译中文；注释中的旧版提示词未抄。

### 第 4 章（Tomar）
- §5.3 核查条目 1 中“which for a splitting without edges at F is the hypothesis of Lemma lem:ext”与引理 `lem:ext` 实际陈述对应不明；照源。
- §1 “at the configurations near a configuration w_* with f slightly larger than d”语义略含混；照源译。
- 引理名：trap principle→“捕获原理”，removal exchange→“移除交换”。

### 第 5 章（Zeng）
- 摘要作 “finite set”，定理 1.1 作 “finite nonempty set”；照源。
- 引言中 “the two functions” 在后文才定义；照源。
- 引理 1.4 证明中 “first two assertions and local convexity...” 与前文断言的对应略含混；照源。
- 引理 1.12 证明中 “It has no local extremum in the interior” 的 it 指垂直坐标，按此理解译。
- 原文自述由 ChatGPT 发现、hexagon 标注“no parts understood by a human”，属未评审预印本；译文不作学术背书。
