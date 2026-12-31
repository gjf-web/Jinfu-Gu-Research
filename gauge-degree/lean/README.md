# Lean 4 Verification Archive — `gauge-degree`

- **Audit level**: Degree ≤ 3 closed unconditionally; degree 4 uses external seed family（`度三无条件闭合；度四依外引种子族存在性`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `12` `.lean` source file(s) · `24` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/100-gauge-degree](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/100-gauge-degree)

## Checked Scope and Limits

Phase 1 #100 Round 1 Lean 4.19.0 audit (12 modules, 24/24 standard axioms, zero sorry) unconditionally closes the degree-≤-3 converse bound raw_degree_three (kd ≤ 2c + 2k ≤ 2n + 2k) directly from raw Pauli rows, and verifies degree-4 local gadget and asymptotic transfer steps relative to an explicit external bounded-degree weight-3 good subsystem seed family (PK 2111.03654, Wire Codes 2410.10194). Existing checks.zip is preserved untouched.

> 中文核验口径（源自研究仓库 `pi-lean-audit-20261230`）：Phase 1 #100 R1 共 12 份 .lean 源码（24/24 三公理）：度三 raw_degree_three 从原始 Pauli 行无条件闭合 kd≤2c+2k≤2n+2k；度四有限构造与渐近传递核验以外引好种子族存在性为显式输入。保留原有 checks.zip。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `12` verified `.lean` source file(s) (`round1/Construction.lean`, `round1/Descent.lean`, `round1/Edges.lean`, `round1/Family.lean`, `round1/Incidence.lean`, `round1/Links.lean`, `round1/Network.lean`, `round1/Packing.lean`, ...)
