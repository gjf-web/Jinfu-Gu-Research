# Lean 4 Verification Archive — `long-range-ground-state`

- **Audit level**: Lean 4.19.0 verified with explicit analytic and implementation interfaces (14 modules / 78 explicit theorems, 0 counterexamples)（`Lean 4.19.0 逻辑无误、仅剩标准分析接口（14 模块 / 78 显式定理，零反例）`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `14` `.lean` source file(s) · `78` theorem/lemma declaration(s)
- **Synced date**: `2027-01-02`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/logs/research-decisions/2027-01/codex-lean-audit/long-range-ground-state`

## Checked Scope and Limits

Lean 4.19.0 audit (14 modules: 6 inherited Dec 2026 base files byte-identical + 8 new modules, 78 explicit theorems incl. 49 new, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) verifies the five core claims of the 2 January 2027 edition: sharp 3/2 and 1 thresholds, Sylvester-block endpoint lower bounds, L^8 / L^9 / L^11 log(2L) real-time rank exponents, directional iteration constant N_F, trajectory_winner, bit_charge, and tail_from_recursion. Remaining full-chain MPS bit-level implementation, Hamiltonian construction, and dynamics analysis interfaces are listed transparently in coverage.md. Zero counterexamples found in main.tex (29,012 checks / 64/64 mutants PASS).

> 中文核验口径（源自研究仓库 `research/logs/research-decisions/2027-01/codex-lean-audit/long-range-ground-state`）：14 份 .lean 源码（原样继承 6 份 2026-12 底座 + 新增 8 份）、78 条显式定理（新增 49 条）、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：核验 2027-01-02 现稿五项核心主张（锐阈值 3/2 与 1、Sylvester 端点下界、L^8/L^9/L^11 log(2L) 实时间秩指数、N_F 常数、trajectory_winner、bit_charge 与 tail_from_recursion）；完整哈密顿量构造、MPS 位实现与动力学分析接口如实列于 coverage.md，全文零反例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `14` verified `.lean` source file(s) (`Audit.lean`, `Barrier.lean`, `BitRecurrence.lean`, `CollectiveTrim.lean`, `Construction.lean`, `Core.lean`, `Defs.lean`, `Dynamics.lean`, ...)
