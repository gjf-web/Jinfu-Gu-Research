# Lean 4 Verification Archive — `monitored-qubits`

- **Audit level**: Lean 4.19.0 audit flagged end-to-end formalization gap (no math counterexample)（`检出端到端形式化 GAP（无数学反例）`）
- **Lean grade**: `gap_flagged`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `2` `.lean` source file(s) · `23` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/064-monitored-qubits](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/064-monitored-qubits)

## Checked Scope and Limits

Phase 1 #064 Round 1 Lean 4.19.0 audit (2 new modules, 23/23 standard axioms, zero sorry) flags an end-to-end Lean formalization gap with no mathematical counterexample: v11 lacks bidirectional channel-vs-label lifetime equivalence, and the d=2 addendum lacks the bridge from arbitrary cuts to Sheet and coding/martingale/decoding steps.

> 中文核验口径（源自研究仓库 `pi-lean-audit-20261230`）：Phase 1 #064 R1 共 2 新 .lean 模块（23/23 三公理）：检出端到端 Lean 形式化 GAP（无数学反例）——v11 缺通道↔标签寿命双向等价；d=2 附稿缺任意切口→Sheet 与编码/鞅/解码衔接。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `2` verified `.lean` source file(s) (`round1/CliffordAudit.lean`, `round1/HaarAudit.lean`)
