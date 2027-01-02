# Lean 4 Verification Archive — `single-measurement-universality`

- **Audit level**: Lean 4.19.0 core formalization base (R1+R2, 31 modules / 220 theorems, 0 counterexamples)（`Lean 4.19.0 实质核心底座（R1+R2，31 模块 / 220 定理，零反例）`）
- **Lean grade**: `synced_lean_base`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `31` `.lean` source file(s) · `220` theorem/lemma declaration(s)
- **Synced date**: `2027-01-03`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/logs/research-decisions/2027-01/codex-lean-audit/single-measurement-universality`

## Checked Scope and Limits

Lean 4.19.0 audit (31 modules, 220 theorems incl. 82 new in R2, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) unconditionally closes prop:gap (SM.prop_gap, full-space and single-defect gap), proves exact separability characterization Sharp and EqualRate plus 33-term Caratheodory flagged_law and finite-bit adaptive sampling bounds for th:strong, proves 12*sqrt(eps) whole_extension, accurate_full_read, accurate_source, coherent_damage, protected_leg, single_fault, and network_event for lem:port, and proves Inverse/Proxy/replace_hit (th:kicks) and Factories/mixing/reset_budget (th:small). Remaining formalization gaps (constructing Built.node from physical verification circuits and a uniform poly-time Player) are listed honestly in coverage.md; zero counterexamples found in main.tex (28,534 checks PASS).

> 中文核验口径（源自研究仓库 `research/logs/research-decisions/2027-01/codex-lean-audit/single-measurement-universality`）：31 份 .lean 源码、220 条定理（R2 新增 82 条）、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：无条件闭合 prop:gap（FullGap 与 DefectGap）；为 th:strong 闭合 Sharp/EqualRate、33 项 Carathéodory flagged_law 与有限位自适应采样误差界；为 lem:port 闭合 12√ε 全域延拓、相干泄漏保护、单故障封闭与分层误差递推；为 th:kicks/th:small 闭合近似逆、代理读出、命中重制与统一工厂阈值。实际物理验证电路到 Built.node 及统一多项式时间 Player 如实列于 coverage.md，全文零反例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `31` verified `.lean` source file(s) (`Adaptive.lean`, `Audit.lean`, `Cone.lean`, `Containment.lean`, `Defect.lean`, `Defs.lean`, `Dilation.lean`, `Dyadic.lean`, ...)
