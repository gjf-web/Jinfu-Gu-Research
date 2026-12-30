# Lean 4 Verification Archive — `scrooge-heredity`

- **Audit level**: Partial Lean 4.19.0 audit (main-text lemmas)（`原文局部`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `3` `.lean` source file(s) · `29` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Partial Lean 4.19.0 audit (3 module(s), 29 checked declarations) checks selected main-text lemmas while leaving remaining steps analytic. Exact scope and remaining gaps: 已核展示版定理 1.1 与 3.1。有限维 Haar 加权律等于相同协方差的高斯调整投影律，混合方向导数给出任意 m≥2 阶矩。可分复 Hilbert 空间的射线与球面两版遗传唯一性覆盖无限秩。第 2 节增长维数下信息与矩的分离尚未完整形式化。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：已核展示版定理 1.1 与 3.1。有限维 Haar 加权律等于相同协方差的高斯调整投影律，混合方向导数给出任意 m≥2 阶矩。可分复 Hilbert 空间的射线与球面两版遗传唯一性覆盖无限秩。第 2 节增长维数下信息与矩的分离尚未完整形式化。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `3` verified `.lean` source file(s) (`checks/AngularCore.lean`, `checks/F20-kernel.lean`, `checks/MP-P02.lean`)
