# Lean 4 Verification Archive — `query-transport`

- **Audit level**: Partial Lean 4.19.0 audit (main-text lemmas)（`原文局部`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `1` `.lean` source file(s) · `88` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Partial Lean 4.19.0 audit (1 module(s), 88 checked declarations) checks selected main-text lemmas while leaving remaining steps analytic. Exact scope and remaining gaps: 已覆盖切片的一步充分性和定权读出。全局强逆与连续输运成本未接。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：已覆盖切片的一步充分性和定权读出。全局强逆与连续输运成本未接。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `1` verified `.lean` source file(s) (`checks/QC-P16.lean`)
