# Lean 4 Verification Archive — `monitored-qubits`

- **Audit level**: v11 bridge closed in Lean 4.19.0; Dec 29 addendum keeps explicit strip/Sheet gaps (no math counterexample)（`v11 主稿桥接已闭合；12-29 附稿余条带界式 (5) 与 Sheet 重连 GAP（无数学反例）`）
- **Lean grade**: `gap_flagged`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `21` `.lean` source file(s) · `186` theorem/lemma declaration(s)
- **Synced date**: `2027-01-01`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/064-monitored-qubits](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/064-monitored-qubits)

## Checked Scope and Limits

Lean 4.19.0 audit (21 modules: Phase 1 #064 Rounds 1–2; R2 adds 19 modules, 291 declarations, 0 sorry, standard axioms only, AUDIT_DIFF_ZERO_OK) closes the v11 general-row channel-to-label history and lifetime tail bridge requested for the main manuscript, and builds the Theorem 2 fixed-memory chain (paperMemory / extractAny). The gap_flagged grade strictly reflects the remaining Dec 29 addendum formalization gaps: strip bound (5) and multi-block Sheet reconnection. No mathematical counterexample was found.

> 中文核验口径（源自研究仓库 `pi-lean-audit-20261230`）：共 21 份 .lean 源码（#064 R1–R2；R2 新增 19 模块 / 291 声明 / 零 sorry / 三公理 / AUDIT_DIFF_ZERO_OK）：v11 主稿要求的信道↔标记历史与寿命尾分布桥接已在 Lean 中闭合，并建成定理 2 固定内存链（paperMemory / extractAny）。gap_flagged 仅针对 12 月 29 日附稿尚余的条带界式 (5) 与多块 Sheet 重连形式化缺口，未检出数学反例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `21` verified `.lean` source file(s) (`round1/CliffordAudit.lean`, `round1/HaarAudit.lean`, `round2/Breaking.lean`, `round2/CliffordLaw.lean`, `round2/CodeMoment.lean`, `round2/Crossing.lean`, `round2/Extraction.lean`, `round2/FixedMemory.lean`, ...)
