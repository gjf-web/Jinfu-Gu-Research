# Quadratic depth for exact PPT entanglement cost and nontermination in distillation

**Jinfu Gu** · Review preprint · 1 January 2027 · 26 pages · English

- **Landing page:** https://gjf-web.github.io/Jinfu-Gu-Research/ppt-zero-error-sdp-depth/
- **PDF:** [paper.pdf](paper.pdf) (`sha256: 66ff66cf936b281f5e8b870fdd42da0e4816c402a3029d29984d05f887a82a77`)
- **LaTeX:** [main.tex](main.tex) · **BibTeX:** [citation.bib](citation.bib)
- **Finite checks:** [checks.zip](checks.zip) (`sha256: 2a2bb06b8a50133905143fc794f05eff89d24dcfa27e51c45db02f577f8b0c9c`, `python3 -I -B verify.py`)

## Research question

How deep must the semidefinite hierarchy for exact asymptotic PPT entanglement cost be on d × d states (both exactly and at additive bit error ε_d), and do the finite support-effect programs or signed twin-completion tests terminate for exact PPT distillable entanglement?

## Principal result

Theorem 1 establishes the optimal worst-case SDP depth p_min(d) = Θ(d^2) for exact PPT entanglement cost, with d ≥ 11: p_min(d) ≥ 3 (exact rational witness χ_3 > χ_2) and d ≥ 936: p_min(d) ≥ 2 + max{1, 2⌊(d − 144)/1584⌋^2} (pure analytic 6+6 Eisenstein/A_5 construction), matching the upper order of ⌊d_A d_B/2⌋. Theorem 5 proves the exact iff precision phase transition p_{ε_d}(d) = Θ(d^2) ⇔ ln(1/ε_d) = Ω(d^2) for additive bit-error tolerance 0 < ε_d ≤ 1. Theorems 6–7 establish the off-center three-circles necessary condition and a 72 × 72 signed-grid counterexample separating E_D < log(7/6) = E_C despite agreeing cost and min-Rains bounds and two separate equality certificates at every tensor power. Theorems 9–10 give a rational 14 × 14 crown-graph witness where every finite support-effect program is strictly suboptimal for E_D, with minimality proved in a class of regular bipartite graph states.

## Scope and review status

Applies to exact (zero-error) bipartite PPT-preserving entanglement cost and distillation. Theorem 5 tolerance ε_d is additive error in bits of the exact cost per copy (not physical output infidelity). Analytic family base d_0 = 936 and constants 4096 and 2^{-50} are explicit conservative bounds; the multi-block 936×936 family is verified by exact block identities / difference-class PT rather than dense 936^2 matrix instantiation. Two-qutrit cost termination does not imply distillation termination. This review preprint has not been externally peer reviewed; AI assistance disclosed; not formalized in Lean 4.

Private companion archive: `open-problems-and-solutions:research/logs/research-decisions/LIFT27-007-ppt-zero-error-sdp-depth/round3`
