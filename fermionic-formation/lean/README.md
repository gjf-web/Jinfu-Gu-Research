# Lean 4 Verification Archive — `fermionic-formation`

- **Audit level**: Lean 4.19.0 core formalization base (R1+R2, 71 modules / 575 declarations, 0 counterexamples)（`Lean 4.19.0 实质核心底座（R1+R2，71 模块 / 575 声明，零反例）`）
- **Lean grade**: `synced_lean_base`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `71` `.lean` source file(s) · `575` theorem/lemma declaration(s)
- **Synced date**: `2027-01-02`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/logs/research-decisions/2027-01/codex-lean-audit/fermionic-formation`

## Checked Scope and Limits

Lean 4.19.0 audit (71 modules incl. all 36 inherited Dec 2026 base modules + 35 new modules across R1+R2, 575 unique declarations, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) proves arbitrary orthogonal frame support lifting (including det O = -1) in NormalFrame/Lift, all 4×17 = 68 positive polynomial coefficients inside Lean (cert_pos, cert_log, strict_differential), contact point uniqueness and equality direction classification (Rigidity, RoundTwo), dual-lattice relative entropy bounds (Lattices, LatticeLimit), moduli pairs, systematic character bounds, and factor-rate boundary assembly. Remaining formalization gaps (full Wick-to-determinant CAR instantiation, physical synthesis reserve construction, and unconditional optimal-curve existence) are documented honestly in coverage.md; zero counterexamples found in main.tex (41/41 checks / adversarial PASS).

> 中文核验口径（源自研究仓库 `research/logs/research-decisions/2027-01/codex-lean-audit/fermionic-formation`）：71 份 .lean 源码（原样继承全部 36 份 2026-12 底座 + R1/R2 新增 35 份）、575 条唯一声明、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：闭合任意正交标架支撑提升（含 det O=-1）、全部 4×17=68 项正多项式系数内核证明、接触点存在唯一性与等号方向分类、双格点相对熵界、模对比较、系统字符界与边界费率拼装；完整 CAR/Wick 实例化、保留窗物理构造与最优曲线无条件存在性如实列于 coverage.md，全文零反例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `71` verified `.lean` source file(s) (`Affinity.lean`, `Audit.lean`, `BellSupport.lean`, `Binomial.lean`, `Boundary.lean`, `Branch.lean`, `Canonical.lean`, `Car.lean`, ...)
