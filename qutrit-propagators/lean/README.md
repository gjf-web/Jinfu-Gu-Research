# Lean 4 Verification Archive — `qutrit-propagators`

- **Audit level**: Core theorems checked in Lean 4.19.0（`主稿核心已核`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `1` `.lean` source file(s) · `20` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Lean 4.19.0 core-theorem audit (1 module(s), 20 checked declarations) verifies the main core statements listed in MANIFEST.json. Exact scope and remaining boundaries (original audit note): 定理 1 的原始三段演化从恒等出发，局部 Lipschitz，任意两时刻有全空间 UCP 传播子，t≥2 复秩恒三。任意 2≤s<3 到时刻 3 的 UCP 传播子满足算子范数距离、完全有界范数距离和迹对偶钻石范数距离均为 2，无连续选择。未另证文末光滑重参数化及特定不连续选择的复合律。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：定理 1 的原始三段演化从恒等出发，局部 Lipschitz，任意两时刻有全空间 UCP 传播子，t≥2 复秩恒三。任意 2≤s<3 到时刻 3 的 UCP 传播子满足算子范数距离、完全有界范数距离和迹对偶钻石范数距离均为 2，无连续选择。未另证文末光滑重参数化及特定不连续选择的复合律。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `1` verified `.lean` source file(s) (`proofs/Propagator.lean`)
