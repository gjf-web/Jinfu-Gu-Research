# Lean 4 Verification Archive — `gibbs-peps-mixtures`

- **Audit level**: Lean 4.19.0 verified (full-lattice tensor rearrangement analytic)（`逻辑无误、余全格张量重排与约化接口`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `7` `.lean` source file(s) · `31` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/046-gibbs-peps-mixtures](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/046-gibbs-peps-mixtures)

## Checked Scope and Limits

Phase 1 #046 Round 1 Lean 4.19.0 audit (7 modules, 36/36 standard axioms, zero sorry) verifies shared tree/strip coding, hook-length products, Bell weights, and amplification bounds (q²p ≥ e^{L²} even when hit probability vanishes with system size) with no flaw requiring revision or withdrawal; full-lattice tensor rearrangement and reduction steps remain analytic.

> 中文核验口径（源自研究仓库 `pi-lean-audit-20261230`）：Phase 1 #046 R1 共 7 份 .lean 源码（36/36 三公理）：核验树/条带共用编码、钩长积、Bell 权重与放大界（q²p ≥ e^{L²}），无须修撤漏洞；余全格张量重排与约化接口。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `7` verified `.lean` source file(s) (`round1/Assembly.lean`, `round1/Build.lean`, `round1/Dark.lean`, `round1/Grid.lean`, `round1/Limit.lean`, `round1/Measure.lean`, `round1/Strip.lean`)
