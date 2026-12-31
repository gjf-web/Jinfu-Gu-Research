# Lean 4 Verification Archive — `switch-self-testing`

- **Audit level**: Lean 4.19.0 verified with explicit analytic interfaces（`逻辑无误、仅剩标准分析接口`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `4` `.lean` source file(s) · `24` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/066-switch-self-testing](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/066-switch-self-testing)

## Checked Scope and Limits

Phase 1 #066 Round 1 Lean 4.19.0 audit (4 modules, 24/24 standard axioms, zero sorry) closes degenerate-endpoint isometries, exact three-moment continuum compression, two-slot replacement metrics, erasure-branch independence, and constants 103, 1499, and √(3ε/4); remaining analytic steps stay explicitly isolated.

> 中文核验口径（源自研究仓库 `pi-lean-audit-20261230`）：Phase 1 #066 R1 共 4 份 .lean 源码（24/24 三公理）：闭合退化端点等距、连续谱三矩精确压缩、两槽替换度量与擦除分支独立性，103/1499/√(3ε/4) 核算无误；余标准分析接口。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `4` verified `.lean` source file(s) (`round1/Conclusion066.lean`, `round1/Fiber066.lean`, `round1/Moments066.lean`, `round1/Wiring066.lean`)
