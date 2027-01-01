# Lean 4 Verification Archive — `typical-bell-states`

- **Audit level**: Lean 4.19.0 audit concreted tensor space; (★) quantitative chain gap flagged (no math counterexample)（`检出 (★) 定量链形式化 GAP（空间具象化已完成，无数学反例）`）
- **Lean grade**: `gap_flagged`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `22` `.lean` source file(s) · `190` theorem/lemma declaration(s)
- **Synced date**: `2027-01-01`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/077-typical-bell-states](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/077-typical-bell-states)

## Checked Scope and Limits

Lean 4.19.0 audit (22 modules: Phase 1 #077 Rounds 1–2; R2 adds 17 modules, 288 declarations, 164 theorems, 0 sorry, standard axioms only, AUDIT_DIFF_ZERO_OK) concretizes dist, square, and score on a single finite-dimensional tensor space (Bell.witnessDistance, Bell.bestExtraction). The remaining end-to-end formalization gap is isolated to the (★) chain (gamma*L <= e, e+t rounding transfer, and |C| telescoping). No mathematical counterexample was found.

> 中文核验口径（源自研究仓库 `pi-lean-audit-20261230`）：共 22 份 .lean 源码（#077 R1–R2；R2 新增 17 模块 / 288 声明 / 164 定理 / 零 sorry / 三公理 / AUDIT_DIFF_ZERO_OK）：已将 dist / square / score 具象化到单一有限维张量空间（Bell.witnessDistance / Bell.bestExtraction）。仍隔离 (★) 定量误差链（γL ≤ e、e+t 舍入传递、|C| 望远镜求和）形式化 GAP，未检出数学反例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `22` verified `.lean` source file(s) (`round1/Device.lean`, `round1/History.lean`, `round1/Radial.lean`, `round1/Rounding.lean`, `round1/Sectors.lean`, `round2/Balance.lean`, `round2/Born.lean`, `round2/Distance.lean`, ...)
