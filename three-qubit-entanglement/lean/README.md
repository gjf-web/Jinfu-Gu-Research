# Lean 4 Verification Archive — `three-qubit-entanglement`

- **Audit level**: Related Lean 4.19.0 modules checked（`关联版本`）
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `2` `.lean` source file(s) · `27` cataloged declarations
- **Synced date**: `2026-12-30`
- **Upstream full archive**: [https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230](https://github.com/gjf-web/open-problems-and-solutions/tree/main/research/logs/research-decisions/portfolio-lean-20261230)

## Checked Scope and Limits

Related Lean 4.19.0 audit (2 module(s), 27 checked declarations) checks related version/witness constructions rather than the full displayed theorem. (See also the E7 upgrade-r2 dual-audit archive in the upstream research repository.) Exact scope and remaining gaps: 4.36 的见证是 d ≥ 3 的反对称纯化，尚不能推出展示稿定理 1 的三量子比特 χp 全区间排除，亦未覆盖 N 方推论。

> 中文核验口径（源自研究仓库 `portfolio-lean-20261230`）：4.36 的见证是 d ≥ 3 的反对称纯化，尚不能推出展示稿定理 1 的三量子比特 χp 全区间排除，亦未覆盖 N 方推论。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `2` verified `.lean` source file(s) (`checks/E7.lean`, `checks/E7Main.lean`)
