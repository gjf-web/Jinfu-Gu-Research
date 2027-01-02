# Lean 4 Verification Archive — `premodular-mixed-topological-order`

- **Audit level**: Lean 4.19.0 core formalization base (R1–R4, 85 modules / 751 audited declarations incl. 483 named proofs)（`Lean 4.19.0 实质核心底座（R1–R4，85 模块 / 751 审计声明，含 483 具名证明）`）
- **Lean grade**: `synced_lean_base`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `85` `.lean` source file(s) · `751` theorem/lemma declaration(s)
- **Synced date**: `2027-01-03`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/logs/research-decisions/2027-01/codex-lean-audit/premodular-mixed-topological-order`

## Checked Scope and Limits

Lean 4.19.0 audit (R1–R4, 85 modules, 751 audited declarations including 483 named proofs and 268 audited definitions/abbreviations, +156 new proofs in R4, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) proves arbitrary-length fusion-path bath commutativity and exact reset (RegularBath.regularBath, up to the standard spherical LoopTrace interface, plus weightedCharts and bathAllTrees using bathFromCharts), advances lem:detect (foldedSimple, reversedLocal, detectMonoidal), lem:sew (enlargedCorner, seamColumn, seamLabels, seamReplacement), thm:bell (onlyBell, planeBell, bellEntropy for all finite regions, bellCMI, segmentBudget), and limitByCompletion. Zero counterexamples found to any main theorem or eq. (21) (183/183 verification checks PASS). Minor clarity note: L943 restricts diam(A); scheduledRange explicitly states diam(A ∪ B) ≤ K l. Remaining paper-specific formalization gaps (incl. physical path registration, folded-product construction, and classical Markov shielding) are listed in coverage.md.

> 中文核验口径（源自研究仓库 `research/logs/research-decisions/2027-01/codex-lean-audit/premodular-mixed-topological-order`）：85 份 .lean 源码、751 条审计声明（483 条具名证明 + 268 条定义/缩写，R4 新增 156 条证明）、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：regularBath 闭合任意长度融合路径的热浴交换与精确重置（仅留 LoopTrace 标准球面迹接口，并接通 weightedCharts 与 bathAllTrees）；推进 lem:detect（反向编织判据、单侧简单性与维数特征）、lem:sew（从 Kraus 投影像导出共同切口标量并接入 replaceFromRanks）、thm:bell（全平面态有限区谱熵、正宽边界消去与方形出口计数）及 limitByCompletion。未发现推翻主定理或式 (21) 的数学反例（183/183 检查全过）。文字澄清建议：L943 显式注明 diam(A∪B) ≤ K l；剩余专属形式化缺口（物理路径登记、折叠积构造、经典屏蔽上界等）见 coverage.md。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `85` verified `.lean` source file(s) (`Algebra.lean`, `Annulus.lean`, `AssociatorBridge.lean`, `Audit.lean`, `Bath.lean`, `BellCuts.lean`, `BellEdge.lean`, `BellEntropy.lean`, ...)
