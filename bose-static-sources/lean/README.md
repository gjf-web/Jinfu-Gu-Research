# Lean 4 Verification Archive — `bose-static-sources`

- **Audit level**: Lean 4.19.0 verified with explicit analytic interfaces（`逻辑无误、仅剩标准分析接口`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `8` `.lean` source file(s) · `32` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/bose-static-sources](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/bose-static-sources)

## Checked Scope and Limits

Phase 1 bose-static-sources Round 1 Lean 4.19.0 audit (8 modules, 32/32 standard axioms, zero sorry) checks phasewise particle-number conservation on complementary cuts, matching 1/q! normalizations on both sides, and the soft-core prescription with the u₀N/2 term; remaining continuum analytic interfaces stay explicitly isolated.

> 中文核验口径（源自研究仓库 `pi-lean-audit-20261230`）：Phase 1 bose-static-sources R1 共 8 份 .lean 源码（32/32 三公理）：核验互补切割逐相位保粒子数、两侧归一化同为 1/q! 及软核配方补全 u₀N/2 后成立；余连续分析接口。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `8` verified `.lean` source file(s) (`round1/Bridges.lean`, `round1/Comparison.lean`, `round1/Counting.lean`, `round1/Cuts.lean`, `round1/Diagrams.lean`, `round1/FreeHeat.lean`, `round1/Orbits.lean`, `round1/Volume.lean`)
