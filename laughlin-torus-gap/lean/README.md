# Lean 4 Verification Archive — `laughlin-torus-gap`

- **Audit level**: Lean 4.19.0 audit flagged torus gap & PDF mismatch (cylinder closed; no math counterexample)（`检出环面精确等式 GAP 及 PDF 版本错配（圆柱已闭合，无数学反例）`）
- **Lean grade**: `gap_flagged`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `60` `.lean` source file(s) · `348` theorem/lemma declaration(s)
- **Synced date**: `2027-01-01`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/014-laughlin-torus-gap](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/014-laughlin-torus-gap)

## Checked Scope and Limits

Lean 4.19.0 audit (60 modules: base B14.lean plus Phase 1 #014 Rounds 1–3; R3 adds 17 modules, 115 declarations, 82 theorems, 0 sorry, AUDIT_DIFF_ZERO_OK) closes the cylinder Remaining statement and adds Image, TwistedCell, DiskMass, DiskModes, ProductPrice, and PairLower. It flags a version mismatch between papers/laughlin-torus-gap.pdf (7-row 2026-12-14 version, SHA-256 1f62ab16...) and laughlin-torus-gap/paper.pdf (64-row refined version, SHA-256 745a5a48...), proving LockedTarget.missing_degree at m=17 against the 7-row target. Both PDFs remain untouched on disk. Four exact torus equalities remain isolated as end-to-end formalization gaps; no mathematical counterexample to the refined main theorem was found.

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230+pi-lean-audit-20261230`）：共 60 份 .lean 源码（原 B14.lean + #014 R1–R3；R3 新增 17 模块 / 115 声明 / 82 定理 / 零 sorry / AUDIT_DIFF_ZERO_OK）：圆柱 Remaining 已闭合，R3 增补 Image / TwistedCell / DiskMass / DiskModes / ProductPrice / PairLower。审计捕获 papers/laughlin-torus-gap.pdf（12-14 七行版，1f62ab16...）与 laughlin-torus-gap/paper.pdf（64 行精修版，745a5a48...）版本不一致（在 m=17 证 LockedTarget.missing_degree）；两份 PDF 原封保留未改。仍隔离 4 条精确环面等式形式化 GAP，未检出精修主定理数学反例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `60` verified `.lean` source file(s) (`pi-audit-round1/ActualAnalytic.lean`, `pi-audit-round1/AllCenters.lean`, `pi-audit-round1/ChannelProfile.lean`, `pi-audit-round1/ChannelReduction.lean`, `pi-audit-round1/DefectFields.lean`, `pi-audit-round1/DiskPrice.lean`, `pi-audit-round1/GapTest.lean`, `pi-audit-round1/OrthogonalGraph.lean`, ...)
