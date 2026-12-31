# Lean 4 Verification Archive — `hecke-balls`

- **Audit level**: Lean 4.19.0 verified with explicit analytic interfaces（`逻辑无误、仅剩标准分析接口`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `8` `.lean` source file(s) · `46` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/127-hecke-balls](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/127-hecke-balls)

## Checked Scope and Limits

Phase 1 #127 Round 1 Lean 4.19.0 audit (8 modules, 46/46 standard axioms, zero sorry) verifies the large-sieve, spectral-band, fourth-moment, ball-mass identification, and density-one extraction steps for uniform β < 1/3 and integrated β < 1 without substantive errors; standard automorphic/analytic inputs remain explicitly isolated.

> 中文核验口径（源自研究仓库 `pi-lean-audit-20261230`）：Phase 1 #127 R1 共 8 份 .lean 源码（46/46 三公理）：一致型 β<1/3 与积分型 β<1 无实质错误，大筛/谱带/四阶矩/球质量辨认与密度一提取通过条件式 Lean 核验；余标准分析输入接口。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `8` verified `.lean` source file(s) (`round1/Assemble127.lean`, `round1/Blocks127.lean`, `round1/Bridges127.lean`, `round1/Cutoff127.lean`, `round1/Harmonic127.lean`, `round1/Maxima127.lean`, `round1/Scales127.lean`, `round1/Windows127.lean`)
