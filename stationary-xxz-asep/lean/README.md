# Lean 4 Verification Archive — `stationary-xxz-asep`

- **Audit level**: Lean 4.19.0 audit (Rounds 28–63; explicit KPZ interfaces)（`Round 28–63 核心桥接（余外部 KPZ 接口）`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `55` `.lean` source file(s) · `442` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 audit (55 modules: Rounds 28–63) verifies pulse-schedule variance bounds, finite-ring ASEP current-variance symmetry, labeled-drive coupling to nextTerm, conditional Eq. (16) summability, even-order derivative transfer, and height-increment scaling. External KPZ increment law (slopeInput μ) and long-time sector comparison (finiteInput) remain explicit interfaces.

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：Round 28–63 共 55 份 .lean 源码：已将带标签驱动接回 nextTerm、证式(16)条件界/逐站点可和性、正偶阶导数传递与高度增量缩放（R62+R63 累计 30 新模块 / 179/179 三公理）；余外部 KPZ 增量律 slopeInput μ 与长时扇区比较 finiteInput 接口。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `55` verified `.lean` source file(s) (`round28/PulseScheduleVariance.lean`, `round28/PulseVarianceGap.lean`, `round29/PulseSmoothingLimit.lean`, `round30/PulseContinuousBridge.lean`, `round31/IdealAsepVariance.lean`, `round32/AsepDiffusiveScaling.lean`, `round33/KpzVarianceScaling.lean`, `round34/KpzScaleIntegration.lean`, ...)
