# Lean 4 Verification Archive — `critical-peps`

- **Audit level**: Substantial Lean 4.19.0 audit (Round 1–59)（`增补局部 + Round 28–59 深度闭合`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `117` `.lean` source file(s) · `1` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 audit (117 modules: StripRouting plus Rounds 28–59) checks strip routing, unconditional torus rate and sharp √L lower bounds, §4.2 filled-sea moment compression and renyi_network, and §4.1 selector_identity and lattice_phase without extra premises. Full continuum/global closure beyond the checked interfaces remains analytic.

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：基础库增补局部（StripRouting）+ Round 28–59 持续深度闭合（共 117 份 `.lean` 源码）：覆盖无条件环面速率与锐 √L 下界、§4.2 Moment 压缩链与 renyi_network、以及 §4.1 selector_identity 与 lattice_phase；其余全局连续化步仍为解析证明。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `117` verified `.lean` source file(s) (`core-20261228/StripRouting.lean`, `round28/ClockTail.lean`, `round28/GlobalCrossBound.lean`, `round29/GlobalChernoffPEPS.lean`, `round29/SharpFixedLower.lean`, `round30/SharpTorusThreshold.lean`, `round31/CriticalPepsMain.lean`, `round32/PepsBranchAreaLaw.lean`, ...)
