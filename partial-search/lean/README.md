# Lean 4 Verification Archive — `partial-search`

- **Audit level**: Core theorems checked in Lean 4.19.0（`主稿核心已核`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `9` `.lean` source file(s) · `17` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 core-theorem audit (9 module(s), 17 checked declarations) verifies the main core statements listed in MANIFEST.json. Exact scope and remaining boundaries (original audit note): 主稿定理 1 的固定 K 及迭代极限、定理 2 的两级有限下界（含 b=1）。增补联合极限及第 3 页标度律均已核。普通与扩张硬预算分别取最小值，阈值对 0≤δ≤δ₀<1 一致。未主张有限整数最优或 δ₀→1 的一致性。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：主稿定理 1 的固定 K 及迭代极限、定理 2 的两级有限下界（含 b=1）。增补联合极限及第 3 页标度律均已核。普通与扩张硬预算分别取最小值，阈值对 0≤δ≤δ₀<1 一致。未主张有限整数最优或 δ₀→1 的一致性。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `9` verified `.lean` source file(s) (`checks/CoherentCore.lean`, `checks/GlobalClockCore.lean`, `checks/JointLowerCore.lean`, `checks/JointUpperCore.lean`, `checks/LastArcCore.lean`, `checks/PA11Core.lean`, `checks/RotationCore.lean`, `checks/ScalingCore.lean`, ...)
