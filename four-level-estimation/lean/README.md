# Lean 4 Verification Archive — `four-level-estimation`

- **Audit level**: Original Theorem 1 closed; integrated v11 keeps explicit interfaces（`原四能级主定理闭合；合并版 v11 余显式接口`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `30` `.lean` source file(s) · `165` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/025-four-level-estimation](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/025-four-level-estimation)

## Checked Scope and Limits

Lean 4.19.0 audit (30 modules: base Advantage.lean and Fisher.lean plus Phase 1 #025 Round 1) unconditionally closes the original four-level paper Theorem 1 (Four.counterexample: CNH/CH > 156000/30301 > 5, zero extra hypotheses). For the displayed integrated Revision 11 qutrit sections, contact/cone/order-21 reductions are checked relative to explicit physicalVIII and analytic singular-boundary/global-extremum interfaces. Exact closed-form numerical NH optimum remains open.

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230+pi-lean-audit-20261230`）：共 30 份 .lean 源码（原 2 基础模块 + #025 R1 28 模块）：原四能级主稿 Theorem 1 （Four.counterexample，CNH/CH > 156000/30301 > 5）无条件闭合；展示页合并版 v11 三能级部分核验至显式 physicalVIII 与奇异边界/全局极值接口。数值精确最优 NH 解未在本轮闭合。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `30` verified `.lean` source file(s) (`core-20261228/Advantage.lean`, `core-20261228/Fisher.lean`, `pi-audit-round1/QAlternative.lean`, `pi-audit-round1/QContact.lean`, `pi-audit-round1/QCost.lean`, `pi-audit-round1/QDual.lean`, `pi-audit-round1/QGradient.lean`, `pi-audit-round1/QHull.lean`, ...)
