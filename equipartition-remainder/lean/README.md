# Lean 4 Verification Archive — `equipartition-remainder`

- **Audit level**: Lean 4.19.0 verified (explicit analytic interfaces)（`逻辑无误、仅剩集合公理至实直线接口`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `10` `.lean` source file(s) · `53` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/027-equipartition-remainder](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/027-equipartition-remainder)

## Checked Scope and Limits

Lean 4.19.0 audit (10 modules: base Association.lean plus Phase 1 #027 Round 1) verifies full-scale normalization, minimax swap, both filter estimates, and the common-test construction with no substantive error found in Theorem 1. Remaining steps from raw set axioms to continuum real-line analysis stay explicitly isolated.

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230+pi-lean-audit-20261230`）：共 10 份 .lean 源码（原 Association.lean + #027 R1 9 模块 / 50/50 三公理）：核验全尺度归一化、极小极大交换、两种滤波估计与共同检验构造，未发现定理 1 实质错误；余标准分析接口。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `10` verified `.lean` source file(s) (`core-20261228/Association.lean`, `pi-audit-round1/Fejer.lean`, `pi-audit-round1/Filters.lean`, `pi-audit-round1/Lower.lean`, `pi-audit-round1/RateBridges.lean`, `pi-audit-round1/Reduction.lean`, `pi-audit-round1/Remainder.lean`, `pi-audit-round1/Scale.lean`, ...)
