# Full mixing and quantum lifetime in perturbed three-dimensional memories

`paper.pdf` is the typeset 40-page A4 monograph. `main.tex` contains the complete text, proofs, tables, and three vector TikZ figures. `citation.bib` contains the 8 live-verified references.

## Scope

- **Theorem H:** polynomial full mixing (full-variance Poincare bound) at every fixed finite temperature for all sufficiently large integer `L` and arbitrary weak finite-range noncommuting perturbations on any locally generated 3D TI CSS center with unimodular tetrahedral columns (including Haah's cubic code), under both Gaussian baths and exact endpoints.
- **Theorem X:** matching perturbative polynomial full mixing for the 3D X-cube model.
- **Theorem G:** full-mixing vs quantum-lifetime dichotomy for the 3D toric code and a non-Pauli Type-IV twisted `F_2^4` gauge center (`GSD = 1576`): `T_eta <= L^11` / `L^14` while low-`T` `t_mix >= exp(c' L)` down to `sigma >= exp(-c_* L)` (and `sigma = 0` for orbit-preserving perturbations).
- **Theorem D & appendices:** intrinsic 3D non-abelian `D_4` diagonal-character obstruction (`Theta(L)`, `B_diag >= exp(cL)`), fine-tuned `exp(cL^2)` separation example, non-Gaussian filter-width criterion, `O(exp(-beta Delta/2))` radius obstruction, and 15D exact rational Schur pivot certificate.
- **Open boundary:** broader TI 3D passive quantum memory existence/no-go, noncommuting centers, low-`T` `D_4` under full bath, uniform-in-`beta` perturbation radii, intermediate `T`, and cold-band initialization remain open.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -IB verify.py` (Python 3 standard library only, deterministic, single-threaded, offline). Expected output ends with `PASS` (`88` structural mutants rejected, ~1.44s).

## Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
