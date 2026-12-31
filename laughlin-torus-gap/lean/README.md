# Lean 4 Verification Archive — `laughlin-torus-gap`

- **Audit level**: Lean 4.19.0 audit flagged torus formalization gap (cylinder closed)（`检出环面 blocks 形式化 GAP（圆柱已闭合）`）
- **Lean grade**: `gap_flagged`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `43` `.lean` source file(s) · `266` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/014-laughlin-torus-gap](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/014-laughlin-torus-gap)

## Checked Scope and Limits

Lean 4.19.0 audit (43 modules: base B14.lean plus Phase 1 #014 Rounds 1–2) closes the cylinder Remaining statement with no extra interface, while flagging an end-to-end Lean formalization gap for the physical torus refined blocks (three-/four-body matrix elements and outer-leg porting). No mathematical counterexample to the main theorem was found.

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230+pi-lean-audit-20261230`）：共 43 份 .lean 源码（原 B14.lean + #014 R1–R2 42 模块）：圆柱 Remaining 已无额外接口闭合；物理环面 refined 的 blocks（三/四体矩阵元与外腿移植）仍有端到端 Lean 形式化 GAP，本次审计未检出主定理数学反例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `43` verified `.lean` source file(s) (`pi-audit-round1/ActualAnalytic.lean`, `pi-audit-round1/AllCenters.lean`, `pi-audit-round1/ChannelProfile.lean`, `pi-audit-round1/ChannelReduction.lean`, `pi-audit-round1/DefectFields.lean`, `pi-audit-round1/DiskPrice.lean`, `pi-audit-round1/GapTest.lean`, `pi-audit-round1/OrthogonalGraph.lean`, ...)
