# Lean 4 Verification Archive — `typical-bell-states`

- **Audit level**: Lean 4.19.0 audit flagged end-to-end extraction gap (no math counterexample)（`检出端到端形式化 GAP（无主稿反例）`）
- **Lean grade**: `gap_flagged`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `5` `.lean` source file(s) · `26` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/077-typical-bell-states](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/077-typical-bell-states)

## Checked Scope and Limits

Phase 1 #077 Round 1 Lean 4.19.0 audit (5 new modules, zero sorry, standard axioms only) repairs a legacy fidelity-lemma normalization mismatch (preserving constant 5000) and proves full-vertex union and Δ/630 statistical bounds, while flagging an end-to-end formalization gap: local extraction channels and full error bounds are not yet derived from raw arbitrary finite-dimensional device POVMs. No mathematical counterexample to the main theorem was found.

> 中文核验口径（源自研究仓库 `pi-lean-audit-20261230`）：Phase 1 #077 R1 共 5 新 .lean 模块：已修旧保真度引理归一化错接（保常数 5000），证全顶点并界与 Δ/630/带标签均值统计界；检出实质 Lean 形式化 GAP——未从任意有限维设备原始 POVM 构造局域提取通道并推出全部误差界；无主稿反例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `5` verified `.lean` source file(s) (`round1/Device.lean`, `round1/History.lean`, `round1/Radial.lean`, `round1/Rounding.lean`, `round1/Sectors.lean`)
