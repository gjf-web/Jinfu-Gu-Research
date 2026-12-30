# Lean 4 Verification Archive — `qutrit-determinism`

- **Audit level**: Core theorems checked in Lean 4.19.0（`主稿核心已核`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `1` `.lean` source file(s) · `25` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 core-theorem audit (1 module(s), 25 checked declarations) verifies the main core statements listed in MANIFEST.json. Exact scope and remaining boundaries (original audit note): 定理 1。固定串行次序，含未知输入参考、任意非零轴和归一化本征基、固定与独立变相位测量。存在逐前缀强确定性 Weyl 反馈树当且仅当每步未来修正交集非空，任取共同生成元即可。以图态重叠直接提升所需标签。未另证一般稳定子空间等式 (3) 或偏序扩展。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：定理 1。固定串行次序，含未知输入参考、任意非零轴和归一化本征基、固定与独立变相位测量。存在逐前缀强确定性 Weyl 反馈树当且仅当每步未来修正交集非空，任取共同生成元即可。以图态重叠直接提升所需标签。未另证一般稳定子空间等式 (3) 或偏序扩展。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `1` verified `.lean` source file(s) (`proofs/Measurement.lean`)
