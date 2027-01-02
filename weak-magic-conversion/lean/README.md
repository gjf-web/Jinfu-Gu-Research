# Lean 4 Verification Archive — `weak-magic-conversion`

- **Audit level**: Lean 4.19.0 core formalization base (R1+R2, 25 modules / 165 explicit theorems, 0 counterexamples)（`Lean 4.19.0 实质核心底座（R1+R2，25 模块 / 165 定理，零反例）`）
- **Lean grade**: `synced_lean_base`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `25` `.lean` source file(s) · `165` theorem/lemma declaration(s)
- **Synced date**: `2027-01-02`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/logs/research-decisions/2027-01/codex-lean-audit/weak-magic-conversion`

## Checked Scope and Limits

Lean 4.19.0 audit (25 modules incl. reused Assignment.lean, 165 explicit theorems incl. 84 new in R2, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) proves canonical Pauli stabilizer classification for CS (391 groups) and CCZ (189,127 groups), optimal values across all three orders (phase_minimum), real-order Bell bounds, Chebyshev integer filtering, Choi-shell / spectral / separation bounds, merge norms, shell decay, lifting capacity induction, and simultaneous single-hit loss. Remaining formalization gaps (joint-basis decomposition into kernel/center/Bell factors and explicit physical Block/Supply/ArrayCircuit protocol realizations) are documented honestly in coverage.md; zero counterexamples found in main.tex (68 mutants rejected).

> 中文核验口径（源自研究仓库 `research/logs/research-decisions/2027-01/codex-lean-audit/weak-magic-conversion`）：25 份 .lean 源码（原样复用历史 Assignment.lean）、165 条显式定理（R2 新增 84 条）、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：闭合 CS/CCZ 规范满秩 Pauli 分类及三阶最优值（phase_minimum）、任意实阶 Bell 局域界、Chebyshev 整数滤波、Choi 壳层与谱分离、同线合并范数、壳衰减、分配一步容量归纳与同步单击误差；任意联合基分解及物理 Block/Supply/ArrayCircuit 协议构造如实列于 coverage.md，全文零反例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `25` verified `.lean` source file(s) (`Additive.lean`, `Allocation.lean`, `Assignment.lean`, `Audit.lean`, `Bell.lean`, `Born.lean`, `Center.lean`, `Choi.lean`, ...)
