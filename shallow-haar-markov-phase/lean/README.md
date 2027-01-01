# Lean 4 Verification Archive — `shallow-haar-markov-phase`

- **Audit level**: Lean 4.19.0 verified (explicit analytic interfaces)（`核心代数与组合结构已核验、分析与 Haar 测度接口显式隔离`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j1 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, double-replay `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `5` `.lean` source file(s) · `82` theorem/lemma/def declaration(s)
- **Synced date**: `2027-01-01`
- **Archive reference**: `research/logs/research-decisions/2027-01/flagship-core-lean-20270101/shallow-haar-markov-phase`

## Checked Scope and Limits

Lean 4.19.0 audit (5 modules, 82 declarations, 100% standard axioms) verifies the algebraic and combinatorial core of Theorems 1, 2, 3 and Proposition prop:W in shallow-haar-markov-phase: the OR-graph posterior exchange involution (lem:exchange) and exact two-site obstruction (rem:or), the Markov depth cutoff D(p) and centered exponent G(s, d) positivity criteria (eq:D, eq:G, eq:criteria, eq:polymer, eq:posterior, eq:wire, eq:paths, eq:area, eq:constants), the strip entanglement and wall-rate reductions (eq:paid, eq:twirl, eq:wallrate, eq:infinite, eq:routing, eq:strip), the depth-12 Peierls and Lipschitz stability bounds (eq:peierls, eq:lipschitz), the fault-survival bounds (eq:survival, pauliH4), and the binary continuity inequality (eq:comparison). No substantive mathematical error was found; Haar-measure, Pauli hypercontractivity, finite-dimensional trace-norm/data-processing, and compactness steps remain explicitly isolated as typed Lean structure interfaces.

> 中文核验口径：共 5 份 .lean 源码 / 82 条声明（100% 仅依赖三大标准公理，无 sorry、无 axiom、双次重放字节一致）：核验定理 1、2、3 与命题 prop:W 的代数与组合核心——OR 图后验交换对合与双位点反例、马尔可夫衰减深度阈值 D(p) 与中心化算符范数指数 G(s, d) 正性判据（含聚合物级数与后验界）、边界条带纠缠与墙率/弧长级数/路由深度约化、深度 12 Peierls 与 Lipschitz 稳定性下界、故障生存下界与二元连续性不等式。未发现实质数学错误；Haar 测度、Pauli 超压缩、有限维迹范数/数据处理与紧性步骤均以显式 Lean structure 接口隔离。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `audit.py`, `audit.log`, `audit_report.md`, `SHA256SUMS` — self-contained offline replay script, verified log, report, and checksums
- `5` verified `.lean` source file(s) (`BornStrip.lean`, `FaultObstruction.lean`, `FlagshipAudit.lean`, `MarkovThreshold.lean`, `PosteriorExchange.lean`)
