# Lean 4 Verification Archive — `exact-bell-self-testing`

- **Audit level**: Unconditional qubit Schmidt pairs & shared-site reuse closed; d>2 and n>=3 gaps flagged (no math counterexample)（`正 Schmidt 对与同站复用已无条件机证；余 d>2 与 n≥3 GAP（保留原 Compression.lean）`）
- **Lean grade**: `gap_flagged`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `32` `.lean` source file(s) · `129` theorem/lemma declaration(s)
- **Synced date**: `2027-01-01`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/079-exact-bell-self-testing](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/079-exact-bell-self-testing)

## Checked Scope and Limits

Phase 1 #079 Rounds 1–2 Lean 4.19.0 audit (32 modules in zip: R1 12 plus R2 20 new modules, 137 R2 declarations, 90 R2 theorems, 133 exact 3-axiom triples, 0 sorry, AUDIT_DIFF_ZERO_OK) is packaged alongside the existing showcase-native Compression.lean (untouched). R2 proves unconditional raw-Born-table rigidity for all positive Schmidt qubit pairs (raw_schmidt_pair), multi-branch shared-site isometry reuse (shared_sites), and rules out arbitrary extension of the R1 8-point model (eight_point_no_extension). Remaining end-to-end gaps are isolated to bipartite d>2 raw-table menus and the n>=3 multipartite inductive step; no counterexample to the main theorem was found.

> 中文核验口径（源自研究仓库 `showcase-native+pi-lean-audit-20261230`）：保留展示库原有 Compression.lean；lean-audit.zip 共 32 份 .lean 源码（#079 R1 12 模块 + R2 新增 20 模块 / 137 声明 / 90 定理 / 133 条精确三公理 / 零 sorry / AUDIT_DIFF_ZERO_OK）。R2 无条件机证全部正 Schmidt qubit 对原始 Born 表刚性（raw_schmidt_pair）及多分支同站等距复用（shared_sites），并证 R1 八点模型不可任意扩展（eight_point_no_extension）。仍隔离双站 d>2 原始表菜单与 n≥3 多方归纳步 GAP，未检出主定理反例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `32` verified `.lean` source file(s) (`round1/BornColumns.lean`, `round1/CalibrationBoundary.lean`, `round1/CompressionAttack.lean`, `round1/FiniteFrame.lean`, `round1/FourCopies.lean`, `round1/FullAttack.lean`, `round1/LastSite.lean`, `round1/LocalDecoder.lean`, ...)
