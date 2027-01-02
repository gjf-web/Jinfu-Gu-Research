# Lean 4 Verification Archive — `gaussian-block-threshold`

- **Audit level**: Lean 4.19.0 core formalization base (17 modules / 174 declarations, 0 counterexamples)（`Lean 4.19.0 实质核心底座（17 模块 / 174 声明，零反例）`）
- **Lean grade**: `synced_lean_base`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j2 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, dual clean rebuild `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `17` `.lean` source file(s) · `174` theorem/lemma declaration(s)
- **Synced date**: `2027-01-02`
- **Upstream full archive**: `open-problems-and-solutions-ag:research/logs/research-decisions/2027-01/codex-lean-audit/gaussian-block-threshold`

## Checked Scope and Limits

Lean 4.19.0 audit (17 modules: 6 inherited Dec 2026 base files byte-identical + 11 new modules, 174 declarations incl. 54 new theorems, zero sorry, standard axioms only, dual clean rebuild AUDIT_DIFF_ZERO_OK) formalizes the quantitative framework of the 2 January 2027 edition: threshold edges, symplectic frame selection and codimension contraction, sparse mixed-norm scaling recursion, trace-step phase vanishing, and energy-theta bounds. Drift.lean (fixed_depth_is_insufficient) proves formally that the historical 2026-12-15 fixed-depth continuation interface does not imply the new growing-depth statement. Actual Gaussian measurement instantiation and quantitative square-function estimates remain open formalization gaps in coverage.md; zero counterexamples found in main.tex (12,407 checks / 23/23 mutants PASS).

> 中文核验口径（源自研究仓库 `research/logs/research-decisions/2027-01/codex-lean-audit/gaussian-block-threshold`）：17 份 .lean 源码（原样继承 6 份 2026-12 底座 + 新增 11 份）、174 条声明（新增 54 条定理）、零 sorry/三公理、双干净目录 AUDIT_DIFF_ZERO_OK：核验 2027-01-02 现稿阈值边、辛标架选择与余维收缩、稀疏混合范数递推、迹步相位衰减与能量双边标度；Drift.lean 严格证明旧版固定轮数接口不足以推出新版增长深度结论（仅检验蕴涵边界，非论文反例）。实际高斯测量与量化平方和估计如实列于 coverage.md，全文零反例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `coverage.md` and `axioms.txt` — theorem-by-theorem mapping and `#print axioms` audit output
- `17` verified `.lean` source file(s) (`AdaptiveConverse.lean`, `Audit.lean`, `Defs.lean`, `Drift.lean`, `EmbeddingConverse.lean`, `Energy.lean`, `FrameRate.lean`, `HarmonicSectors.lean`, ...)
