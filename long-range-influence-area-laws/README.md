# Sub-exponential influence and area laws for long-range quantum spins

`paper.pdf` is the typeset 36-page Letter monograph in three parts. `main.tex` contains the complete text, proofs, 40 numbered equations (`(1)`–`(39)` plus `(35')`), and four vector TikZ figures. `citation.bib` contains the 11 cited references.

## Scope

- **Part I (`(1)`–`(7)`):** gapless sub-exponential arbitrary-input influence bound with `theta = log_2(1 + D/alpha) < 1` for all `alpha > D`, collision-word bounds (`zeta = (1+theta)/2 < 1`), and fixed-order sparse local moments integrable against Gevrey filters.
- **Part II (Theorems E & A++):** unconditional 1D chain/ring unique-gapped-ground-state area law across the entire rough window `1 < alpha <= 3/2` with stretched-exponential Schmidt tail `0 < gamma < (2*alpha - 1)/3`, plus exact degeneracy `2 <= g <= g_0` (general `alpha > 3/2` or scale-Lipschitz `alpha > 1`) with `poly(g_0)` entropy bound, `log(2 D_c) <= C g_0^b`, and improved row-bound tail exponents.
- **Part III (Theorem D'):** 2D uniformly gapped-path entropy-difference bounds for pure transported vectors at `alpha > 3` (`g`-independent) and for the normalized band projector `P_s / g` at the dipolar endpoint `alpha = 3` (including `g = 1` pure states), with zero angular-cancellation hypothesis.
- **Explicit exclusions & open boundaries:** prior 1D open-chain unique-state area laws for general `alpha > 3/2` and scale-Lipschitz `alpha > 1`, their tails, and their blind MPS algorithm are explicitly excluded. Does not prove a general 2D endpoint-gap-only area law, 2D gapped paths in `2 < alpha < 3`, split-band pure vectors at `alpha = 3`, rough degenerate 1D, or unbounded-boson / Kac-normalized `alpha < D` regimes. Not formalized in Lean 4.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -IB verify.py` (Python 3 standard library only, deterministic, single-threaded, offline). Expected output ends with `PASS` (`4076` checks, `248` distinct named mutations killed, precision 78 digits, ~0.49s).

## Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
