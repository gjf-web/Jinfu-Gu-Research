# Lean 4 Verification Archive — `long-range-influence-area-laws`

- **Audit level**: Lean 4.19.0 core formalization base (R1+R2, 31 modules / 222 theorems, 0 counterexamples)（`Lean 4.19.0 实质核心底座（R1+R2，31 模块 / 222 定理，零反例）`）
- **Lean grade**: `synced_lean_base`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `31` `.lean` source file(s) · `222` theorem/lemma declaration(s)
- **Synced date**: `2027-01-02`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/problems/QPHYS27-006/formalization/long-range-influence-area-laws`

## Checked Scope and Limits

Lean 4.19.0 audit (31 modules, 222 exported theorems incl. 130 new in R2, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) proves box-path and shell crossing counts, optimal Schmidt truncation, supported deletion and commuting block moments, compressed low-band spectral gap window, quantum entropy subadditivity, dyadic cancellations, and conditional assembly of all three main theorems. Remaining formalization gaps (uniform prior compression seed / modular operator moments, degenerate common low-fluctuation basis, and actual path grouping rates) are recorded honestly in coverage.md; zero counterexamples found in main.tex (4,076 checks / 248 mutants PASS).

> 中文核验口径（源自研究仓库 `research/problems/QPHYS27-006/formalization/long-range-influence-area-laws`）：31 份 .lean 源码、222 条导出定理（R2 新增 130 条）、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：闭合盒路径与壳层计数、最佳 Schmidt 截断、支撑删项与对易块矩、压缩低带空窗、量子熵次可加性、二进相消与端点传递，并完成三条主定理条件拼装；统一先验压缩种子与真实模算子矩、简并公共低波动基、真实路径分组率等形式化断点如实列于 coverage.md，全文零反例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `31` verified `.lean` source file(s) (`Algebra.lean`, `Audit.lean`, `Balanced.lean`, `Bridge.lean`, `Chains.lean`, `Compression.lean`, `CutGeometry.lean`, `Defs.lean`, ...)
