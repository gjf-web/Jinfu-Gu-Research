# Lean 4 Verification Archive — `physical-edge-area-law`

- **Audit level**: Lean 4.19.0 verified (external lemmas & tensor instantiation explicit)（`逻辑无误、余外引定理与张量积实例化接口`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `7` `.lean` source file(s) · `23` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/096-physical-edge-area-law](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/096-physical-edge-area-law)

## Checked Scope and Limits

Phase 1 #096 Round 1 Lean 4.19.0 audit (7 modules, 23/23 standard axioms, zero sorry) independently proves both filter-vector estimates and test exchange, patches a legacy zero-eigenvalue left-spectrum interface, and verifies the area-law constant and blocking exponent with no original-paper BUG. Cited external theorems and full tensor-product instantiation stay explicitly isolated.

> 中文核验口径（源自研究仓库 `pi-lean-audit-20261230`）：Phase 1 #096 R1 共 7 份 .lean 源码（23/23 三公理）：独立证两条滤波向量估计与检验交换，修补旧左谱接口零本征值问题，核验面积律常数与分块指数，无原稿 BUG；余外引定理与张量积实例化接口。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `7` verified `.lean` source file(s) (`round1/Amplify.lean`, `round1/Blocks.lean`, `round1/JointTest.lean`, `round1/LocalFilter.lean`, `round1/Spectral.lean`, `round1/TwoInputs.lean`, `round1/Window.lean`)
