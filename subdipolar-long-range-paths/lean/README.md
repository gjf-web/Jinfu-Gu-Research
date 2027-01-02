# Lean 4 Verification Archive — `subdipolar-long-range-paths`

- **Audit level**: Lean 4.19.0 verified with explicit continuous-analysis interfaces (R1+R2, 47 modules / 305 theorems)（`逻辑无误、仅剩标准分析接口（R1+R2，47 模块 / 305 定理）`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `47` `.lean` source file(s) · `305` theorem/lemma declaration(s)
- **Synced date**: `2027-01-02`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/problems/QPHYS27-006/formalization/subdipolar-long-range-paths`

## Checked Scope and Limits

Lean 4.19.0 audit (47 modules, 305 named theorems, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) proves all discrete/combinatorial/algebraic cores across arbitrary fixed dimension D ≥ 2: self-contained Shannon-entropy Loomis–Whitney box isoperimetry (constant 1/3), automatic Cover generation from open boxes and periodic tori (incl. period-2 wrap), two-color and block sums, automatic Packet generation from raw rooted trees with exact displacement recovery, maximal 1/2-net packing (Besicovitch), Walsh purity and spectral-theorem marginalization, corner-cube remote constructions (α = D), sharp phase boundary α_phase(D) = max{D,(D+3)/2}, and algebraic assembly of all three main theorems. Continuous Lieb–Robinson/Gevrey/parallel-transport/Schatten-interpolation inputs are isolated cleanly in explicit structure AnalyticInputs parameters (no global axioms). Zero counterexamples found across main.tex (79 falsification checks PASS).

> 中文核验口径（源自研究仓库 `research/problems/QPHYS27-006/formalization/subdipolar-long-range-paths`）：47 份 .lean 源码、305 条命名定理、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：对任意固定维数 D ≥ 2 彻底闭合 Shannon 熵 Loomis–Whitney（常数 1/3）、原始开盒/周期环面自动 Cover、双色/块求和、原始树改接自动 Packet、Besicovitch 极大 1/2 网、Walsh 纯度与谱定理边缘化、α=D 角块构造、精确相界 α_phase(D)=max{D,(D+3)/2} 与三条主定理拼装；仅余透明 structure AnalyticInputs 连续算子分析接口（零全局 axiom，全文零反例，L1116 已于 2027-01-03 明确注明反例区间 2<α≤5/2）。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `47` verified `.lean` source file(s) (`Absolute.lean`, `Assembly.lean`, `Atlas.lean`, `Audit.lean`, `Band.lean`, `Berry.lean`, `Blocks.lean`, `Box.lean`, ...)
