# Lean 4 Verification Archive — `deterministic-gibbs-sweeps`

- **Audit level**: Lean 4.19.0 core formalization base (R1+R2, 40 modules / 214 theorems, lem:small/smooth/spectator pole closed)（`Lean 4.19.0 实质核心底座（R1+R2，40 模块 / 214 定理，lem:small/smooth/混态极点闭合）`）
- **Lean grade**: `synced_lean_base`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `40` `.lean` source file(s) · `214` theorem/lemma declaration(s)
- **Synced date**: `2027-01-03`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/logs/research-decisions/2027-01/codex-lean-audit/deterministic-gibbs-sweeps`

## Checked Scope and Limits

Lean 4.19.0 audit (40 modules, 214 unique theorems incl. 156 new in R2, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) unconditionally closes lem:small (Small.small_closed), repaired lem:smooth with explicit A > 0 (Smooth.smooth_closed), the mixed-state spectator pole of thm:pole (Pole.spectator_pole, including KMS symmetry, non-GNS, stationarity, full-rank NPT, positive loss, and limit 3/(8k), reducing the rest of thm:pole via pole_iff_bounds to ComparisonBounds), Part 1 and multi-round iteration of prop:transfer (KMSSweep.kms_sweep, KMSRounds.multi), and the dimension-uniform near-field purity window of lem:pure (PureFlow.purity_flow, PureWindow.uniform_window), plus AlphaBridge.alpha_instances for cor:alpha. Note: L472 of main.tex omits writing the standard positivity convention A > 0 (both invocations in the paper use A > 0); zero counterexamples found to any main theorem (38/38 mutants PASS).

> 中文核验口径（源自研究仓库 `research/logs/research-decisions/2027-01/codex-lean-audit/deterministic-gibbs-sweeps`）：40 份 .lean 源码、214 条唯一声明（R2 新增 156 条）、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：无条件闭合 lem:small（small_closed）、修订版 lem:smooth（A>0，smooth_closed）、thm:pole 四维混态极点（spectator_pole，含满秩 NPT、正损失与极限 3/(8k)，剩余等价于 ComparisonBounds）、prop:transfer 第一项与多轮迭代（kms_sweep/multi）及 lem:pure 维数一致近场纯度窗口；另接通 cor:alpha 的 alpha_instances。注：L472 建议显式补注惯例前提 A>0（正文两处调用均为正）；主定理零反例（38/38 变异全过）。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `40` verified `.lean` source file(s) (`AlphaBridge.lean`, `Audit.lean`, `DarkEvent.lean`, `Defs.lean`, `Delay.lean`, `EnergyWidth.lean`, `EntropyCore.lean`, `FlowBridge.lean`, ...)
