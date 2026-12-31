# Lean 4 Verification Archive — `pauli-corner`

- **Audit level**: Lean 4.19.0 verified with explicit analytic interfaces（`逻辑无误、仅剩标准分析接口`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `7` `.lean` source file(s) · `41` theorem/lemma declaration(s)
- **Synced date**: `2026-12-31`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/131-pauli-corner](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/pi-lean-audit-20261230/131-pauli-corner)

## Checked Scope and Limits

Phase 1 #131 Round 1 Lean 4.19.0 audit (7 modules, 58/58 standard axioms, zero sorry) closes multi-copy two-sided weighted collision-trace polarization, seven-term positive test iteration, Kraus tensor formulas, and arbitrary-PSD full-block collision upper bounds; remaining analytic steps stay explicitly isolated.

> 中文核验口径（源自研究仓库 `pi-lean-audit-20261230`）：Phase 1 #131 R1 共 7 份 .lean 源码（58/58 三公理）：闭合多副本双侧带权碰撞迹极化、七项正测试迭代、Kraus 张量公式及任意 PSD 全块碰撞上界；余标准分析接口。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `7` verified `.lean` source file(s) (`round1/AllBlocks.lean`, `round1/BlockProduct.lean`, `round1/ComplexPair.lean`, `round1/KrausProduct.lean`, `round1/Postselect.lean`, `round1/ReceiverBridge.lean`, `round1/RepeatLimit.lean`)
