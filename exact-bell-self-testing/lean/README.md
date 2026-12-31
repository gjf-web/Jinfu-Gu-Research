# Lean 4 Verification Archive — `exact-bell-self-testing`

- **Audit level**: Lean 4.19.0 audit flagged end-to-end calibration gap (no math counterexample)（`检出端到端形式化 GAP（保留原 Compression.lean）`）
- **Lean grade**: `gap_flagged`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `12` `.lean` source file(s) · `39` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/079-exact-bell-self-testing](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/079-exact-bell-self-testing)

## Checked Scope and Limits

Phase 1 #079 Round 1 Lean 4.19.0 audit (12 new modules, zero sorry, standard axioms only) is added alongside the existing public Compression.lean artifact (preserved untouched). The audit flags a substantive Lean formalization gap: physical_decoder assumes remote isometries U and compatible calibrations as inputs rather than deriving them from the full Bell correlation table (an 8-point mixed-state counterexample shows tomography alone is insufficient). No paper-refuting counterexample was found.

> 中文核验口径（源自研究仓库 `showcase-native+pi-lean-audit-20261230`）：在保留原有公开 Compression.lean 的基础上增补 Phase 1 #079 R1 审计包（12 新模块 / 39/39 三公理）：检出实质 Lean 形式化 GAP——physical_decoder 仅在远端等距 U 与校准作前提时证末站等距，尚未从完整 Bell 表推出各站兼容校准；无主稿反例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `12` verified `.lean` source file(s) (`round1/BornColumns.lean`, `round1/CalibrationBoundary.lean`, `round1/CompressionAttack.lean`, `round1/FiniteFrame.lean`, `round1/FourCopies.lean`, `round1/FullAttack.lean`, `round1/LastSite.lean`, `round1/LocalDecoder.lean`, ...)
