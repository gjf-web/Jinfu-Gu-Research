# Lean 4 Verification Archive — `purification-order`

- **Audit level**: Core theorems checked in Lean 4.19.0（`主稿核心已核`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `1` `.lean` source file(s) · `9` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 core-theorem audit (1 module(s), 9 checked declarations) verifies the main core statements listed in MANIFEST.json. Exact scope and remaining boundaries (original audit note): 静态 Werner 递归模型。从单边二叉树证明前移、资源保持、严格性、Bell 基半正定序、固定宽度最优值、两链路吞吐量分离与均匀衰减分类。以文中交换和纯化公式为模型定义。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：静态 Werner 递归模型。从单边二叉树证明前移、资源保持、严格性、Bell 基半正定序、固定宽度最优值、两链路吞吐量分离与均匀衰减分类。以文中交换和纯化公式为模型定义。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `1` verified `.lean` source file(s) (`proofs/Werner.lean`)
