# Lean 4 Verification Archive — `shared-stabilizers`

- **Audit level**: Core theorems checked in Lean 4.19.0（`主稿核心已核`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `3` `.lean` source file(s) · `15` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 core-theorem audit (3 module(s), 15 checked declarations) verifies the main core statements listed in MANIFEST.json. Exact scope and remaining boundaries (original audit note): 任意固定极大对易 Pauli 联合本征基下由非零复振幅推出共同对易标签维数 ≥ c=(a−ν)₊ 和各分支符号，证明全部分支落在 2^c 个等维正交扇区的并中。由归一化振幅推出任意正整数阶 Haar 矩迹距离下界及二阶简式。推论 2 已从任意有限 Clifford 与单轴旋转序列推出。b≥a 时构造同一个稳定子态同时达到所有阶下界。第 3 节从三比特态和正交稳定子基推出四个等概率分支，无共同非平凡 Pauli，δ₂=1/6<1/3。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：任意固定极大对易 Pauli 联合本征基下由非零复振幅推出共同对易标签维数 ≥ c=(a−ν)₊ 和各分支符号，证明全部分支落在 2^c 个等维正交扇区的并中。由归一化振幅推出任意正整数阶 Haar 矩迹距离下界及二阶简式。推论 2 已从任意有限 Clifford 与单轴旋转序列推出。b≥a 时构造同一个稳定子态同时达到所有阶下界。第 3 节从三比特态和正交稳定子基推出四个等概率分支，无共同非平凡 Pauli，δ₂=1/6<1/3。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `3` verified `.lean` source file(s) (`checks/FlagCore.lean`, `checks/QC-P07.lean`, `checks/SharedCore.lean`)
