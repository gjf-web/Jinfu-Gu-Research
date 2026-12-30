# Lean 4 Verification Archive — `squashed-entanglement`

- **Audit level**: Partial Lean 4.19.0 audit (main-text lemmas)（`原文局部`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `2` `.lean` source file(s) · `15` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Partial Lean 4.19.0 audit (2 module(s), 15 checked declarations) checks selected main-text lemmas while leaving remaining steps analytic. Exact scope and remaining gaps: 四维态分解和带前提的分离。恢复、广播提取及全部有限扩展上的误差控制待接。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：四维态分解和带前提的分离。恢复、广播提取及全部有限扩展上的误差控制待接。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `2` verified `.lean` source file(s) (`core-20261228/FourLevel.lean`, `core-20261228/Recovery.lean`)
