# Single-Direction Truncated Power Method and Cut-Ellipsoid Covering Numbers for Gapped Long-Range Quantum Chains

有隙长程量子链的单向截断幂法与切面椭球覆盖数（全区间 1 < α < ∞ 盲构造 MPS）

**[Single-Direction Truncated Power Method and Cut-Ellipsoid Covering Numbers for Gapped Long-Range Quantum Chains](https://gjf-web.github.io/Jinfu-Gu-Research/long-range-ground-state/)**

Jinfu Gu · Unrefereed review preprint (28 A4 pp.)

[Read the PDF](https://gjf-web.github.io/Jinfu-Gu-Research/papers/long-range-ground-state.pdf) · [LaTeX source](main.tex) · [Checks ZIP](checks.zip) · [BibTeX](citation.bib) · [Machine-readable record](record.json)

First displayed 2026-12-13 · Current edition 2027-01-02 (UTC+8) · [Public edition history](https://gjf-web.github.io/Jinfu-Gu-Research/timeline/#long-range-ground-state)

## Result

A 100% self-contained blind deterministic algorithm constructs an ε-accurate MPS in bit time poly(b) exp[O(E_n + Φ_s(L))] across all 1 < α < ∞ for uniquely gapped 2-body chains: exp[O(L³)] for separable/scale-analytic 1 < α < 2, n^{O((log log n)²)} for analytic α = 2, n^{O(log² n)} for arbitrary O(r⁻²) (no operator-norm cancellation assumed), and poly(b, n, 1/ε) for α > 2 / (TN) δ > 1. Companion theorems prove uniform O(1) area-law Schmidt tails (including O(n) auxiliary fields), sharp automatic (TN) thresholds α = 3/2 and α = 1, exponential uniform-net packing and conditional SAT ∈ RP_qp barriers in 3/2 < α < 2, and an independent gap-free real-time operator-Schmidt-rank bound.

## Scope

Applies to 1D open, strictly 2-body spin chains with fixed local dimension d, bounded interaction incidence, unique ground state, and uniform gap Δ > 0. Constants are fixed and non-effective (growing as α → 1⁺, 3/2⁺ or Δ → 0⁺). The packing bound applies to uniform exterior-image lists, and the SAT barrier is a conditional RP_qp implication failing at α = 2 / δ = 1. Polynomial vs quasi-polynomial complexity at α = 2 remains open. This 28-page 2 January 2027 monograph supersedes and expands the December 2026 preliminary note and its two addenda without relying on external proof lemmas. Note: the preserved lean/ bundle (6 Lean 4.19.0 modules, 115 declarations) covers the December 2026 preliminary α > 2 note only; exact finite checks for the expanded monograph are supplied in checks.zip (29,012 exact checks, 64/64 mutants rejected).

## Verification

- **Expanded 2 January 2027 edition (28 pp.):** Exact finite checks in `checks.zip` (`verify.py`: zero-float stdlib core, 29,012 exact checks, 64/64 named mutants rejected, 0.36 s).
- **Historical December 2026 preliminary edition (`lean/`):** The preserved Lean 4.19.0 bundle (6 modules, 115 declarations, zero `sorry`, standard axioms only, explicit analytic interfaces, SHA-256 `f2cf14d37fb47b8e2573f3883de52ec9c35b4a5a351a567a34b0652883f947a9`) covers the December 2026 preliminary α > 2 note only.
