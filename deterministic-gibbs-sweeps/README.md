# Continuous Mixing and Deterministic Gibbs Sweeps: A Linear Separation and a Four-Dimensional Non-GNS Entropy-Ratio Pole

连续混合与确定性 Gibbs 扫描：单模块线性分离与四维非 GNS 熵比极点

**[Continuous Mixing and Deterministic Gibbs Sweeps: A Linear Separation and a Four-Dimensional Non-GNS Entropy-Ratio Pole](https://gjf-web.github.io/Jinfu-Gu-Research/deterministic-gibbs-sweeps/)**

Jinfu Gu · Unrefereed review preprint (31 A4 pp.)

[Read the PDF](https://gjf-web.github.io/Jinfu-Gu-Research/papers/deterministic-gibbs-sweeps.pdf) · [LaTeX source](main.tex) · [Checks ZIP](checks.zip) · [BibTeX](citation.bib) · [Machine-readable record](record.json)

First displayed 2026-12-13 · Current edition 2027-01-02 (UTC+8) · [Public edition history](https://gjf-web.github.io/Jinfu-Gu-Research/timeline/#deterministic-gibbs-sweeps)

## Result

On a single-module bounded-degree expander of n qubits with uniformly bounded fields, unit-rate range-1 projective jumps reversible in both GNS and KMS inner products mix in continuous trace time Θ(log n + log(1/ε)) for all inputs, yet a fixed deterministic order leaves trace error 2 − o(1) through cn rounds (matching O(n) upper bound at fixed error, both at dwell τ = ∞ and finite dwell log 256). Under uniform continuous entropy decay with domination constant K, a one-sweep inverse fractional loss satisfies R(K) = O(1 + log K), while an r-leaf star attains at least c_r log K / log^(r)(log K). For a 4D KMS-symmetric, non-GNS qubit generator with one idle spectator, J/Δ_t ~ 3/(8(1+u²)t) as t → 0 on full-rank NPT states, though J ≤ C_u Δ_t holds on all pure extensions.

## Scope

Applies to the explicit single-module product-Gibbs constrained heat bath (Theorem 1), the 4D non-GNS qubit generator with one spectator (Theorem 2, local comparison only — not a global sweep failure), and the finite-dimensional KMS/reversible entropy-decay class with bounded local support/norm/degree (Theorem 3, fixed r). Euclidean lattices, unconstrained non-product Gibbs sweeps, global finite-dwell KMS entropy, and the full-class R(K) endpoint remain open. This 31-page 2 January 2027 edition supersedes and expands the December 2026 preliminary note and its two companion addenda. Unrefereed review preprint disclosing AI assistance; accompanied by exact integer/rational checks in checks.zip (38/38 named mutants rejected).

## Verification

- **Exact finite checks (`checks.zip`):** `verify.py` (exact integer/rational core, 38/38 named mutants rejected, ~1.1 s).
