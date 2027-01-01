# Lean 4 Verification Archive — `block-state-recovery`

- **Audit level**: Lean 4.19.0 verified (explicit quantum-circuit interfaces)（`逻辑无误、仅剩量子线路与通道执行接口`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j1 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`)
- **Synced modules**: `6` `.lean` source files · `93` declarations
- **Synced date**: `2027-01-01`
- **Replay status**: `AUDIT_DIFF_ZERO_OK` (deterministic double-replay of 7 `.olean` artifacts and `audit.log`)
- **Upstream full archive**: `open-problems-and-solutions-ag:research/logs/research-decisions/2027-01/flagship-core-lean-20270101/block-state-recovery`

## Checked Scope and Limits

Lean 4.19.0 audit (6 modules, 93 declarations, `AUDIT_DIFF_ZERO_OK`) proves the odd-rotation invariant-plane theorem, the complete Fourier series of `|sin t|` on `AddCircle π` and both filter/tail bounds, the dyadic randomized sweep (Lemma 1), the uniform and partial-tail recovery upper bounds (Theorem 1 upper), the 2×2 oracle difference, BBBV telescoping hybrid, conditional flag normalization, hitting/variation bounds, and all three exact hidden-set spectral-promise families (Theorem 1 lower). No substantive error found in Theorem 1. Quantum-circuit execution and CPTP trace-norm monotonicity bridges stay explicitly isolated as typed Lean `structure` parameters (`QuantumUpperInterface` and `QuantumLowerInterface`).

> 中文核验口径：共 6 份 `.lean` 源码、93 条声明全部仅依赖三标准公理并通过双次字节一致重放（`AUDIT_DIFF_ZERO_OK`）：完整证明奇次振幅旋转不变量定理、`AddCircle π` 上 `|sin t|` 的 Fourier 级数与滤波/截断界、二进随机扫描（引理 1）、均匀与部分尾部恢复上界、2×2 编码矩阵差分与 BBBV 混合论证、可读成功标志条件归一化、命中/变差下界及全部三类精确谱承诺隐藏集构造（定理 1 上下界）。未发现定理 1 实质错误；仅量子线路执行与 CPTP 迹范数单调性桥接以显式类型化 `structure` 隔离。

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `6` verified `.lean` source files (`OddRotations.lean`, `SpectralFilter.lean`, `RandomizedSweep.lean`, `RecoveryUpper.lean`, `HiddenSetLower.lean`, `Theorem1.lean`)
