# Fault-tolerant coherent phase queries with sublinear active work

`paper.pdf` is the typeset 21-page A4 monograph. `main.tex` contains the complete text, proofs, tables, and vector TikZ figures. `citation.bib` contains the five verified 2025–2026 references.

## Scope

- **Theorem 1 (Service with charged replenishment):** synchronous constant-degree `O(N)`-vertex graph supporting `T <= N^{O(1)}` consecutive adaptive coherent phase queries `U_X |a,b> = (-1)^{X_{ab}} |a,b>` with vanishing whole-interaction error uniformly in `X`, zero classical database reads, mean active work `o(N)` including initialization for sufficiently long polylogarithmic service (and worst-case `o(N)` per slot after a parallel preload).
- **Cold-start lower bound:** in the field-only model, a first answer with error `eps = o(1)` requires `Omega(N ln(1/eps))` expected active work including preparation.
- **Boundary:** existence result with idealized reliable classical latches, logical ports, single-pulse sensing, and huge asymptotic constants; not a practical architecture.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -IB verify.py` (Python 3 standard library only, deterministic, single-threaded, offline). Expected output ends with `PASS` (`32` distinct negative controls rejected, ~2.0s).

## Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
