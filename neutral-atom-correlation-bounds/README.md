# Correlation energy of neutral Coulomb atoms: double excitations, local spectral windows and a power bound

`paper.pdf` is the typeset 28-page A4 monograph. `main.tex` contains the complete text, proofs, and figures. `citation.bib` lists the verified bibliography.

## Scope

- Proves the log-free lower bound `E - E_HF >= -C Z^{4/3}` for neutral two-spin Coulomb atoms in Hartree units relative to a radial Hartree potential.
- Proves `limsup (E - E_HF)/(Z ln Z) <= -2A/3`, `A = (1 - ln 2)/pi^2`, via localization of an inverse excitation energy.
- Establishes that the integrated number-variance deficit ratio has `liminf >= 4` on states of energy at most `E_HF`.
- Open boundary: the matching lower bound `liminf (E - E_HF)/(Z ln Z) >= -2A/3` remains open.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -IB verify.py` (Python 3 standard library only, deterministic, offline). Expected output ends with `PASS` (`315` checks, `38` mutants rejected).

## Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
