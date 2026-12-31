# Lean 4 Verification Archive — `quantum-code-distance`

- **Audit level**: End-to-end closed main theorem (Lean 4.19.0)（`主定理端到端无条件闭合`）
- **Lean grade**: `end_to_end_closed`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `12` `.lean` source file(s) · `72` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/065-quantum-code-distance](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/065-quantum-code-distance)

## Checked Scope and Limits

Phase 1 #065 Round 1 Lean 4.19.0 audit (12 modules, 80/80 standard axioms, zero sorry) closes the locked 7-page manuscript §§1–5 main theorem Shadow.Pulse.quantum_code_distance: for every sequence of binary quantum codes with K > 1 and n → ∞, limsup d/n < 0.316985, with no extra Saddle/Certificate/padding hypotheses. Does not cover §6 diagnostics, extensions, or optimality.

> 中文核验口径（源自研究仓库 `pi-lean-audit-20261230`）：Phase 1 #065 R1 共 12 份 .lean 源码（80/80 三公理）：锁定 7 页稿 §§1–5 主定理 Shadow.Pulse.quantum_code_distance，对任意 K>1、长度趋于无穷的二元量子码序列证 limsup d/n < 0.316985，无额外 Saddle/Certificate/补长假设；不覆盖 §6 诊断与扩展稿。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `12` verified `.lean` source file(s) (`round1/Center.lean`, `round1/Circle.lean`, `round1/Fixed.lean`, `round1/Jets.lean`, `round1/Mass.lean`, `round1/PadQubit.lean`, `round1/Pairing.lean`, `round1/Pulse.lean`, ...)
