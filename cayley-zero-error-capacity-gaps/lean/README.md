# Lean 4 Verification Archive — `cayley-zero-error-capacity-gaps`

- **Audit level**: Lean 4.19.0 core formalization base (R1+R2, 50 modules / 435 declarations, 9/13 locked claims closed, 0 counterexamples)（`Lean 4.19.0 实质核心底座（R1+R2，50 模块 / 435 声明，9/13 闭合、零反例）`）
- **Lean grade**: `synced_lean_base`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `50` `.lean` source file(s) · `435` theorem/lemma declaration(s)
- **Synced date**: `2027-01-02`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/logs/research-decisions/2027-01/codex-lean-audit/cayley-zero-error-capacity-gaps`

## Checked Scope and Limits

Lean 4.19.0 audit (50 modules, 435 declarations, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) unconditionally closes 9/13 locked claims: truncation, Gram bounds, deficit (47713), tensor separation, orbit coordinates (maximumOne), interval capacity, projective measurement model, extension budgets, and rational interpolation envelope. The remaining 4 claims (Interpolation, Selection, Extensional, FiniteCoord) are reduced to effective enumerability / semi-decidability of finite real constraint systems and remain open computability-formalization gaps in coverage.md. Zero counterexamples found in main.tex (100 mutants rejected; L1186 'computable decoder' wording clarification applied 2027-01-03).

> 中文核验口径（源自研究仓库 `research/logs/research-decisions/2027-01/codex-lean-audit/cayley-zero-error-capacity-gaps`）：50 份 .lean 源码、435 条声明、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：无条件闭合 9/13 锁定命题（truncation/gram/deficit 常数 47713/tensor/coordinates 含 maximumOne/interval/projective/extension/envelope）；余 4 项（Interpolation、Selection、Extensional、FiniteCoord）均已归约至有限判定有效枚举与有限实约束系统半判定，属于可计算性形式化未完（见 coverage.md）。全文零反例（100 个变异全拒，L1186 已于 2027-01-03 补注 computable decoder）。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `50` verified `.lean` source file(s) (`Audit.lean`, `Budgets.lean`, `CoordinateProof.lean`, `Coordinates.lean`, `Cover.lean`, `CoverSearch.lean`, `Decoders.lean`, `Defects.lean`, ...)
