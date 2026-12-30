# Lean 4 Verification Archive — `weak-coin-flipping`

- **Audit level**: Core circuit-model bounds checked in Lean 4.19.0（`电路模型核心已核`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `1` `.lean` source file(s) · `4` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 circuit-model core audit (1 module(s), 4 checked declarations) checks the minimum message-round exponential bounds and 7/2 logarithmic peak-space bound in finite quantum-instrument circuits. Exact scope and boundaries: 定理 1 的最小消息数双边指数界和同一协议的 7/2 对数峰值空间界，含 S16 固定预算推论。适用于有限量子仪器电路；一般协议归约需单独核对。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：定理 1 的最小消息数双边指数界和同一协议的 7/2 对数峰值空间界，含 S16 固定预算推论。适用于有限量子仪器电路；一般协议归约需单独核对。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `1` verified `.lean` source file(s) (`checks/Q08Core.lean`)
