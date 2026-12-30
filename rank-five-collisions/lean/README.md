# Lean 4 Verification Archive — `rank-five-collisions`

- **Audit level**: Core theorems checked in Lean 4.19.0（`主稿核心已核`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `7` `.lean` source file(s) · `66` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 core-theorem audit (7 module(s), 66 checked declarations) verifies the main core statements listed in MANIFEST.json. Exact scope and remaining boundaries (original audit note): 定理 3.1、3.2、5.1 已在 Born 加权矩阵律上核验。秩五按排列取商恰有两个不相交的非平凡谱对，允许重谱。任意正秩已证有限计数、翻转充要条件、共同有限生成频率群与归一化倒数刚性。第 4 节具体公分母界未单独核验。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：定理 3.1、3.2、5.1 已在 Born 加权矩阵律上核验。秩五按排列取商恰有两个不相交的非平凡谱对，允许重谱。任意正秩已证有限计数、翻转充要条件、共同有限生成频率群与归一化倒数刚性。第 4 节具体公分母界未单独核验。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `7` verified `.lean` source file(s) (`checks/BornCore.lean`, `checks/ClassesCore.lean`, `checks/FiberCore.lean`, `checks/GeometryCore.lean`, `checks/RaysCore.lean`, `checks/RowsCore.lean`, `proofs/Flip.lean`)
