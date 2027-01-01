# Exact Copy-Block Threshold and Optimal Sample Complexity for Energy-Uniform Gaussian State Tomography

无统一能量上界的高斯态层析：精确副本块阈值与最优样本复杂度

**[Exact Copy-Block Threshold and Optimal Sample Complexity for Energy-Uniform Gaussian State Tomography](https://gjf-web.github.io/Jinfu-Gu-Research/gaussian-block-threshold/)**

Jinfu Gu · Unrefereed review preprint (40 A4 pp.)

[Read the PDF](https://gjf-web.github.io/Jinfu-Gu-Research/papers/gaussian-block-threshold.pdf) · [LaTeX source](main.tex) · [Checks ZIP](checks.zip) · [BibTeX](citation.bib) · [Machine-readable record](record.json)

First displayed 2026-12-15 · Current edition 2027-01-02 (UTC+8) · [Public edition history](https://gjf-web.github.io/Jinfu-Gu-Research/timeline/#gaussian-block-threshold)

## Result

For every m ≥ 1, e ∈ {0, 1} (centred or unknown displacement), and trace-distance error 0 < ε < 1, the exact minimum block size is k⋆ = 2m − 1 + e when only classical memory persists between blocks. For every k ≥ k⋆, the sample complexity is Θ((m²/ε²)(1 + m/√k)) up to absolute factors (for small ε in the lower bound), giving Θ(m^{5/2}/ε²) at k⋆ with no cubic term and Θ(m²/ε²) for k ≳ m². Below threshold (1 ≤ k < k⋆), the finite-energy cost scales as Θ_{m,k,ε}(log log E) as E → ∞.

## Scope

Applies to arbitrary mixed m-mode bosonic Gaussian states (m ≥ 1, e ∈ {0, 1}) with arbitrary squeezing and energy under classical-only memory between blocks of size at most k. The lower bound in Theorem 1 holds for 0 < ε ≤ ε₀ (an absolute constant), and Theorem 3 fixes (m, k, ε) as E → ∞ rather than claiming a joint finite-energy crossover. This 40-page 2 January 2027 edition unifies and supersedes the 15 December 2026 preliminary note and its two companion addenda.

## Verification

- **Expanded 2 January 2027 edition (40 pp.):** Exact finite checks in `checks.zip` (`verify.py`: zero-float core, 12,407 exact checks, 23/23 named mutants rejected).
- **Historical 15 December 2026 preliminary edition (`lean/`):** The preserved Lean 4.19.0 bundle (6 modules, 78 declarations, zero `sorry`, standard axioms only, explicit analytic interfaces, SHA-256 `9ccd820eb72237e2fbfa7ac037b2aa4cd4fb3a3e94802e2125db5c50b4bbbcc4`) covers the 15 December 2026 preliminary note only and has not been extended to the expanded 40-page monograph.
