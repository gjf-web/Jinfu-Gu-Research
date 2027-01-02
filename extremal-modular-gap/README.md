# Integer modular spectra above c/10 and unaveraged extremal crossing at c = 48

`paper.pdf` is the typeset 34-page research preprint. `main.tex` contains the complete text, proofs, appendices, and 10 live-verified references. `citation.bib` provides BibTeX entries.

## Scope

- **Theorem A:** Explicit convergent `SL(2,Z)`-invariant spin-reversal-symmetric Virasoro character traces with unique vacuum, integral spins, and positive integer multiplicities achieving `liminf Delta_1/c >= 13071043889/120000000000 > 1/10` (`0.00064336` below the spinless optimum `1/Lambda_V ≈ 0.10956942`), trading the BTZ twist gap via two `h_0 = ceil(log c)` auxiliary pairs.
- **Theorem B:** Sharp `O_{c,b}(log(2+ell))` discrepancy and drift relative to a fixed auxiliary-contaminated density.
- **Theorem C:** Completely positive crossed-vacuum Virasoro primary measures at large integer `c >= 4` (Takesaki conditional expectation, four-variable Gaussian contour shifts, block Schur PBW elimination) realized on one integer spectrum by `O(j^12)` Caratheodory sampling.
- **Theorem D:** At `c = 48` (`k = 2`), partition positivity, Zhu two-column orthogonality through weight 11, unique recovery `G_4 = 1593 * 1_{5707/24}(B_C|_S)`, and an exact finite weight-11 iff test on the three-form `C`.
- **Open boundaries:** No local 2D CFT, interior crossing, common OPE, AdS3 gravity dual, or `k = 2, c = 48` extremal VOA existence proof is claimed. Not formalized in Lean 4.

## Numerical checks

Extract `verify.py` from `checks.zip` and run `python3 -IB verify.py` (Python 3 standard library only, deterministic, single-threaded, offline). Expected output ends with `PASS` (`137` sharp + `35` elementary = `172` paired mutants, ~5.8s).

## Integrity

`SHA256SUMS` covers `README.md`, `checks.zip`, `citation.bib`, `display-history.json`, `index.html`, `main.tex`, `paper.pdf`, and `record.json`.
