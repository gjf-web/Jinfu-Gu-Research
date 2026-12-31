# Lean 4 Verification Archive — `spectral-entangling-rates`

- **Audit level**: End-to-end closed Theorem 1 (Lean 4.19.0)（`Theorem 1 端到端无条件闭合`）
- **Lean grade**: `end_to_end_closed`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `9` `.lean` source file(s) · `55` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/043-spectral-entangling-rates](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/043-spectral-entangling-rates)

## Checked Scope and Limits

Phase 1 #043 Round 1 Lean 4.19.0 audit (9 modules, 118/118 standard axioms, zero sorry) closes the locked 4-page manuscript Theorem 1 (SIE.theorem_one) for α > 1/2, arbitrary finite ancilla dimension, zero/degenerate spectra, local terms, and two-qubit ancilla-free equality with no extra analytic interfaces. Does not cover α = 1/2 or later unaudited addenda.

> 中文核验口径（源自研究仓库 `pi-lean-audit-20261230`）：Phase 1 #043 R1 共 9 份 .lean 源码（118/118 三公理）：锁定 4 页稿 Theorem 1（SIE.theorem_one），覆盖 α>1/2、任意有限辅助维数、零/重谱、局域项与两比特无辅助取等，无额外分析接口；不覆盖 α=1/2。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `9` verified `.lean` source file(s) (`round1/Attainment.lean`, `round1/Bounds.lean`, `round1/Comparison.lean`, `round1/Continuity.lean`, `round1/Dilation.lean`, `round1/Hamiltonian.lean`, `round1/Moments.lean`, `round1/Spectral.lean`, ...)
