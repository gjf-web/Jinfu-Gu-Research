# Unlabelled boson sampling with partial distinguishability

`paper.pdf` is the typeset 28-page A4 monograph. `main.tex` contains the complete text, proofs, tables, and four vector TikZ figures. `citation.bib` contains the 14 live-verified references.

## Scope

- **Main theorem:** unconditional `poly(n, 1/eps)`-time classical weak simulation of unlabelled lossless Haar boson sampling with `m >= c_0 n^2` modes and supplied Gram matrix `S` whenever `delta = 1 - tr(S^2)/n^2 >= n^{-1/3+gamma}` (fixed `0 < gamma < 1/3`), via both a bounded complex Fourier turn-marker DP and a deterministic conflict-sieve evaluator with explicit bit precision.
- **Corollaries & companion results:** `J_{n/2} + J_{n/2}` in `BPP`, `J_{n-r} + I_r` for `r >= n^{2/3+gamma}`, phase-band likelihood obstruction (`B4`), exact rounded-block probability reduction (`B-exact+`), and isospectral typical-instance TV separation (`C3`).
- **Boundary:** near-ideal interval `log n / n << 1 - x_c(n) = o(1)`, `delta ~ n^{-1/3}` quasipolynomial gap, full spectral classification, worst-case interferometers, GBS, fermions, and combined loss remain open.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -IB verify.py` (Python 3 standard library only, deterministic, single-threaded, offline). Expected output ends with `PASS` (`458` checks including `45` hostile mutants rejected, ~13.8s).

## Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
