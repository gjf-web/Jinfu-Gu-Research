# Lean 4 Verification Archive — `stationary-xxz-asep`

- **Audit level**: Partial Lean 4.19.0 audit (Round 28–59 bridges)（`Round 28–59 核心桥接`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `25` `.lean` source file(s)
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 audit (25 modules from Rounds 28–59) checks smoothed pulse-schedule variance bounds, smoothing-parameter removal, finite-ring ASEP current-variance time-reversal symmetry, and dimensionless diffusive/KPZ scaling bridges. Full physical derivation and external review remain analytic.

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：Round 28–59 Lean 4.19.0 零 sorry 核心桥接模块（共 25 份 `.lean` 源码）。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `25` verified `.lean` source file(s) (`round28/PulseScheduleVariance.lean`, `round28/PulseVarianceGap.lean`, `round29/PulseSmoothingLimit.lean`, `round30/PulseContinuousBridge.lean`, `round31/IdealAsepVariance.lean`, `round32/AsepDiffusiveScaling.lean`, `round33/KpzVarianceScaling.lean`, `round34/KpzScaleIntegration.lean`, ...)
