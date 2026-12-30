# Lean 4 Verification Archive — `qutrit-kraus-products`

- **Audit level**: Core theorems checked in Lean 4.19.0（`主稿核心已核`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `2` `.lean` source file(s) · `20` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 core-theorem audit (2 module(s), 20 checked declarations) verifies the main core statements listed in MANIFEST.json. Exact scope and remaining boundaries (original audit note): 定理 1 的全部 d ≥ 4 反例。保迹、精确严格正性指数（四维 2，更高维 3）、任意长度乘积不可达 Bell 目标。三维 3N 和统一 24 步单乘积可达性均从 N 步严格正性推出。引理 3 只证明所需包含关系，未另证一般 Wielandt 不等式或第 7 节示例。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：定理 1 的全部 d ≥ 4 反例。保迹、精确严格正性指数（四维 2，更高维 3）、任意长度乘积不可达 Bell 目标。三维 3N 和统一 24 步单乘积可达性均从 N 步严格正性推出。引理 3 只证明所需包含关系，未另证一般 Wielandt 不等式或第 7 节示例。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `2` verified `.lean` source file(s) (`proofs/Kraus.lean`, `proofs/Qutrit.lean`)
