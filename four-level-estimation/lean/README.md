# Lean 4 Verification Archive — `four-level-estimation`

- **Audit level**: Partial Lean 4.19.0 audit (supplementary lemmas)（`增补局部`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `2` `.lean` source file(s) · `4` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Partial Lean 4.19.0 audit (2 module(s), 4 checked declarations) checks selected supplementary or bridge lemmas; main theorems remain analytic. Exact scope and remaining gaps: 有限结果 Fisher 迹、谱宽及框架等局部步骤。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：有限结果 Fisher 迹、谱宽及框架等局部步骤。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `2` verified `.lean` source file(s) (`core-20261228/Advantage.lean`, `core-20261228/Fisher.lean`)
