# Lean 4 源代码说明（第 4 章，Tomar 2026）

本目录包含论文 `The Steiner ratio is at least 0.8564`（hexagon 2611.00379v2）的配套 Lean 4 仓库。

## 版本

- 仓库：`tejasvi/steiner-ratio-bound`
- 标签：`v4`（annotated tag，指向提交 `99f1d7369809171ee9d495ba15c58fa4e2d3cc59`）
- Lean：`leanprover/lean4:v4.35.0-rc3`
- Mathlib：`c55e6e786f49471c72fbddbec5415808896aec1e`（tag `v4.35.0-rc3`）
- 许可证：Apache-2.0
- 规模：605 个 `.lean` 文件，26,718 行（`lean/` 545 文件 10,806 行；`lean_kernel/` 60 文件 15,912 行）

## 两个证明

- `lean/`：编译检查版。四个族的证书数据由 `native_decide` 检查；`S43/Statements.lean` 中的两条主定理声明带占位 `sorry`，最终由 `S43Final.lean` 证明同类型定理。
- `lean_kernel/`：内核检查版。数据用 `decide +kernel` 检查，作者报告最终定理仅依赖 `propext`、`Classical.choice`、`Quot.sound`。

两条最终定理是 `S43.Final.certificate`（不含 (H1)--(H3) 几何假设）与 `S43.Final.steiner_ratio_ge`（以 `LemmaLayer Real`，即论文第 7 节的 (H1)--(H3) 为假设）。后者**不是**整篇论文的无条件形式化；分裂表的合法性、数值转写也没有作为 Lean 定理进入证明链（表作为数据嵌入，Lean 只做解析、mono、size、骨架等程序检查）。另据作者 `lean/evidence/axioms.txt`，`steiner_ratio_ge` 依赖 496 条 `native_decide` 公理 + 3 条标准公理，`certificate` 依赖 494 条 + 3 条标准公理；本卷未复现。

## 本交付的审计

本交付仅做静态审计与声明对照：

- 剥离注释和字符串后，`lean/`：2 个 `sorry`（声明文件占位）、0 `admit`、0 自定义 `axiom`、524 处 `native_decide`。
- `lean_kernel/`：2 个 `sorry`（模块化复制的声明文件）、0 `native_decide`。
- **未在本机运行 `lake build` 或 `lean4checker`**。完整证明需要约 94 GB（未压缩）证书数据，作者报告在两台各 384 线程 / 708 GiB 内存的机器上完成构建。
- 代码仓库中的 `README.md`、`lean/README.md`、`lean_kernel/README.md`、`CHECKS.md`、`lean/evidence/` 等包含作者给出的构建记录与公理输出；这些记录本交付未独立复现。

## 复核

按 `lean/README.md` 的说明：安装 elan；在 `lean/` 中运行 `lake exe cache get`；从 Zenodo 下载 `data_C1.tar.xz`--`data_C4.tar.xz` 并解压到 `data/C1`--`data/C4`；先构建试点 `S43Pilot.P80.Case`，再构建 `S43Final`。内核版按 `lean_kernel/README.md` 与 `assembly/README.md` 重建。

详细中文说明见随书 PDF 附录 A（`../Steiner比猜想-五篇文献全译.pdf` 第 103--110 页，按 PDF 页码略有偏移）。
