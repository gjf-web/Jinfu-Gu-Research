# Lean 4 Verification Archive — `monitored-haar-circuits`

- **Audit level**: Core theorems checked in Lean 4.19.0（`主稿核心已核`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `22` `.lean` source file(s) · `62` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 core-theorem audit (22 module(s), 62 checked declarations) verifies the main core statements listed in MANIFEST.json. Exact scope and remaining boundaries (original audit note): 主稿定理 1、2 的空间均值、两种 Rényi 界和所有许可 α、β 的首次越阈概率。增补式 (2) 实际 Haar 链首超概率，式 (3) 有限 Kraus 信道下的共同编码、最优保真度双边界和单匹配连续点极限已核。上界误差可收紧为 exp(−u/2)+exp(−u)。使用有限维逻辑边缘态、二元效应的迹距离定义和尾概率形式的分布收敛。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：主稿定理 1、2 的空间均值、两种 Rényi 界和所有许可 α、β 的首次越阈概率。增补式 (2) 实际 Haar 链首超概率，式 (3) 有限 Kraus 信道下的共同编码、最优保真度双边界和单匹配连续点极限已核。上界误差可收紧为 exp(−u/2)+exp(−u)。使用有限维逻辑边缘态、二元效应的迹距离定义和尾概率形式的分布收敛。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `22` verified `.lean` source file(s) (`checks/B20Core.lean`, `checks/BornLawCore.lean`, `checks/ChainFailureCore.lean`, `checks/CodingGameCore.lean`, `checks/CutSymmetryCore.lean`, `checks/FirstFailureCore.lean`, `checks/FixedFrameCore.lean`, `checks/HaarCompressionCore.lean`, ...)
