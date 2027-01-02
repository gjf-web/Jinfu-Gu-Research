# Lean 4 Verification Archive — `perturbed-3d-passive-memory`

- **Audit level**: Lean 4.19.0 core formalization base (R1+R2, 36 modules / 203 theorems, lem:gas/free/rank & D4.barrier closed)（`Lean 4.19.0 实质核心底座（R1+R2，36 模块 / 203 定理，lem:gas/free/rank 及 D4.barrier 闭合）`）
- **Lean grade**: `synced_lean_base`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `36` `.lean` source file(s) · `203` theorem/lemma declaration(s)
- **Synced date**: `2027-01-03`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/logs/research-decisions/2027-01/codex-lean-audit/perturbed-3d-passive-memory`

## Checked Scope and Limits

Lean 4.19.0 audit (36 modules, 203 explicit proofs incl. 131 new in R2, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) unconditionally closes lem:gas (Memory.Gas.gasClosed), lem:free (Memory.Flags.freeColumns), lem:rank (Memory.Chart.rankClosed, including all scale quantifiers and periodic lift avoidance), and the geometric barrier conjunct D4.barrier of Theorem D (Memory.D4.barrierClosed, proving both the L/6 lower bound for arbitrary local sweeps and the explicit 9L upper bound). Also proves the actual Pauli weighted joint projection and 1/4 distance bound toward prop:logical (Memory.Logic.logicalProjection). Zero mathematical counterexamples found to any main theorem (88/88 structural mutants PASS); remaining paper-specific formalization gaps (including D4.obstruction and physical Hamiltonian instantiation) are listed in coverage.md.

> 中文核验口径（源自研究仓库 `research/logs/research-decisions/2027-01/codex-lean-audit/perturbed-3d-passive-memory`）：36 份 .lean 源码、203 条显式证明（R2 新增 131 条）、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：无条件闭合 lem:gas（Memory.Gas.gasClosed）、lem:free（Memory.Flags.freeColumns）、lem:rank（Memory.Chart.rankClosed，含全部尺度量词与周期提升避让）及 Theorem D 几何障碍 D4.barrier（Memory.D4.barrierClosed，含任意局部扫描 L/6 下界与显式 9L 上界）；另证 prop:logical 的真实 Pauli 加权共同投影与 1/4 距离界（logicalProjection）。未发现推翻原稿主定理的数学反例（88/88 结构变异全过）；剩余专属形式化缺口（含 D4.obstruction 与物理哈密顿量实例化）详见 coverage.md。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `36` verified `.lean` source file(s) (`Algebra.lean`, `Audit.lean`, `Barrier.lean`, `Centers.lean`, `ClassicalField.lean`, `Count.lean`, `Crossing.lean`, `Defs.lean`, ...)
