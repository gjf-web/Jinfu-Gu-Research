# Lean 4 Verification Archive — `ppt-catalysis`

- **Audit level**: End-to-end closed T1+T2 Lean 4.19.0 audit（`T1+T2 端到端零假设闭合`）
- **Lean grade**: `end_to_end_closed`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `31` `.lean` source file(s) · `225` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/024-ppt-catalysis](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/024-ppt-catalysis)

## Checked Scope and Limits

Lean 4.19.0 audit (31 modules: base Restart.lean plus Phase 1 #024 Rounds 1–2) closes both main theorems T1 and T2 unconditionally without extra hypotheses (including theoremOne_unconditional via Route A complex-phase barrier showing ordinary ρ ≤ 0.562), zero sorry, and standard axioms only.

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230+pi-lean-audit-20261230`）：共 31 份 .lean 源码（原 Restart.lean + #024 R1–R2 30 模块）：T1 与 T2 双双零假设端到端闭合（含 theoremOne_unconditional 复相位屏障证 ordinary rho ≤ 0.562），零 sorry / 三公理。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `31` verified `.lean` source file(s) (`core-20261228/Restart.lean`, `pi-audit-round1/PCAmplify.lean`, `pi-audit-round1/PCBell.lean`, `pi-audit-round1/PCBlocking.lean`, `pi-audit-round1/PCBooster.lean`, `pi-audit-round1/PCChannel.lean`, `pi-audit-round1/PCConclusion.lean`, `pi-audit-round1/PCCover.lean`, ...)
