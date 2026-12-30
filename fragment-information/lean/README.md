# Lean 4 Verification Archive — `fragment-information`

- **Audit level**: Core theorems checked in Lean 4.19.0（`主稿核心已核`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `3` `.lean` source file(s) · `8` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 core-theorem audit (3 module(s), 8 checked declarations) verifies the main core statements listed in MANIFEST.json. Exact scope and remaining boundaries (original audit note): 固定基下归一化输入的无标签系综、二阶矩与行支撑判据。定理 1 两个精确平均式覆盖均匀置换与独立公平符号。二元仿射替代实现及第 3 节互信息推论未核。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：固定基下归一化输入的无标签系综、二阶矩与行支撑判据。定理 1 两个精确平均式覆盖均匀置换与独立公平符号。二元仿射替代实现及第 3 节互信息推论未核。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `3` verified `.lean` source file(s) (`checks/QI-P09.lean`, `checks/ReadoutCore.lean`, `proofs/Fragment.lean`)
