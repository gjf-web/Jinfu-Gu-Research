# Lean 4 Verification Archive — `three-player-repetition`

- **Audit level**: Partial Lean 4.19.0 audit (Round 28–59 bridges)（`Round 28–59 核心桥接`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `36` `.lean` source file(s)
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 audit (36 modules from Rounds 28–59) checks three-player local decoded POVM perturbation, Uhlmann game-value stability, and explicit n-round exponential parallel-repetition bridge inequalities tightened to ε². Remaining derivation steps for the full connected-support theorem remain analytic.

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：Round 28–59 Lean 4.19.0 零 sorry 核心桥接模块（共 36 份 `.lean` 源码）。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `36` verified `.lean` source file(s) (`round28/JointDecodePOVM.lean`, `round29/DecodedGameStrategy.lean`, `round30/GameValueComparison.lean`, `round31/ParallelRepetitionBridge.lean`, `round32/TightRepetitionBridge.lean`, `round33/ThreePlayerMainInterface.lean`, `round34/ConnectedGameIntegration.lean`, `round37/QuantumFidelityKL.lean`, ...)
