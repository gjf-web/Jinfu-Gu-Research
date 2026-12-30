# Lean 4 Verification Archive — `laughlin-torus-gap`

- **Audit level**: Core gap lower-bound step checked in Lean 4.19.0（`新增核心`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `1` `.lean` source file(s) · `1` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 core-bound audit (1 module(s), 1 checked declaration(s)) verifies the binomial-weight negative-tail bound (≤ 0.00424) yielding the > 3/50 gap margin. Exact scope and boundaries: 由二项式最大权重证明负尾可和且 ≤ 0.00424，扣除论文给出的固定损耗后余量 > 3/50。未证明更精确小数、矩阵证书及环面转移。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：由二项式最大权重证明负尾可和且 ≤ 0.00424，扣除论文给出的固定损耗后余量 > 3/50。未证明更精确小数、矩阵证书及环面转移。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `1` verified `.lean` source file(s) (`proofs/B14.lean`)
