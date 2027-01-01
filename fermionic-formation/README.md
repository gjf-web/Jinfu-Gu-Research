# Does restricting decompositions to Gaussian states change the asymptotic entanglement cost of fermionic states, and what is the exact regularized Gaussian formation rate for thermal Cooper pairs?

费米子纠缠形成：热 Cooper 对的精确正则化高斯形成率、相变点与协方差边界

**[Exact Gaussian formation of thermal fermion pairs](https://gjf-web.github.io/Jinfu-Gu-Research/fermionic-formation/)**

Jinfu Gu · Research monograph preprint (25 A4 pp.)

[Read the PDF](https://gjf-web.github.io/Jinfu-Gu-Research/papers/fermionic-formation.pdf) · [Verification checks](checks.zip) · [Cite this preprint](https://gjf-web.github.io/Jinfu-Gu-Research/fermionic-formation/#cite) · [BibTeX](citation.bib) · [Machine-readable record](record.json)

First displayed 2026-12-13 · Updated 2027-01-02 (UTC+8) · [Public edition history](https://gjf-web.github.io/Jinfu-Gu-Research/timeline/#fermionic-formation)

## Result

A self-contained 25-page monograph determines the exact regularized Gaussian formation rate G(sigma_t) for all thermal fermion pairs 0 < t < 1 via orthogonal complex-structure compression (retaining det O = -1) and a 68-coefficient positive rational certificate. Three one-pair preparations suffice, with a unique phase transition 0.2440 < t_c < 0.2441 (all-length single-copy optimality for t <= t_c; strict finite-n non-attainment above t_c), G(1/2) in (0.4319165676, 0.4319165677), and pure-endpoint slope C_* in (1.2037918, 1.2037920). We prove exact parity-SSR relative entropy E_R^inf(sigma_t) = 1 - h_2((1-t)/2), separate E > E_R^inf on [0.91, 1) via a self-contained finite-dimensional Ball-Carlen-Lieb proof, reduce exact unrestricted E(sigma_t) to a first-moment problem (solved on stabilizer-diagonal moduli), and prove the exact iff boundary G = b(T) <=> G_app = b(T) <=> Delta_I = 0 for arbitrary Gaussian states alongside balanced-splitter equality above b(T) and three-tier nonzero-marginal boxes.

## Scope

Supersedes the December 13, 2026 preliminary note (5 pp.) and December 14-15 addenda with 100% self-contained proofs (historical lean/ archive retained untouched). Exact regularized G(sigma_t) covers isotropic thermal pairs 0 < t < 1; multi-singular-value zero-marginal states receive a Jensen lower bound. Whether unrestricted E(sigma_t) = f(t) for all 0 < t < 1, whether E(rho) = G(rho) away from Delta_I = 0 (including E(rho_bs) = t), and a uniform lower bound on the finite-length excess above t_c remain open.

## Historical base file

The December 2026 Lean 4.19.0 archive in `lean/` is retained untouched for the preliminary edition. The revised 25-page monograph is 100% self-contained and verified with `checks.zip` (`verify.py`, 41/41 zero-float rational/integer named mutants, `PASS`).

[Theorem statements](https://gjf-web.github.io/Jinfu-Gu-Research/theorems/#fermionic-formation) · [Problem sources and related literature](https://gjf-web.github.io/Jinfu-Gu-Research/sources/#fermionic-formation) · [Browse research questions](https://gjf-web.github.io/Jinfu-Gu-Research/questions/)
