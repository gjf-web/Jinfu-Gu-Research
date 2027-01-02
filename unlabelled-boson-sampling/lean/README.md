# Lean 4 Verification Archive — `unlabelled-boson-sampling`

- **Audit level**: Lean 4.19.0 core formalization base (patched R1+R2, 45 modules / 179 declarations, Theorem C & lem:turn closed, 0 counterexamples)（`Lean 4.19.0 实质核心底座（修补版 R1+R2，45 模块 / 179 声明，Theorem C & lem:turn 闭合、零反例）`）
- **Lean grade**: `synced_lean_base`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `45` `.lean` source file(s) · `179` theorem/lemma declaration(s)
- **Synced date**: `2027-01-03`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/problems/QAG27-007/formalization/unlabelled-boson-sampling`

## Checked Scope and Limits

Lean 4.19.0 audit of the 2027-01-03 patched edition (45 modules, 179 exported proofs incl. 71 new in R2, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) confirms the historical dimension omission is completely eliminated and unconditionally closes Theorem C (Lock.WidthT, both tails, both log intervals, padVectors and finiteReduction for arbitrary ambient spaces) and lem:turn (Lock.Turns). R2 additionally proves T6 reversible port encoding and normalizedProfile (retaining D^{-2D}), B4 phase orthogonality and bandEquivalence (Lock.B4 <-> Lock.Band), B-exact+ 2D interpolation, and C3 conditional assembly, with lem:gauss and HaarCornerLaw isolated as transparent INTERFACE structures. Remaining formalization gaps (full Wick-to-degree-profile summation, uniform B4 higher moments, DensityComparison, and Haar column estimates) are documented honestly in coverage.md; zero counterexamples found in the patched edition (458 checks PASS).

> 中文核验口径（源自研究仓库 `research/problems/QAG27-007/formalization/unlabelled-boson-sampling`）：2027-01-03 修补版 45 份 .lean 源码、179 条导出证明（R2 新增 71 条）、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：彻底消除历史维数缺口，无条件闭合 Theorem C（Lock.WidthT，含补维 padVectors 与一般内积空间有限化归约 finiteReduction）与 lem:turn（Lock.Turns）；R2 进一步闭合 T6 端口可逆编码与归一化上界 normalizedProfile（保留 D^{-2D}）、B4 相位正交与等价性 bandEquivalence、B-exact+ 二维插值及 C3 条件组装；lem:gauss 与 HaarCornerLaw 透明列为 INTERFACE。原始 Wick 到全体度数表求和、B4 统一高矩、DensityComparison 与 Haar 增量构造如实列于 coverage.md，修补版全文零反例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `45` verified `.lean` source file(s) (`Alternation.lean`, `Ambient.lean`, `Analysis.lean`, `Audit.lean`, `Beta.lean`, `Blocks.lean`, `Conditional.lean`, `Corner.lean`, ...)
