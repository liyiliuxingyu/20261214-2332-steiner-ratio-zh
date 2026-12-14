# 翻译规范（STYLE）——所有译者必读

## 1. 总原则

- **逐句、完整、不省略**。源文的每一段、每一句、每一个数学陈述都必须译出；不得合并段落、跳过证明、删去“显然”或重复性说明。
- **数学内容逐字保留**。公式、符号、上下标、量词、编号、\label、\ref、\eqref、\cref、\cite 键一律照抄，不得改写、化简或“顺手修正”。中文只替换自然语言。
- **术语统一**。严格使用 glossary.md 中的译名；首次出现时写「中文（English）」，后续只用中文。人名、机构名、论文标题保留原文，首次可加中译。
- **学术书面语**。使用严谨、克制的现代汉语学术语体；避免“让我们”“这允许我们”“值得注意的是”“换句话说”等机翻腔与口头语；避免过度意译导致命题弱化或强化。
- **忠实优先于流畅**。原文有歧义、疑似笔误或表述不严时，照原文直译，并在交稿报告的“存疑”项列出；不要擅自修正、补证或加“译注”。全体译注由主编统一放在章首的「文献信息」中。
- **不添加原文没有的内容**。包括解释性括号、例子、文献补充、结论评价。除规定的「文献信息」外，不在正文中插入译者按语。

## 2. 文件与结构

- 只写任务指定的文件；不要修改 main.tex、STYLE.md、glossary.md、src/、figs/ 或他人的文件。
- 不要写 \chapter、\begin{document}、\end{document}、\usepackage、\newcommand、\newtheorem、\bibliographystyle、\bibliography。
- 不要自行给 \label 或 \cite 键加章节前缀；主编会统一加前缀并生成参考文献。
- 不要写参考文献表（\begin{thebibliography} 等）；主编统一处理。正文中的 \cite 键照源文保留。
- 源文的注释（% 开头）一律不译、不抄；只译会出现在 PDF 中的内容。
- 分隔标题用 \section、\subsection、\subsubsection；层级与源文保持一致（源文 \paragraph 可改为 \paragraph 或 \subsubsection*）。
- 定理/引理/证明等环境名保持英文（theorem, lemma, proposition, corollary, definition, remark, assumption, proof 等），中文由 main.tex 的样式输出；不要改成中文环境名。
- 每个定理、引理、命题、推论、定义、注、公式，只要源文有 \label，就必须保留同一个 \label；引用保持同一个键。
- 文件必须 UTF-8 编码，以换行结尾；不得截断在环境、公式或段落中间。

## 3. 章节与公式

- 行内公式保持 $...$ 或 \(...\)；行间公式保持 \[...\]、equation、align、gather、multline、cases 等环境，不要改成纯文本。
- 源文公式中的 \text{...}、\mathrm{...}、\operatorname{...} 内如为自然语言（如 \text{for all }），可译为中文（如 \text{对所有 }）；变量名、运算符、缩写不得翻译。
- 源文中的 \qedhere、\allowdisplaybreaks、\label、\tag 等排版命令按需保留；不得删除 \label。
- 引理/定理标题中的人名保留原文（如 “Du–Hwang 引理”可写为「Du–Hwang 引理」，不要写成“杜-黄引理”）。
- 源文的“Theorem 1.1”等文字引用，若用 \ref，改写为「定理~\ref{...}」；若为硬编码编号，保留编号并确保与译文编号一致（可改为 \ref，但需慎重）。

## 4. 图、表、算法

- 图：保留 figure 环境与 \includegraphics，路径使用本卷 figs/ 下文件名（见任务）。图题（\caption）译为中文；图内文字如为自然语言，可译；坐标、节点名、数学符号保留。源文的 \label 保留。
- 表：保留 tabular/tabularx/xltabular/longtable 结构与所有数值；表头、说明、caption 译为中文。数值、符号、单位、列对齐方式不得改变。
- 算法：保留 algorithm/algorithmic 环境、行号、控制流与数学；自然语言注释译成中文；关键字（if、for、while、return、Input、Output 等）可保留英文或改成中文，但同一文件内保持一致。不要改动算法逻辑。
- TikZ 图：只翻译节点中的自然语言文字与 caption；坐标、样式、颜色、数学不得改。
- 源文的自定义盒子（responsebox、simplealgobox、constructionbox、tcolorbox）可改写为标准环境：
  - 保留 tcolorbox 的，使用 main.tex 已定义的 responsebox/constructionbox/simplealgobox；若选项复杂，简化为 \begin{tcolorbox}[breakable, colback=gray!5, colframe=gray!60, title={...}]。
  - 也可改成 \begin{quote}\small ... \end{quote}，但不得丢失内容；同一文件内风格尽量一致。
- 源文的 \begin{comment} 内容不译。

## 5. 参考文献与引用

- 引用命令统一为 \cite{key}。若源文用 \citep{key}，改为 \cite{key}；若用 \citet{key}，改为「作者名~\cite{key}」或在句中写作者名后接 \cite{key}。
- 源文的 \cite[定理 3]{key} 这类可选参数保留。
- 不要改动 cite 键；不要新增 cite 键；不要自行编造文献。
- 参考文献表由主编统一生成；正文引用键须与源文一致。

## 6. 第 3 章（Ke 等，2601.22365）专项

- 源文为双栏 ICML 格式；译文按单栏排版，因此段落顺序必须严格保持；图、表、算法位置可随文调整。
- 源文中的 \citet、\citep 较多：按第 5 节转换。
- 源文的 tcolorbox 盒子很多，可用 main.tex 的 responsebox/constructionbox 或简化为 quote；不得漏掉盒子里的数学。
- 源文的 \paragraph 标题保留为 \paragraph{...}。
- 源文附录 G（提示词）是实验输入，具有可复现性要求：标题、说明与图注译成中文；提示词正文保留英文原文，放入 \begin{lstlisting} 或 responsebox，并在小节开头注明「以下提示词按原文照录，以免改变实验语义」。不要自行删改提示词内容。
- 源文中有大量 \clef、\Cref 等；若用 cleveref，务必不要改 label 键。建议直接用 \ref 并写中文名词，减少样式依赖。
- 源文第 3 章主文与附录 H（数学简化版）有重复结果，但 label 相同；按各自文件原样保留，主编会处理前缀与重复问题（本卷不同组之间如需唯一键，由主编统一改）。

## 7. 第 4 章（Tomar，2611.00379v2）专项

- 源文为 amsart，TikZ 图与 booktabs 表。保留全部 TikZ 代码（只译节点中文字与 caption）。
- 源文的 \lean{...} 命令已由 main.tex 定义为 \texttt{...}，保留。
- 源文的宏 \LS, \LM, \RHO, \NREC, \NOK, \NCOMBO, \CAPSTAR, \CAPONE, \NUNITS, \KRECS, \LEANVERSION, \MATHLIBCOMMIT, \NJOBS, \NSHARDS, \NAX, \AUDITTEXT 等已由 main.tex 定义，保留不要改。
- 源文的 appendix 环境（\appendix）不要写；主编已在 main.tex 设置全书附录。章内附录请写成 \section{...} 并保留 \label{app:lean}。
- 源文的「Data availability」等无编号节可改为 \section*{...}。

## 8. 第 5 章（Zeng，2612.01790v1）专项

- 源文为 article，TikZ 图 1 个；保留 TikZ，只译文字与 caption。
- 源文有 \begin{thebibliography}；不要抄，主编统一生成。正文 \cite 键保留。
- 源文定理环境的编号按 section；本卷按 chapter 统一编号，直接用 \ref 即可。
- 章首必须保留源文的重要元信息：本文为「Primarily AI-generated text / 无任何部分经人类理解核对」，且作者自述将整理后投 arXiv。该说明写入「文献信息」框（由主编统一撰写）；正文中照译作者声明。

## 9. 自检

每完成一个文件，运行：

    python3 tools/check.py <你的文件>

检查项：环境配对、\label 与 \ref 是否明显缺失、是否误写 \usepackage/\chapter、是否有 TODO/占位、是否有大段未译英文。英文检测为启发式，人名、术语首现、代码/提示词可豁免；若被误报请说明。交稿时在消息中报告：文件路径、行数、源文对应用、遗留问题、无法确定的译名/句子。

## 10. 禁止事项（再次强调）

- 不得删段落、删证明、删定理、删图注。
- 不得把“证明”写成“证毕”而省略过程。
- 不得把数学公式改写成文字叙述。
- 不得修正源文错误而不说明。
- 不得把尚未核实的 Lean 形式化范围写成“全篇已形式化”。