# Lean 4 Verification Archive — `repeater-multiplexing`

- **Audit level**: Core theorems checked in Lean 4.19.0（`主稿核心已核`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `2` `.lean` source file(s) · `19` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 core-theorem audit (2 module(s), 19 checked declarations) verifies the main core statements listed in MANIFEST.json. Exact scope and remaining boundaries (original audit note): 定理 1 的四芯片长期收益差 106/5145。定理 2 的有限截距充要判据，覆盖任意正偶数芯片及依赖动作和成功计数历史的随机策略。未单独形式化半代数区域推论。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：定理 1 的四芯片长期收益差 106/5145。定理 2 的有限截距充要判据，覆盖任意正偶数芯片及依赖动作和成功计数历史的随机策略。未单独形式化半代数区域推论。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `2` verified `.lean` source file(s) (`proofs/DynMux.lean`, `proofs/FIFO.lean`)
