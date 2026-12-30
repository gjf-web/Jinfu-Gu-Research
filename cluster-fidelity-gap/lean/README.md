# Lean 4 Verification Archive — `cluster-fidelity-gap`

- **Audit level**: Core theorems checked in Lean 4.19.0（`主稿核心已核`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `1` `.lean` source file(s) · `21` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 core-theorem audit (1 module(s), 21 checked declarations) verifies the main core statements listed in MANIFEST.json. Exact scope and remaining boundaries (original audit note): 以第 2 节引用的稳定子和为 Ω 的定义。已证权重、图基酉对角化、完整复谱、唯一顶态与单点 X 误差取等。定理 1 覆盖所有开边界 n≥1、M≥2 的 1/4≤ν≤1/2 及 L 阶方形 0≤1/2−ν≤2^(−⌊L/4⌋−3)。未重推外文献从测量协议到 Ω 的公式。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：以第 2 节引用的稳定子和为 Ω 的定义。已证权重、图基酉对角化、完整复谱、唯一顶态与单点 X 误差取等。定理 1 覆盖所有开边界 n≥1、M≥2 的 1/4≤ν≤1/2 及 L 阶方形 0≤1/2−ν≤2^(−⌊L/4⌋−3)。未重推外文献从测量协议到 Ω 的公式。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `1` verified `.lean` source file(s) (`proofs/Cluster.lean`)
