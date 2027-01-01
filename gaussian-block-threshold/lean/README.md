# Lean 4 Verification Archive — `gaussian-block-threshold`

- **Audit level**: Lean 4.19.0 verified (explicit analytic interfaces)（`逻辑无误、仅剩外部解析/测度论接口`）
- **Lean grade**: `analytic_interface`
- **Lean toolchain**: `leanprover/lean4:v4.19.0` (`-j1 -DwarningAsError=true`, zero `sorry`, standard axioms `[propext, Classical.choice, Quot.sound]`, `AUDIT_DIFF_ZERO_OK`)
- **Synced modules**: `6` `.lean` source file(s) · `78` declaration(s)
- **Synced date**: `2027-01-01`
- **Upstream archive identifier**: `open-problems-and-solutions:research/logs/research-decisions/2027-01/flagship-core-lean-20270101/gaussian-block-threshold`

## Checked Scope and Limits

Lean 4.19.0 audit (6 modules, 78 declarations, AUDIT_DIFF_ZERO_OK) verifies the exact 2m - 1 copy-block-size threshold arithmetic, Du-Zhang dyadic exponent cancellation and Lemma 3 continuation decay, Heisenberg shear termination and physical state separation for the k <= 2m - 2 converse, real Loewner-order pure-reference reduction, harmonic-sector Weyl monotonicity and Markov bounds, Pfaffian pilot ratios, and Lemma 4 block Schur factorization. No substantive error was found in Theorem 1 (two benign p.4 square-root exposition typos noted in audit_report.md). External harmonic-analysis, representation-theory, and measure-theoretic inputs remain explicitly isolated as typed Lean structures (zero axioms).

> 中文核验口径：共 6 份 .lean 源码 / 78 条声明（三公理、零 sorry、AUDIT_DIFF_ZERO_OK）：核验精确 2m - 1 副本块大小阈值参数、Du-Zhang 二进指数抵消与引理 3 连续衰减、逆定理海森堡剪切终止与物理态分离界、实 Loewner 序纯参照归约、谐波扇区 Weyl 单调性与 Markov 界、Pfaffian 导频比值及引理 4 分块 Schur 分解；未发现定理 1 实质错误（第 4 页两处无害平方根笔误已记录于 audit_report.md）；外部解析、表示论与测度论前提均以显式类型化 structure 接口隔离（零 axiom）。

## Isolated Typed Interfaces (Zero `axiom`s)

- `DuZhangBinBound` — Du & Zhang (2019) Theorem 1.6 paraboloid restriction bound on dyadic unit-cube unions and Schwartz transfer.
- `ContinuationSystem` — Fourier-series truncation, trace-measure disintegration, and conditioning on well-conditioned designs (Lemma 3).
- `EmbeddedConverse` — Physical embedding of a finite-budget block protocol (`k <= 2m - 2`) into Lemma 3 with simulation error `NkL / (2s)` (Section 3).
- `DirectionalMomentSystem` — Fibre integral non-positive covariance and diagonal Markov union bound (Section 5.3).
- `Theorem1Inputs` — Per-occupation-count positive trial probabilities (Sections 5–7) and final-stage heterodyne sample bound (Rubin, Lemma 8.7).

## Bundle Contents (`lean-audit.zip`)

- `MANIFEST.json` — machine-readable file list, declarations, and SHA-256 checksums
- `README.md` — this summary
- `lean-toolchain` — pinned Lean 4.19.0 toolchain string
- `6` verified `.lean` source file(s): `AdaptiveConverse.lean`, `EmbeddingConverse.lean`, `HarmonicSectors.lean`, `ReferenceReduction.lean`, `ThresholdParams.lean`, `WeakElimination.lean`
