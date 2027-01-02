# Lean 4 Verification Archive — `isotropic-spin-chain-superdiffusion`

- **Audit level**: Lean 4.19.0 core formalization base (R1–R4, 112 modules / 855 audited declarations incl. 824 theorems; B1 & XXX B2+ reduced to BochnerCos)（`Lean 4.19.0 实质核心底座（R1–R4，112 模块 / 855 审计声明，含 824 定理；B1/B2+ XXX 仅余 BochnerCos）`）
- **Lean grade**: `synced_lean_base`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `112` `.lean` source file(s) · `855` theorem/lemma declaration(s)
- **Synced date**: `2027-01-03`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/logs/research-decisions/2027-01/codex-lean-audit/isotropic-spin-chain-superdiffusion`

## Checked Scope and Limits

Lean 4.19.0 audit (R1–R4, 112 modules, 855 audited declarations including 824 theorems and 31 constructions, +215 new theorems in R4, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) unconditionally closes UOne → FiniteLocality (open-interval Lieb-Robinson truncation, weighted spatial tails, and uniform all-real-field adjacent-ring error), the three-family single-bond identities (su_test, so_test, bt_identity with κ = 1, 2, 1/2), and periodic Lax charge conservation (Lax8, LaxTargets, packet_gain). Reduces Theorem B1 (comparison_B1), Theorem B2+ for XXX (power_B2plus), and the full algebraic data for SU(d)/SO(d)/BT (family_data, incl. spin_sectors) solely to the standard scalar cosine spectral representation interface BochnerCos. Reduces Theorem A to BochnerCos + StaticXXX (LogProjection, FieldProjection) and Universality to BochnerCos + SingleOrbit48. Zero counterexamples found to any of the four main claims (120/120 named mutants PASS). Explicit clarity note: §5.6 L974–979 should state Assume χ_G > 0 (Lean verifies literal_criterion_fails for the trivial zero-metric representation).

> 中文核验口径（源自研究仓库 `research/logs/research-decisions/2027-01/codex-lean-audit/isotropic-spin-chain-superdiffusion`）：112 份 .lean 源码、855 条审计声明（824 条定理 + 31 项构造，R4 新增 215 条定理）、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：无条件闭合 UOne → FiniteLocality（开区间截断、加权空间尾与全实场相邻环误差）、三族单键恒等式（su_test/so_test/bt_identity，κ=1,2,1/2）及周期 Lax 荷守恒（Lax8/LaxTargets/packet_gain）；将 Theorem B1（comparison_B1）、Theorem B2+（XXX，power_B2plus）与三族代数数据（SU/SO/BT，family_data，含 spin_sectors）仅归约至标准标量余弦谱表示接口 BochnerCos；将 Theorem A 归约至 BochnerCos + StaticXXX（LogProjection/FieldProjection），将 Universality 归约至 BochnerCos + SingleOrbit48。未发现推翻四大主主张的反例（120/120 具名变异全过）。明确补注建议：§5.6 L974–979 应显式写出 Assume χ_G > 0（平凡零度量表示反例 literal_criterion_fails 已形式化）。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `112` verified `.lean` source file(s) (`Anchored.lean`, `Angular.lean`, `Audit.lean`, `AuxSwap.lean`, `Band.lean`, `BochnerLimit.lean`, `BondSymmetry.lean`, `Bonds.lean`, ...)
