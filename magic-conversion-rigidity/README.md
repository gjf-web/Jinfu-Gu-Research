# Quantitative conversion rigidity, three-atom stabilizer barriers, and symmetry obstructions for pure magic states

`paper.pdf` is the typeset 35-page A4 monograph. `main.tex` contains the complete text, proofs, tables, and four vector TikZ figures. `citation.bib` contains the 24 live-verified references.

## Scope

- **Conversion rigidity:** unit-rate asymptotic zero-error conversion `R_STAB(psi -> phi) = 1` iff `phi ~_Cliff psi` for all pure nonstabilizer qubits under adaptive stabilizer operations without catalysis or postselection, with computable exponential strong converses, chiral mirror-pair bound `<= 1 - 6.370340e-9`, round-trip bounds (`T <-> F < 0.667003621`, `A <-> T < 0.57411145` with Hermite-Lindemann transcendence), and exact five-T cost `A tensor T^4 -/-> A^3` (even with postselection).
- **Stabilizer-rank barriers:** projection variational principle reducing fixed-error rank exponents to a single limit `G`, optimal two-atom formula (explicit `n = 2` exception), global three-atom barrier across all dimensions with exact formula for `n >= 23`, termwise permutation-symmetric cat recursion `chi_[4](C_m) = 3 chi(C_{m-4})`, and unrestricted `chi(T^4) = 4`, `5 <= chi(T^5) <= chi(T^6) <= 6` with uniform algebraic gaps.
- **Boundary:** unrestricted asymptotic exponents `gamma_0(T)` and `gamma_approx(T) = G`, a self-contained positive lower bound on unrestricted `G`, unrestricted `chi(C_8)` and `chi(C_10)`, optimal rates for inequivalent qubit pairs, and multi-seed `A/T` optimality remain open.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -IB verify.py` (Python 3 standard library only, deterministic, single-threaded, offline). Expected output ends with `PASS` (`324` checks including `68` hostile mutants rejected, ~2.5s).

## Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
