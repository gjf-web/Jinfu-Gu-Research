# Lean 4 Verification Archive — `ppt-zero-error-sdp-depth`

- **Audit level**: Lean 4.19.0 core formalization base (R1+R2, 72 modules / 354 public theorems, 7/11 locked claims closed, 0 counterexamples)（`Lean 4.19.0 实质核心底座（R1+R2，72 模块 / 354 定理，7/11 闭合、零反例）`）
- **Lean grade**: `synced_lean_base`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `72` `.lean` source file(s) · `354` theorem/lemma declaration(s)
- **Synced date**: `2027-01-02`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/logs/research-decisions/2027-01/codex-lean-audit/ppt-zero-error-sdp-depth`

## Checked Scope and Limits

Lean 4.19.0 audit (72 modules, 354 public theorems, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) unconditionally closes 7 of 11 locked core claims (lem:flat, prop:compress, lem:phases, lem:box, OperatorClaim L923-939, thm:minimal exact least dimension 14, and thm:crown 14x14 nontermination for all n >= 1 via an explicit row-inverse identity). Four remaining claims (thm:depth, thm:precision, thm:circles, thm:grid) retain paper-specific witness/certificate obligations documented honestly in coverage.md. Zero mathematical counterexamples found (checks.zip PASS, 28 hostile mutants rejected).

> 中文核验口径（源自研究仓库 `research/logs/research-decisions/2027-01/codex-lean-audit/ppt-zero-error-sdp-depth`）：72 份 .lean 源码、354 条公开定理、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：无条件闭合 7/11 锁定核心定理（lem:flat、prop:compress、lem:phases、lem:box、L923-939 算子命题、thm:minimal 最小维数 14、thm:crown 14×14 冠图全 n≥1 永不终止）；其余 4 项（thm:depth/precision/circles/grid）诚实记录未机械化见证与证书，全文零反例（checks.zip PASS，28 突变体全拒）。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `72` verified `.lean` source file(s) (`Active.lean`, `Annulus.lean`, `Asymptotics.lean`, `Audit.lean`, `Bell.lean`, `BetaMin.lean`, `Blocks.lean`, `Box.lean`, ...)
