# Lean 4 Verification Archive — `cubic-expander-quantum-hitting`

- **Audit level**: Lean 4.19.0 core formalization base (R1+R2, 40 modules / 245 theorems, 8/16 locked claims closed, 0 counterexamples)（`Lean 4.19.0 实质核心底座（R1+R2，40 模块 / 245 定理，8/16 闭合、零反例）`）
- **Lean grade**: `synced_lean_base`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `40` `.lean` source file(s) · `245` theorem/lemma declaration(s)
- **Synced date**: `2027-01-02`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/problems/QOPT27-007/formalization/cubic-expander-quantum-hitting`

## Checked Scope and Limits

Lean 4.19.0 audit (40 modules, 245 exported theorems, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) unconditionally closes 8/16 locked claims: lem:isolate, prop:pst, lem:poly, lem:zero-freq (R1), plus lem:free (full integral quaternion prime-line peeling and indexed-word cancellation), lem:F, thm:vt, and lem:tree-measure (R2). The remaining 8 claims (thm:main, thm:naive, prop:E, thm:tree, thm:CL, thm:W, thm:bins, prop:comparison) remain open formalization gaps listed honestly in coverage.md; zero counterexamples found in main.tex (387 checks / 36 mutants PASS).

> 中文核验口径（源自研究仓库 `research/problems/QOPT27-007/formalization/cubic-expander-quantum-hitting`）：40 份 .lean 源码、245 条导出定理、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：无条件闭合 8/16 锁定命题（R1 复用 isolate/pst/poly/zero-freq；R2 新增闭合整四元数自由性 free、不动点检验 F、顶点传递装箱 vt 与树测度 tree-measure）；其余 8 项（main/naive/E/tree/CL/W/bins/comparison）如实列于 coverage.md 为形式化未完，全文零反例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `40` verified `.lean` source file(s) (`Action.lean`, `Alphabet.lean`, `Audit.lean`, `Balls.lean`, `Band.lean`, `Bank.lean`, `Classical.lean`, `Cosets.lean`, ...)
