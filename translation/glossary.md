# 术语表（glossary）

本表为全卷统一译名。首次出现用「中文（English）」；此后只用中文。人名、定理名中的人名保留原文。若发现本表未收的关键术语，先在交稿报告中列出，不要自行造词。

## 1. Steiner 树与 Steiner 比

| English | 中文 | 说明 |
|---|---|---|
| Steiner minimal tree (SMT) | Steiner 最小树（SMT） | 连接给定点集的最短网络，允许添加 Steiner 点 |
| minimum spanning tree (MST) | 最小生成树（MST） | 顶点集为给定点集的生成树中长度最小者 |
| Steiner tree (ST) | Steiner 树 | 满足三类条件的树；可与 SMT 区分 |
| Steiner point | Steiner 点 | SMT 中不属于给定点集的顶点 |
| regular point | 正则点 | 属于给定点集的顶点；与 terminal 同义时按上下文统一 |
| terminal | 端点 | 给定点集中的点；亦译「终端」，本卷统一用「端点」 |
| full Steiner tree | 满 Steiner 树 | 恰有 n-2 个 Steiner 点的 Steiner 树 |
| full component | 满分量 | 边不相交的满 Steiner 子树 |
| full topology | 满拓扑 | 满 Steiner 树的拓扑 |
| Steiner topology | Steiner 拓扑 | 允许两个 Steiner 点重合的拓扑 |
| spanning tree | 生成树 | — |
| spanning tree topology | 生成树拓扑 | — |
| Steiner ratio | Steiner 比 | inf L_S(P)/L_m(P) |
| Gilbert–Pollak conjecture | Gilbert–Pollak 猜想 | 亦作 Gilbert–Pollak Steiner 比猜想 |
| Steiner ratio conjecture | Steiner 比猜想 | 与上同义 |
| equilateral triangle | 等边三角形 | — |
| triangular lattice | 三角形格 | 由等边三角形组成的格 |
| Steiner tree problem | Steiner 树问题 | — |
| geometric network design | 几何网络设计 | — |

## 2. 分裂与归纳框架

| English | 中文 | 说明 |
|---|---|---|
| splitting | 分裂 | 四元组 (V*, S-, S+, t*) |
| splitting function | 分裂函数 | F_tau(w, rho) |
| cost | 代价 | 分裂在 rho 处的代价 |
| cost bound | 代价界 | 对代价的显式上界 |
| critical value | 临界值 | 代价界关于 rho 的零点 |
| induction | 归纳 | 对 |V| 的归纳 |
| reduction | 归约 | — |
| local configuration | 局部构型 | 叶附近的局部结构 |
| parameter space | 参数空间 | W = [0,∞)^n |
| local parameter | 局部参数 | w = (b,c,d,s,e,f,...) |
| splitting table | 分裂表 | 正文中为 split table；与「分裂」一致 |
| lemma set | 引理集 | 编号 0–8 的一组几何界 |
| verification function | 验证函数 | 用于证书的函数 |
| verification set | 验证集 | F_ver |
| certificate | 证书 | 有限个箱与分裂/引理集的覆盖数据 |
| box | 箱 | 参数空间中的轴对齐矩形/长方体 |
| record | 记录 | 证书中的一个叶子 |
| family | 族 | 四类构型/参数域 |
| domain | 定义域 | — |
| orthant | 卦限 | 此处 [0,∞)^n |
| monotonicity | 单调性 | — |
| convexity | 凸性 | — |
| orthogonal convexity | 正交凸性 | 沿坐标轴方向为区间 |
| axis-parallel segment closure | 轴平行线段闭性 | 沿坐标轴的线段上条件封闭 |
| vertex | 顶点 | 箱的顶点；亦用于树的顶点 |
| maximum point | 最大点 | — |
| minimax | 极小极大 | 本文中为 max_w min_F |
| feasibility | 可行性 | — |
| oracle | 预言机 | 可行性判别程序 |
| splitting lemma | 分裂引理 | Du–Hwang 的分裂引理 |
| completion | 补全 | 树的补全 |

## 3. 隐藏端点与几何引理

| English | 中文 | 说明 |
|---|---|---|
| hidden terminal | 隐藏端点 | 局部构型之外的 E、F 等端点 |
| chain | 链 | Steiner 点构成的链 |
| exchange | 交换 | 边交换 |
| trapping | 捕获 | 点被围在多边形内 |
| trapped regular point | 被困正则点 | 落在多边形内的正则点 |
| trapped regular point lemma | 被困正则点引理 | — |
| turning number | 转折数 | 旋转数/转向数 |
| rotation number | 旋转数 | 与 turning number 视上下文 |
| 4-point Steiner tree | 四点 Steiner 树 | — |
| 4-point topology | 四点拓扑 | — |
| valid four-point Steiner tree lemma | 有效四点 Steiner 树引理 | 论文中 Valid 4-Point Steiner Tree Lemma |
| geometric lemma | 几何引理 | — |
| range | 取值范围 | 变量的范围 |
| chain length | 链长 | — |
| bottleneck | 瓶颈 | 瓶颈箱/瓶颈区域 |
| profile | 轮廓 | 如 cost profile，按上下文 |

## 4. 证明与计算

| English | 中文 | 说明 |
|---|---|---|
| certificate checking | 证书核查 | — |
| checker | 核查器 | 程序；与「检查器」择一，本卷统一「核查器」 |
| interval arithmetic | 区间算术 | — |
| ball arithmetic | 球算术 | Arb 的 ball arithmetic；保留「球算术」 |
| arbitrary precision | 任意精度 | — |
| rounding | 舍入 | 向外舍入 = outward rounding |
| dyadic rational | 二进有理数 | — |
| symbolic verification | 符号验证 | — |
| cylindrical algebraic decomposition (CAD) | 柱形代数分解（CAD） | — |
| reflected | 反射 | 反思/反馈过程用「反思」 |
| reflection | 反思 | 系统的 reflection process |
| reward | 奖励 | — |
| reward model | 奖励模型 | — |
| verification function | 验证函数 | — |
| verification procedure | 验证流程 | — |
| split enumeration | 分裂枚举 | — |
| algorithm | 算法 | — |
| runtime | 运行时间 | — |
| floating point | 浮点 | — |
| exact rational | 精确有理数 | — |
| kernel | 内核 | Lean 内核 |
| kernel-checked | 内核检验的 | — |
| compiled code | 编译代码 | native_decide 相关 |
| trusted base | 可信基 | — |
| axiom | 公理 | — |
| hypothesis | 假设 | — |
| controlled experiment | 对照实验 | — |
| ablation | 消融 | — |
| iteration | 迭代 | — |
| prompt | 提示词 | Experimental prompt |
| LLM agent | LLM 智能体 | — |
| large language model (LLM) | 大语言模型（LLM） | — |
| compiler | 编译器 | — |

## 5. 第 1、2 章的历史术语

| English | 中文 | 说明 |
|---|---|---|
| characteristic area | 特征面积 | Du–Hwang 的特征面积 |
| inner spanning tree | 内生成树 | 包含于特征区域内的生成树 |
| minimal inner spanning tree | 最小内生成树 | — |
| immersed polygon | 浸入多边形 | — |
| planar polygon | 平面多边形 | — |
| monotonicity of characteristic areas | 特征面积的单调性 | — |
| continuity | 连续性 | — |
| deformation | 形变 | — |
| boundary set | 边界点集 | — |
| non-full Steiner tree | 非满 Steiner 树 | — |
| full Steiner tree | 满 Steiner 树 | — |
| Steiner point of degree 2 | 2 度 Steiner 点 | — |
| topology | 拓扑 | — |
| minimax problem | 极小极大问题 | — |
| convex function | 凸函数 | — |
| maximum point | 最大点 | — |
| lattice of equilateral triangles | 等边三角形格 | — |
| seven/eight points | 七点/八点情形 | — |

## 6. 通用数学词

| English | 中文 | 说明 |
|---|---|---|
| infimum | 下确界 | — |
| supremum | 上确界 | — |
| inf | 下确界（inf） | 公式中保留 \inf |
| finite set | 有限集 | — |
| edge | 边 | — |
| vertex | 顶点 | — |
| degree | 度 | — |
| leaf | 叶 | — |
| tree | 树 | — |
| path | 路 | — |
| connected | 连通的 | — |
| component | 分量 | — |
| segment | 线段 | — |
| length | 长度 | — |
| Euclidean plane | 欧几里得平面 | — |
| network | 网络 | — |
| admissible | 容许的 | — |
| nonempty | 非空 | — |
| proper subset | 真子集 | — |
| disjoint | 不相交 | — |
| affine | 仿射 | — |
| monotone | 单调 | — |
| non-increasing | 非增 | — |
| non-decreasing | 非减 | — |
| lower/upper bound | 下界/上界 | — |
| tight | 紧的 | — |
| without loss of generality | 不失一般性 | — |
| by induction | 由归纳法 | — |
| base case | 基础情形 | — |
| induction step | 归纳步 | — |
| q.e.d. | 证毕 | 不写「QED」 |

## 7. 人名与专名（保留原文）

Gilbert, Pollak, Du, Hwang, Graham, Chung, Ivanov, Tuzhilin, Ke, Huang, Shu, He, Gai, Wang, Tomar, Zeng, Moore, Pollak, Rubinstein, Thomas, Wang, Wu, Zhong, Savva, Tao, Weiszfeld, Johansson, Mathlib, Lean 4, Arb, FLINT, Zenodo, Hexagon。

## 8. 统一写法

- 「Steiner」首字母大写，中文行文中写「Steiner 树」「Steiner 点」「Steiner 比」，不加「斯坦纳」。
- 「Gilbert–Pollak」用短横 en dash（--）；正文可写「Gilbert--Pollak 猜想」。
- 「Du–Hwang」同样保留 en dash。
- 引理、定理、命题、推论、定义、注、例的首字母中文；编号由 LaTeX 自动生成。
- 章节引用写「第~\ref{...}~节」「定理~\ref{...}」「附录~\ref{...}」。
- 英文缩写首次出现给全称：SMT（Steiner minimal tree）、MST（minimum spanning tree）、LLM（large language model）、CAD（cylindrical algebraic decomposition）。
- 数字范围、集合记号、公式不改；千分位逗号保持源文。