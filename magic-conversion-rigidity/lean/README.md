# Lean 4 Verification Archive — `magic-conversion-rigidity`

- **Audit level**: Lean 4.19.0 core formalization base (R1+R2, 26 modules / 454 declarations, 6/15 locked claims closed, 0 counterexamples)（`Lean 4.19.0 实质核心底座（R1+R2，26 模块 / 454 声明，6/15 闭合、零反例）`）
- **Lean grade**: `synced_lean_base`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `26` `.lean` source file(s) · `454` theorem/lemma declaration(s)
- **Synced date**: `2027-01-02`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/problems/LIFT27-012/formalization/magic-conversion-rigidity`

## Checked Scope and Limits

Lean 4.19.0 audit (26 modules, 454 declarations, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) unconditionally closes 6 of 15 locked core claims (lem:code, lem:repeat, prop:bases, prop:cats, thm:common, thm:var) and proves R2Edge.edgeOptimum (all three decimal brackets plus global strict uniqueness and reduction to Hermite–Lindemann). Nine remaining claims still have unformalized proof obligations documented honestly in coverage.md. No mathematical counterexamples found (324 checks PASS; exact Z[R] enumeration of 347,820 signed planes yields 0 survivors; 582,660 pairs yield 0 violations; 512/512 five-injection amplitudes exact).

> 中文核验口径（源自研究仓库 `research/problems/LIFT27-012/formalization/magic-conversion-rigidity`）：26 份 .lean 源码、454 条声明、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：无条件闭合 6/15 锁定核心定理（lem:code、lem:repeat、prop:bases、prop:cats、thm:common、thm:var）及 prop:edge 全域严格唯一极小与三组小数区间；其余 9 项诚实记录未机械化步骤，全文零反例（347,820 带符号平面零存活、582,660 对零违反）。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `26` verified `.lean` source file(s) (`Audit.lean`, `Converse.lean`, `Defs.lean`, `Edge.lean`, `Exponents.lean`, `Extremizer.lean`, `Finite.lean`, `Mirror.lean`, ...)
