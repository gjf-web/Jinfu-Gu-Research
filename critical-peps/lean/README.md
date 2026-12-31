# Lean 4 Verification Archive — `critical-peps`

- **Audit level**: End-to-end closed Lean 4.19.0 audit (Round 1–61)（`端到端闭合（Round 1–61）`）
- **Lean grade**: `end_to_end_closed`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `185` `.lean` source file(s) · `949` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 audit (185 modules: StripRouting plus Rounds 28–61) closes §4.1 StripCost.Round61.critical_peps_section_4_1 with zero extra hypotheses, zero sorry, and standard axioms only, alongside unconditional torus rate, sharp √L lower bounds, and §4.2 moment compression.

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：基础库增补局部（StripRouting）+ Round 28–61 共 185 份 .lean 源码：StripCost.Round61.critical_peps_section_4_1 零新增假设闭合（367/367 .olean，800/800 三公理），覆盖无条件环面速率、锐 √L 下界、§4.2 Moment 压缩链与 §4.1 完整闭合。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `185` verified `.lean` source file(s) (`core-20261228/StripRouting.lean`, `round28/ClockTail.lean`, `round28/GlobalCrossBound.lean`, `round29/GlobalChernoffPEPS.lean`, `round29/SharpFixedLower.lean`, `round30/SharpTorusThreshold.lean`, `round31/CriticalPepsMain.lean`, `round32/PepsBranchAreaLaw.lean`, ...)
