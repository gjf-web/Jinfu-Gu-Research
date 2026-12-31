# Lean 4 Verification Archive — `depolarizing-gain`

- **Audit level**: Lean 4.19.0 verified with explicit analytic interfaces (preserves Slots.lean)（`逻辑无误、余标准分析接口（保留原 Slots.lean）`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `6` `.lean` source file(s) · `18` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/087-depolarizing-gain](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/087-depolarizing-gain)

## Checked Scope and Limits

Phase 1 #087 Round 1 Lean 4.19.0 audit (6 new modules, zero sorry, standard axioms only) is added alongside the existing Slots.lean and checks.zip artifacts (both preserved untouched). Eqs. (32)–(35), reflection bounds, and uniform limit steps verify cleanly with no mathematical gap requiring revision or withdrawal; remaining continuum/channel-instance interfaces stay analytic.

> 中文核验口径（源自研究仓库 `showcase-native+pi-lean-audit-20261230`）：在保留原有 Slots.lean 与 checks.zip 的基础上增补 Phase 1 #087 R1 审计包（6 新模块 / 18/18 三公理）：式 (32)–(35)、反射界与一致极限复算通过，无须修撤的数学缺口；余标准分析接口。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `6` verified `.lean` source file(s) (`round1/Assignments.lean`, `round1/EntropyStep.lean`, `round1/Insertion.lean`, `round1/Readout.lean`, `round1/ReflectionEnergy.lean`, `round1/Scales.lean`)
