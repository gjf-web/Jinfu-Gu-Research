# Thermodynamic uncertainty in finite-dimensional GKLS dynamics: reset rank and cycle affinity

`paper.pdf` is the typeset 25-page A4 monograph. `main.tex` contains the complete text, proofs, 40 numbered equations, and four vector TikZ figures. `citation.bib` contains the 8 cited references.

## Scope

- **Rank-weighted port-cycle theorem (6):** dimension-independent positive lower bound on `Q = V Σ_ss / I²` governed by the maximum affinity `C_port` of a simple directed cycle of rank-weighted jump ports (spectral-cut constants 4 for rank-one biased contacts, 39 in general).
- **Single biased rank-one pair (10):** under same-field time reversal, `Q ≥ 4 A r² / [(1−r)(1+r³)]` with `r = exp(−A)`, including unequal right-bath rates, plus a separate bound for arbitrarily many contacts sharing one vacancy.
- **Real nearest-neighbor chains (22)–(23):** at fixed per-particle affinity `A > 0`, multiple contacts achieve `Q = O_A(d^(-4/3) log d)` while satisfying `C_site ≤ A` and `C_port ≥ K A`.
- **Global nonsecular extensions (24)–(29):** two constructive Lyapunov-kernel and KMS-symmetric bath generators preserve the full-Hamiltonian grand-canonical states with singular Zeno calibration.
- **Open / boundary note:** generator-level results with `t → ∞` at each fixed `d` before `d → ∞`; no throughput floor, no unique microscopic completion, no infinite-bath finite-coupling counting-statistics claim. The two-terminal isothermal scattering bound eq. (18) is attributed to Brandner and Saito (2025). Not formalized in Lean 4.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -IB verify.py` (Python 3 standard library only, deterministic, single-threaded, offline). Expected output ends with `PASS` (`92/92` named mutants killed, including dynamical Zeno, KMS, and detuned-bridge convergence checks, ~2.2s).

## Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
