# An exact phase diagram for bosonic quantum error correction under loss, dephasing, and Kerr nonlinearity

**Jinfu Gu** · Review preprint · 1 January 2027 · 40 pages · English

- **Landing page:** https://gjf-web.github.io/Jinfu-Gu-Research/loss-kerr-bosonic-qec/
- **PDF:** [paper.pdf](paper.pdf) (`sha256: 13b3ab6db6c585201c7e1abac883abd885b2e8f2b3ba9bf8f64df8324fb0e446`)
- **LaTeX:** [main.tex](main.tex) · **BibTeX:** [citation.bib](citation.bib)
- **Finite checks:** [checks.zip](checks.zip) (`sha256: 02af85ce4e75412b090f774d9ea5c1f3ba97767bc18c5c41f52789f5d64b7914`, `python3 -I -B verify.py`)

## Research question

As single-photon loss λ, dephasing λ^β, and Kerr nonlinearity cλ^δ vanish simultaneously over unit time, what is the optimal double-logarithmic error exponent α*(β, δ) = lim (ln(−ln ε*))/ln(1/λ), its exact logarithmic order, its dependence on mean photon budget versus hard cutoff, and the one-use coherent-information crossover?

## Principal result

Theorem 1 establishes the exact four-regime asymptotic (λ → 0) phase diagram for optimal single-mode qubit infidelity D_* = −ln ε^* under photon loss λ, dephasing λ^β, and Kerr nonlinearity cλ^δ (t = 1): exponent a = min{1, β/3, δ/2}, boundary δ_c(β) = 2 min{1, β/3}, and sharp two-sided logarithmic orders Θ(L) (δ = 0), Θ(λ^{−δ/2} L) (0 < δ < δ_c), Θ(λ^{−β/3} L^{2/3}) (0 < β < 3, δ ≥ 2β/3), and Θ(1/λ) (β ≥ 3, δ ≥ 2). Theorem 2 proves a universal nonconstructive finite mean-energy threshold E_0 attains exponent a, whereas hard cutoff N_max ~ λ^{−γ} yields min{a, γ/2}. Theorem 3 proves fixed mode count m ≥ 1 at zero Kerr leaves the exponent unchanged. Theorem 4 resolves the one-use coherent-information crossover: D(f_v‖U) + o(1) for β < 2, and L − ln L − ln(1 − δ) + o(1) (0 ≤ δ < 1), L + C_{s,c} + o(1) (δ = 1), L + C_{s,0} + o(1) (δ > 1 or χ = 0) for β ≥ 2, with −∞ < C_{s,c} < C_{s,0} ≤ 0.

## Scope and review status

Applies to single-mode continuous-time Lindblad evolution for t = 1 under λD[a] + λ^β D[n] − icλ^δ[n^2, ·] with λ ↓ 0, β, c > 0, δ ≥ 0 (δ = ∞ denoting χ = 0), and arbitrary CPTP encoding and recovery (no noiseless bypass, feedback, or loss-record access). Existence of E_0 is nonconstructive via Stieltjes moment indeterminacy and supplies no efficient encoder or numerical bound. Sharp L^{2/3} prefactor, closed forms for general C_{s,d}, finite-parameter zero-capacity boundaries, regularization at δ = 1, and multimode Kerr coupling remain open. This review preprint has not been externally peer reviewed; AI assistance disclosed; not formalized in Lean 4.

Private companion archive: `open-problems-and-solutions:research/logs/research-decisions/QAG27-008-loss-kerr-bosonic-qec/round2`
