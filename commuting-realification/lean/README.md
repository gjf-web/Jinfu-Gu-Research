# Lean 4 Verification Archive — `commuting-realification`

- **Audit level**: Quantum reduction closed in Lean 4.19.0 (classical tiling inputs explicit)（`量子归约闭合；保留 Berger/LayerJ 外部经典参数`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `34` `.lean` source file(s) · `195` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/126-commuting-realification](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/126-commuting-realification)

## Checked Scope and Limits

Phase 1 #126 Rounds 1–2 Lean 4.19.0 audit (34 modules, zero sorry, standard axioms only) closes the quantum reduction Final.machine (C = 12) and Final.transfer relative to explicit classical inputs (berger : Berger for planar domino undecidability and j : ℕ, hj : LayerJ j for a fixed aperiodic layer). Under the catalogue rule requiring zero external premises for end_to_end_closed, this record is conservatively graded analytic_interface; no mathematical defect was found.

> 中文核验口径（源自研究仓库 `pi-lean-audit-20261230`）：Phase 1 #126 R1–R2 共 34 份 .lean 源码（R2 19 新模块 / 149/149 三公理）：Final.machine 的量子归约在显式 berger : Berger 与 j : ℕ, hj : LayerJ j 参数下闭合；按零外部假设分级规约归入接口档（analytic_interface），无数学漏洞。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `34` verified `.lean` source file(s) (`round1/Descent.lean`, `round1/DigitPhase.lean`, `round1/Energy.lean`, `round1/Forest.lean`, `round1/LightCone.lean`, `round1/LogicalFrame.lean`, `round1/OrbitFourier.lean`, `round1/ParallelActions.lean`, ...)
