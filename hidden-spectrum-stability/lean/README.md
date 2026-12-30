# Lean 4 Verification Archive — `hidden-spectrum-stability`

- **Audit level**: Core theorems checked in Lean 4.19.0（`主稿核心已核`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `33` `.lean` source file(s) · `152` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 core-theorem audit (33 module(s), 152 checked declarations) verifies the main core statements listed in MANIFEST.json. Exact scope and remaining boundaries (original audit note): 定理 2.1 已证。Born 加权归一化矩阵律、正迹一有序五点谱、允许重根和任意小割线。均匀谱邻域内 H≥c·gap¹⁹，局部单射，统一逆指数 1/19 可取且最优。固定均匀参考的最优逆指数为 1/2，半径 1/40 内已证全方向二次双边界。采用有限截断和切向二阶正性证明。未逐式验证原文解析弧间距首项 3/5、固定参考 H² 系数 3/104 及附录完整密度展开。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：定理 2.1 已证。Born 加权归一化矩阵律、正迹一有序五点谱、允许重根和任意小割线。均匀谱邻域内 H≥c·gap¹⁹，局部单射，统一逆指数 1/19 可取且最优。固定均匀参考的最优逆指数为 1/2，半径 1/40 内已证全方向二次双边界。采用有限截断和切向二阶正性证明。未逐式验证原文解析弧间距首项 3/5、固定参考 H² 系数 3/104 及附录完整密度展开。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `33` verified `.lean` source file(s) (`checks/ArcCore.lean`, `checks/CenterCore.lean`, `checks/ChartCore.lean`, `checks/DifferenceCore.lean`, `checks/DirectionCore.lean`, `checks/EliminateCore.lean`, `checks/EndpointCore.lean`, `checks/GaussianCore.lean`, ...)
