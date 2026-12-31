# Lean 4 Verification Archive — `long-range-gibbs`

- **Audit level**: Lean 4.19.0 verified (Schatten/MPO bit-cost interfaces analytic)（`逻辑无误、仅剩 Schatten 实例与位成本手证`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `7` `.lean` source file(s) · `16` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/076-long-range-gibbs](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/076-long-range-gibbs)

## Checked Scope and Limits

Phase 1 #076 Round 1 Lean 4.19.0 audit (7 modules, 16/16 standard axioms, zero sorry) checks main-paper Theorem 1 (constant 14, η > 2, bond dimension/bit-time scaling) with no BUG or GAP; Schatten-norm instantiation and MPO bit-cost accounting remain analytic.

> 中文核验口径（源自研究仓库 `pi-lean-audit-20261230`）：Phase 1 #076 R1 共 7 份 .lean 源码（16/16 三公理 / 73/73 入口）：主稿 T1 无 BUG/GAP（常数 14、η>2、键维/位时成立），仅余 Schatten 实例与 MPO 位成本手证接口。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `7` verified `.lean` source file(s) (`round1/CutMass.lean`, `round1/Enumeration.lean`, `round1/Hamiltonian.lean`, `round1/OrderedExact.lean`, `round1/OrderedMass.lean`, `round1/Regroup.lean`, `round1/Support.lean`)
