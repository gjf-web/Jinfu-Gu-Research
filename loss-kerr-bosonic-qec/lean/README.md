# Lean 4 Verification Archive — `loss-kerr-bosonic-qec`

- **Audit level**: Lean 4.19.0 core formalization base (R1+R2, 35 modules / 340 declarations / 175 local theorems, 0 counterexamples)（`Lean 4.19.0 实质核心底座（R1+R2，35 模块 / 340 声明 / 175 定理，零反例）`）
- **Lean grade**: `synced_lean_base`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `35` `.lean` source file(s) · `340` theorem/lemma declaration(s)
- **Synced date**: `2027-01-03`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/problems/QAG27-008/formalization/loss-kerr-bosonic-qec`

## Checked Scope and Limits

Lean 4.19.0 audit (35 modules, 340 unique declarations / 175 local theorems incl. 106 new in R2, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) proves the full finite-dimensional lem:moments solver pipeline (mesh_data_bounds -> polynomial_grid -> solve_grid -> moments_from_coefficients, including two-sublattice sampling, cross-cluster factorial suppression, Hahn-Banach uniform preimage bounds, and simultaneous zero-finding via finite-dimensional minimization clustered_zero instead of Brouwer), th:energy subsequence limit and CPTP encoder budget (limit_solution, rowEncoder, encoder_budget), and core steps for lem:pure, lem:joint, th:main, th:modes, and th:info (fail_series, inverse_cost, block_extract, discarded_trace, stack_columns, four_region_glb, modes_glb, rare_info_sup). Remaining formalization gaps (constructing the uniform analytic weight-mesh family and end-to-end channel realizations) are listed honestly in coverage.md; zero counterexamples found in main.tex (minor notation polish suggestions at L297/304 and L947).

> 中文核验口径（源自研究仓库 `research/problems/QAG27-008/formalization/loss-kerr-bosonic-qec`）：35 份 .lean 源码、340 条唯一声明 / 175 条局部定理（R2 新增 106 条）、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：完整接通 lem:moments 有限维求解链（mesh_data_bounds → polynomial_grid → solve_grid → moments_from_coefficients，含两子格采样、跨簇阶乘压制、一致原像界、二次余项及替代 Brouwer 的有限维极小化同时求零 clustered_zero）；为 th:energy 闭合共同子列极限与 CPTP 编码预算；为 lem:pure/lem:joint/th:main/th:modes/th:info 闭合可数仿射性、逆核成本、环境滤波正性、计数截断与堆叠误差等。具体权重网格族及端到端信道实例化如实列于 coverage.md，全文零反例（L297/304 与 L947 附两处轻微记号澄清建议）。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `35` verified `.lean` source file(s) (`Affinity.lean`, `Audit.lean`, `ClusterCross.lean`, `CountTail.lean`, `Crossover.lean`, `Defs.lean`, `Encoder.lean`, `Extraction.lean`, ...)
